"""Check the lessons before a build (the lesson format is described in README.md): required fields, Arabic and transcription with the same number of words (the app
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

def load_plan(root):
    """Both courses: course/syllabus.yaml (lessons 1–100) and course/perfectionnement/syllabus.yaml (101–170, shown
    as P1–P70)."""
    plan = yaml.safe_load(open(os.path.join(root, "course", "syllabus.yaml")))["lessons"]
    pf = os.path.join(root, "course", "perfectionnement", "syllabus.yaml")
    if os.path.exists(pf):
        plan += yaml.safe_load(open(pf))["lessons"]
    return plan

def check(root):
    errors, lessons = [], []
    cast = yaml.safe_load(open(os.path.join(root, "course", "cast.yaml")))
    plan = {p["n"]: p for p in load_plan(root)}
    files = sorted(glob.glob(os.path.join(root, "course", "lessons", "*.yaml")))
    files += sorted(glob.glob(os.path.join(root, "course", "perfectionnement", "lessons", "*.yaml")))
    for f in files:
        name = os.path.basename(f)
        try:
            d = yaml.safe_load(open(f))
        except yaml.YAMLError as e:
            errors.append(f"{name}: not valid YAML: {e}")
            continue
        def err(msg):
            errors.append(f"{name}: {msg}")
        for k in ("n", "title", "dialogue", "words", "exercise1", "exercise2"):
            if k not in d:
                err(f"missing '{k}'")
        if d.get("n") not in plan:
            err("lesson number not in the syllabus")
        elif "perfectionnement" in f and not 101 <= d["n"] <= 170:
            err("a Perfectionnement lesson is numbered 101–170 (P1–P70)")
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
        for x in d.get("words", []):
            for k in ("ar", "tr", "en"):
                if not x.get(k):
                    err(f"word without '{k}': {x}")
        for ex in ("exercise1", "exercise2"):
            for k, x in enumerate(d.get(ex, []), 1):
                for f in ("ar", "tr", "en"):
                    if not x.get(f):
                        err(f"{ex} {k}: missing '{f}'")
                a, t = words(x.get("ar", ""), x.get("tr", ""))
                if len(a) != len(t):
                    err(f"{ex} {k}: {len(a)} Arabic words but {len(t)} in the transcription: {x.get('tr')}")
                x["w"] = [[p, q] for p, q in zip(a, t)]
                if ex == "exercise2":
                    gaps = x.get("gaps") or []
                    if not gaps or any(not 1 <= g <= len(a) for g in gaps):
                        err(f"exercise2 {k}: gaps must be word numbers between 1 and {len(a)}")
        for k in ("practice", "review_tables"):
            if k in d:
                err(f"'{k}' is the old format: use exercise1 / exercise2 / review_sections")
        lessons.append(d)
    return errors, lessons

def check_books(root):
    """The public books (course/books/<id>/book.yaml and chNN.yaml): old texts free of rights, in the lesson line format."""
    errors, books = [], []
    for bf in sorted(glob.glob(os.path.join(root, "course", "books", "*", "book.yaml"))):
        b = yaml.safe_load(open(bf))
        b["ch"] = []
        for f in sorted(glob.glob(os.path.join(os.path.dirname(bf), "ch*.yaml"))):
            d, name = yaml.safe_load(open(f)), f"{b['id']}/{os.path.basename(f)}"
            for i, ln in enumerate(d["dialogue"], 1):
                if ln.get("who") not in b["cast"]:
                    errors.append(f"{name}: line {i}: unknown speaker {ln.get('who')!r}")
                a, t = words(ln["ar"], ln["tr"])
                if len(a) != len(t):
                    errors.append(f"{name}: line {i}: {len(a)} Arabic words but {len(t)} in the transcription: {ln['tr']}")
                ln["w"] = [[x, y] for x, y in zip(a, t)]
            src = os.path.join(os.path.dirname(f), "src", os.path.basename(f).replace(".yaml", ".txt"))
            if os.path.exists(src):  # the text as published: only vowel marks and punctuation may differ
                plain = lambda x: re.sub("[^ء-ي ]", "", re.sub("[أإآ]", "ا", re.sub("[ً-ْٰ]", "", " ".join(x.split())))).split()
                if plain(open(src).read()) != plain(" ".join(ln["ar"] for ln in d["dialogue"])):
                    errors.append(f"{name}: the Arabic is not the text of src/")
            for k, n in enumerate(d["notes"], 1):
                if not 1 <= n["line"] <= len(d["dialogue"]) or not 1 <= n["at"] <= len(d["dialogue"][n["line"] - 1]["w"]):
                    errors.append(f"{name}: note {k}: no word {n['at']} in line {n['line']}")
                if any("|" not in c for c in re.findall(r"\{([^{}]*)\}", n["text"])):
                    errors.append(f"{name}: note {k}: cited word without transcription")
            b["ch"].append(d)
        books.append(b)
    return errors, books

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    errors, lessons = check(root)
    errors += check_books(root)[0]
    print("\n".join(errors) or f"{len(lessons)} lessons, no problem")
    sys.exit(1 if errors else 0)
