"""Bring the recordings of the parallel jobs into audio/, merge their reports and drop recordings no line uses any more.
Usage: python3 tools/voice/collect.py parts"""
import glob, json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", ".."); sys.path.insert(0, HERE)
from generate import lines
audio = os.path.join(ROOT, "audio"); rep = os.path.join(audio, "report.json")
report = json.load(open(rep, encoding="utf-8")) if os.path.exists(rep) else {}
for f in glob.glob(os.path.join(sys.argv[1], "**", "*.mp3"), recursive=True): shutil.copy(f, audio)
for f in glob.glob(os.path.join(sys.argv[1], "**", "report-*.json"), recursive=True): report.update(json.load(open(f, encoding="utf-8")))
want = {x["k"]: x for x in lines()}
for f in glob.glob(os.path.join(audio, "*.mp3")):
    if os.path.basename(f)[:-4] not in want: os.remove(f)
report = {k: report[k] for k in want if k in report}
with open(rep, "w", encoding="utf-8") as o:
    o.write("{\n" + ",\n".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in report.items()) + "\n}\n")
missing = [x["at"] for k, x in want.items() if not os.path.exists(os.path.join(audio, k + ".mp3"))]
bad = [v["at"] for v in report.values() if v["score"] > .25]
print(f"{len(want) - len(missing)} of {len(want)} lines recorded; missing {missing}; to listen to ({len(bad)}): {bad}")
