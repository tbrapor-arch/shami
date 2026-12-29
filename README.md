# Shami · شامي

A free course in **Lebanese Arabic** (Beirut), in the spirit of the classic "one lesson a day" method: 100 short
lessons, each a dialogue with notes, new words and practice, and a revision every seventh lesson.

- Explanations in English; Arabic script with Lingualism-style partial vowel marks, and the transcription word by
  word under the Arabic.
- Spelling, word choice and transcription follow **Lingualism's Lebanese Arabic** as the reference standard. The
  dialogues, notes and exercises are written from scratch for this course.
- The story: Adam grew up in Paris and comes to Beirut for the first time, to his uncle's family and his grandmother.

**Status (3 December 2026):** weeks 1–7 written (lessons 1–49). Synthetic voice (Leva-TTS) for the Perfectionnement.

## The app
`make app` writes `app/dist/index.html`, one self-contained page that works offline (progress kept in the browser).
On every push to `main`, `.github/workflows/pages.yml` publishes it on GitHub Pages as an installable app.
One-time setup: Settings › Pages › Source: GitHub Actions.

Tabs: **Lessons** (the 100 lessons, next lesson, lesson page with numbered note pop-ups, literal translations, culture notes, two exercises, tap a word for its meaning,
transcription / vowel marks / English on and off), **Words** (every word taught, searchable), **Review** (new words
of finished lessons at 1, 3, 7, 16, 35 days), **Settings** (display, progress file).

## Sync and the optional private module
Settings › Sync between devices (published app only): paste a GitHub **fine-grained token** with *Gists: Read and
write*. Progress is kept in a secret gist (`shami-progress.json`) and merged when the app opens and a few seconds after
each change (earliest finish date per lesson; for done / not done the latest change wins; latest review per word).
The token stays in that browser and is sent only to GitHub.

The app can also load an extra module from the owner's private repo: a **Library** tab appears only on a device whose
token can read that repo (*Contents: Read-only* on it). Nothing of the module is in this repo or in the published page.
Loader (`Priv` in `app/index.template.html`): the private repo's `module/index.json` lists files with content hashes;
`app.css`, `app.js` and the data files are fetched through the GitHub API, cached in the browser by hash (works offline),
then `window.ShamiPrivate.init(loader)` / `.route(hash)` are called; `window.SHAMI` gives the module the page's helpers.
`tools/site.py` puts a Content Security Policy in the published page (only the page's own script, by hash, and blob:
scripts; network only to GitHub's API), so neither the page nor a module may use inline `on…=` handlers.

## Layout
| Path | What |
|---|---|
| `course/syllabus.yaml` | the plan of the 100 lessons |
| `course/cast.yaml` | the characters |
| `course/lessons/NNN.yaml` | one lesson: dialogue (Arabic, transcription, English), notes, new words, practice |
| `course/perfectionnement/` | the second course (B1 → B2): `PLAN.md`, `syllabus.yaml`, `lessons/pNNN.yaml` (numbered 101–170 inside, shown as P1–P70) |
| `course/books/<id>/` | old Lebanese texts free of rights (Lessons › Books): `book.yaml`, `chNN.yaml` in the lesson line format |
| `audio/` | the synthetic voice of the Perfectionnement, one mp3 per line (non-commercial: `audio/LICENSE.md`) |
| `tools/voice/` | how the voice is made and checked; `.github/workflows/voice.yml` runs it |
| `app/index.template.html` | the app; `tools/build_app.py` fills it with the lessons and fonts |
| `tools/lint.py` | checks the lessons (every Arabic word has its transcription word, notes point at a real word) |
| `tools/smoke.py` | clicks through every lesson in a phone-sized browser |

## Writing a lesson
Read `course/STYLE.md` first: the spirit of the method, the conventions, the fields of a lesson file and the story
so far. Then `python3 tools/lint.py` (or `make lint`) checks the lesson and `make smoke` clicks through the app.

Licences: code MIT (`LICENSE`), course text CC BY-SA 4.0 (`LICENSE-CONTENT.md`), recordings non-commercial (`audio/LICENSE.md`), fonts OFL.
