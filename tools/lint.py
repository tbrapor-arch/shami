"""Check the lessons before a build: required fields, Arabic and transcription with the same number of words (the app
puts each transcription word under its Arabic word), notes pointing at a real word, cited words written {Arabic|tr},
and the speakers known in course/cast.yaml.
Usage: python3 tools/lint.py"""
import glob, os, re, sys
import yaml

PUN = "،؛؟.!,:;?\"“”()…"

def words(ar, tr):
    """The Arabic words and their transcriptions, paired; a separate "w"/"u" (and) goes with the next word."""
    a = [x for x in ar.split() if x.strip(PUN)]
    t = []
    for x in tr.split():
        if not x.strip(PUN):
            continue
        if t and t[-1] in ("w", "u"):
            t[-1] = t[-1] + " " + x
        else:
            t.append(x)
    return a, t

def check(root):
    errors, lessons = [], []
    cast = yaml.safe_load(open(os.path.join(root, "course", "cast.yaml")))
    plan = {p["n"]: p for p in yaml.safe_load(open(os.path.join(root, "course", "syllabus.yaml")))["lessons"]}
    for f in sorted(glob.glob(os.path.join(root, "course", "lessons", "*.yaml"))):
        name = os.path.basename(f)
        try:
            d = yaml.safe_load(open(f))
        except yaml.YAMLError as e:
            errors.append(f"{name}: not valid YAML: {e}")
            continue
        def err(msg):
            errors.append(f"{name}: {msg}")
        for k in ("n", "title", "dialogue", "words", "practice"):
            if k not in d:
                err(f"missing '{k}'")
        if d.get("n") not in plan:
            err("lesson number not in course/syllabus.yaml")
        for i, ln in enumerate(d.get("dialogue", []), 1):
            if ln.get("who") not in cast:
                err(f"line {i}: unknown speaker {ln.get('who')!r}")
            a, t = words(ln.get("ar", ""), ln.get("tr", ""))
            if len(a) != len(t):
                err(f"line {i}: {len(a)} Arabic words but {len(t)} in the transcription: {ln.get('tr')}")
            ln["w"] = [[x, y] for x, y in zip(a, t)]
        for k, n in enumerate(d.get("notes", []), 1):
            dl = d.get("dialogue", [])
            if not 1 <= n.get("line", 0) <= len(dl):
                err(f"note {k}: no line {n.get('line')}")
                continue
            if not 1 <= n.get("at", 0) <= len(dl[n["line"] - 1]["w"]):
                err(f"note {k}: line {n['line']} has no word {n.get('at')}")
            txt = n.get("text", "")
            if txt.count("{") != txt.count("}"):
                err(f"note {k}: unbalanced braces")
            for c in re.findall(r"\{([^{}]*)\}", txt):
                if "|" not in c:
                    err(f"note {k}: cited word without transcription: {{{c}}}")
        for x in d.get("practice", []) + d.get("words", []):
            for k in ("ar", "tr", "en"):
                if not x.get(k):
                    err(f"practice or word without '{k}': {x}")
        lessons.append(d)
    return errors, lessons

if __name__ == "__main__":
    errors, lessons = check(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    print("\n".join(errors) or f"{len(lessons)} lessons, no problem")
    sys.exit(1 if errors else 0)
