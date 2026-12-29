"""Record the missing lines of the Perfectionnement with Leva-TTS (Levantine Arabic, XTTS), one mp3 per line in audio/.

Every line is read back by a Lebanese speech recogniser and compared with the text. A line that is unclear, cut short
or followed by a stray sound is recorded again with another seed (up to TRIES), and the best take is kept.
The voice gets the lesson's own spelling: Leva's text processor is NOT used, since its lexicon changes the vowels.

Usage: python3 tools/voice/generate.py [--shard I/N] [--only p009,p010] [--out audio] [--limit K]
Runs on GitHub Actions (.github/workflows/voice.yml). Models: see README.md in this folder."""
import argparse, gc, glob, json, os, re, subprocess, sys, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, HERE)
import yaml
from voices import CLIPS, VOICES, key, text

TRIES = 5
REPOS = {  # pinned versions
    "leva": ("mohammedaly22/leva-tts", "7f1200e9f81166b64689f8c47acb07d41654ca89"),
    "xtts": ("coqui/XTTS-v2", "6c2b0d75eae4b7047358e3b6bd9325f857d43f77"),
    "asr": ("mhmdkb/whisper-large-v3-turbo-lebanese-ct2", "1d1b09d8a75a6e3e226e7f402c23421c91e2f265"),
}

def fetch(repo, files, cache):
    name, rev = REPOS[repo]
    d = os.path.join(cache, repo); os.makedirs(d, exist_ok=True)
    for f in files:
        dst = os.path.join(d, os.path.basename(f))
        if not os.path.exists(dst):
            subprocess.run(["curl", "-fsSL", "--retry", "8", "--retry-all-errors", "--retry-delay", "15", "-o", dst + ".part",
                            f"https://huggingface.co/{name}/resolve/{rev}/{f}"], check=True)
            os.rename(dst + ".part", dst)
    return d

def lines(only=None):
    seen = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "course", "perfectionnement", "lessons", "*.yaml"))):
        les = os.path.basename(f)[:-5]
        if only and les not in only: continue
        for i, l in enumerate(yaml.safe_load(open(f, encoding="utf-8"))["dialogue"], 1):
            k = key(l)
            if k is None: sys.exit(f"{les} line {i}: no voice for {l['who']} in voices.py")
            seen.setdefault(k, dict(k=k, at=f"{les}:{i}", who=l["who"], ar=text(l["ar"])))
    return list(seen.values())

# ---- comparing what was heard with the text ----
def norm(t):
    t = re.sub("[\u064b-\u0652\u0670]", "", t)
    for a, b in (("[أإآ]", "ا"), ("ى", "ي"), ("ة", "ه"), ("ئ", "ي"), ("ؤ", "و")): t = re.sub(a, b, t)
    return re.sub("[^\u0621-\u064a]", "", t)

def dist(a, b):
    """Edit distance from a to every beginning of b (the last value is the distance to b itself)."""
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p

def judge(ar, heard, dur):
    a, b = norm(ar), norm(heard)
    d = dist(a, b)
    cer = d[-1] / max(1, len(a))
    tail = len(b) - min(range(len(d)), key=lambda j: (d[j], j))   # letters heard after the end of the line
    pace = dur / max(1, len(a))
    odd = pace < .045 or (pace > .16 and dur > 2.5)               # cut short, or a long stray sound
    return round(cer, 3), tail, cer + .12 * min(tail, 4) + (.5 if odd else 0)

