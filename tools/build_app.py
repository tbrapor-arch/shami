"""Build the reader app: one self-contained page, app/dist/index.html (works offline, progress kept in the browser).
Reads course/syllabus.yaml, course/cast.yaml, course/lessons/*.yaml and the Perfectionnement
(course/perfectionnement/syllabus.yaml and lessons/*.yaml, numbered 101–170, shown as P1–P70), checks them (tools/lint.py), embeds the
fonts of app/fonts/ and writes the page from app/index.template.html.
Usage: python3 tools/build_app.py"""
import base64, glob, json, os, sys
import yaml

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lint
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "voice"))
import voices

FONTS = [  # family, weight, style, file, unicode-range
    ("Naskh", 400, "normal", "noto-naskh-arabic-arabic-400-normal.woff2", "U+0600-06FF,U+0750-077F,U+08A0-08FF,U+200C-200E,U+FB50-FDFF,U+FE70-FEFF"),
    ("Naskh", 600, "normal", "noto-naskh-arabic-arabic-600-normal.woff2", "U+0600-06FF,U+0750-077F,U+08A0-08FF,U+200C-200E,U+FB50-FDFF,U+FE70-FEFF"),
    ("Tr", 400, "normal", "noto-sans-latin-400-normal.woff2", "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"),
    ("Tr", 400, "normal", "noto-sans-latin-ext-400-normal.woff2", "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"),
    ("Tr", 500, "normal", "noto-sans-latin-500-normal.woff2", "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"),
    ("Tr", 500, "normal", "noto-sans-latin-ext-500-normal.woff2", "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"),
    ("Tr", 400, "italic", "noto-sans-latin-400-italic.woff2", "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"),
    ("Tr", 400, "italic", "noto-sans-latin-ext-400-italic.woff2", "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"),
    ("UI", 400, "normal", "atkinson-hyperlegible-latin-400-normal.woff2", "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"),
    ("UI", 400, "normal", "atkinson-hyperlegible-latin-ext-400-normal.woff2", "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"),
    ("UI", 700, "normal", "atkinson-hyperlegible-latin-700-normal.woff2", "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"),
    ("UI", 700, "normal", "atkinson-hyperlegible-latin-ext-700-normal.woff2", "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"),
]

def font_css():
    out = []
    for fam, w, st, f, rng in FONTS:
        b = base64.b64encode(open(os.path.join(ROOT, "app", "fonts", f), "rb").read()).decode()
        out.append(f"@font-face{{font-family:{fam};font-weight:{w};font-style:{st};font-display:swap;"
                   f"src:url(data:font/woff2;base64,{b}) format('woff2');unicode-range:{rng}}}")
    return "\n".join(out)

def main():
    errors, lessons = lint.check(ROOT)
    book_errors, books = lint.check_books(ROOT)
    errors += book_errors
    if errors:
        print("\n".join(errors))
        sys.exit("lint failed: fix the lessons first")
    plan = lint.load_plan(ROOT)
    cast = yaml.safe_load(open(os.path.join(ROOT, "course", "cast.yaml")))
    spoken = 0
    for l in lessons:
        if l["n"] <= 100: continue   # only the Perfectionnement has a voice so far
        for ln in l["dialogue"]:
            k = voices.find(ROOT, ln)
            if k: ln["au"] = k; spoken += 1
    data = {"plan": plan, "cast": cast, "lessons": lessons, "books": books}
    js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = open(os.path.join(ROOT, "app", "index.template.html")).read()
    page = page.replace("/*FONTS*/", font_css()).replace("/*DATA*/null", js)
    os.makedirs(os.path.join(ROOT, "app", "dist"), exist_ok=True)
    out = os.path.join(ROOT, "app", "dist", "index.html")
    open(out, "w").write(page)
    print(f"{out}: {len(lessons)} lessons, {spoken} spoken lines, {len(page) // 1024} KB")

if __name__ == "__main__":
    main()