def gaps(w, sr=24000):
    """Where the take could be cut: the pauses of at least 0.12 s, last one first."""
    import numpy as np
    n = sr // 100
    loud = np.sqrt((w[:len(w) // n * n].reshape(-1, n) ** 2).mean(1)) > .0126   # -38 dB
    on = np.flatnonzero(loud)
    return [(a + 4) * n for a, b in zip(on[:-1], on[1:]) if b - a > 12 and a > 15][::-1]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", default="0/1"); ap.add_argument("--only", default=""); ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--retake", type=float, default=0, help="record again the lines whose score in audio/report.json is above this")
    ap.add_argument("--out", default=os.path.join(ROOT, "audio")); ap.add_argument("--cache", default=os.path.expanduser("~/.cache/shami-voice"))
    o = ap.parse_args()
    i, n = map(int, o.shard.split("/"))
    have = os.path.join(ROOT, "audio")
    todo = [x for x in lines(set(filter(None, o.only.split(",")))) if not os.path.exists(os.path.join(have, x["k"] + ".mp3"))][i::n]
    old = {}
    if o.retake:
        old = {k: v for k, v in json.load(open(os.path.join(have, "report.json"), encoding="utf-8")).items()
               if v["score"] > o.retake and v["cer"] + v["tail"] > .1}      # a slow pace alone is fine
        todo = [x for x in lines() if x["k"] in old][i::n]
    if o.limit: todo = todo[:o.limit]
    print(len(todo), "lines to record", flush=True)
    if not todo: return
    os.makedirs(o.out, exist_ok=True)
    leva = fetch("leva", ["best_model.pth"] + ["reference_audios/" + c[0] for c in CLIPS.values()], o.cache)
    xtts = fetch("xtts", ["config.json", "vocab.json", "speakers_xtts.pth", "model.pth"], o.cache)
    asr = fetch("asr", ["config.json", "model.bin", "preprocessor_config.json", "tokenizer.json", "vocabulary.json"], o.cache)

    import numpy as np, soundfile as sf, torch
    import leva_tts._model  # noqa: F401  (patches the tokenizer for Arabic)
    from TTS.tts.configs.xtts_config import XttsConfig
    from TTS.tts.models.xtts import Xtts
    from faster_whisper import WhisperModel
    torch.set_num_threads(os.cpu_count())
    cfg = XttsConfig(); cfg.load_json(os.path.join(xtts, "config.json"))
    m = Xtts.init_from_config(cfg); m.load_checkpoint(cfg, checkpoint_dir=xtts, eval=True)
    st = torch.load(os.path.join(leva, "best_model.pth"), map_location="cpu", weights_only=False, mmap=True); st = st.get("model", st)
    st = {(k[9:] if k.startswith("xtts.gpt.") else k[4:] if k.startswith("gpt.") else k): v for k, v in st.items()}
    r = m.gpt.load_state_dict(st, strict=False)
    # (gpt_inference and gpt.wte share their weights with other layers, so the file does not repeat them)
    if any(not k.startswith(("gpt_inference.", "gpt.wte.")) for k in r.missing_keys): sys.exit("Leva weights do not fit: " + str(r.missing_keys[:5]))
    del st; gc.collect(); m.eval()
    whisper = WhisperModel(asr, device="cpu", compute_type="int8", cpu_threads=os.cpu_count())

    cond = {}
    def voice(v):
        if v not in cond:
            f, a, b = CLIPS[v]
            with tempfile.TemporaryDirectory() as t:
                w = os.path.join(t, "c.wav")
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", os.path.join(leva, f), "-ac", "1", "-ar", "24000", w], check=True)
                cond[v] = m.get_conditioning_latents(audio_path=[w])
        return cond[v]
    def heard(w):
        x = np.interp(np.arange(0, len(w), 1.5), np.arange(len(w)), w).astype(np.float32)
        s, _ = whisper.transcribe(x, language="ar", beam_size=3, without_timestamps=True, condition_on_previous_text=False)
        return " ".join(t.text.strip() for t in s)

    report = {}
    for x in todo:
        t0 = time.time(); v, pitch = VOICES[x["who"]]; best = None
        for seed in range(1, TRIES + 1) if not old else range(101, 121):
            torch.manual_seed(seed)
            w = np.asarray(m.inference(x["ar"], "ar", *voice(v), temperature=.65)["wav"], dtype=np.float32)
            h = heard(w); cer, tail, score = judge(x["ar"], h, len(w) / 24000)
            end = len(w)                                 # a stray sound at the end? cut it, only if no word is lost
            for g in gaps(w)[:4]:
                if tail == 0 and end - g > 21600: break  # nothing extra was heard: only a short last sound is suspect
                h2 = heard(w[:g]); c2, t2, s2 = judge(x["ar"], h2, g / 24000)
                if c2 > cer: break
                w, h, cer, tail, score = w[:g], h2, c2, t2, s2
            if best is None or score < best[0]: best = (score, cer, tail, seed, h, w)
            if score <= .08: break
        score, cer, tail, seed, h, w = best
        if old and score >= old[x["k"]]["score"]: print(x["at"], "no better take", round(score, 2), h, flush=True); continue
        with tempfile.TemporaryDirectory() as t:
            f = os.path.join(t, "l.wav"); sf.write(f, w, 24000)
            af = "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
            if pitch != 1: af += f"asetrate={round(24000 * pitch)},aresample=24000,atempo={1 / pitch:.4f},"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-af", af + "loudnorm=I=-18:TP=-2,adelay=60,apad=pad_dur=0.12",
                            "-map_metadata", "-1", "-ac", "1", "-ar", "24000", "-b:a", "48k", os.path.join(o.out, x["k"] + ".mp3")], check=True)
        report[x["k"]] = dict(at=x["at"], who=x["who"], score=round(score, 3), cer=cer, tail=tail, seed=seed, ar=x["ar"], heard=h)
        print(x["at"], x["who"], f"score {score:.2f} seed {seed} {time.time() - t0:.0f}s", h, flush=True)
        json.dump(report, open(os.path.join(o.out, f"report-{i}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)

if __name__ == "__main__":
    main()
