# Shami · شامي

A free course in **Lebanese Arabic** (Beirut), in the spirit of the classic "one lesson a day" method: 100 short
lessons, each a dialogue with notes, new words and practice, and a revision every seventh lesson.

- Explanations in English; Arabic script with Lingualism-style partial vowel marks, and the transcription word by
  word under the Arabic.
- Spelling, word choice and transcription follow **Lingualism's Lebanese Arabic** as the reference standard. The
  dialogues, notes and exercises are written from scratch for this course.
- The story: Adam grew up in Paris and comes to Beirut for the first time, to his uncle's family and his grandmother.

**Status (December 2026):** week 1 written (lessons 1–7). No audio for now.

## The app
`make app` writes `app/dist/index.html`, one self-contained page that works offline (progress kept in the browser).
On every push to `main`, `.github/workflows/pages.yml` publishes it on GitHub Pages as an installable app.
One-time setup: Settings › Pages › Source: GitHub Actions.

Tabs: **Lessons** (the 100 lessons, next lesson, lesson page with numbered note pop-ups, tap a word for its meaning,
transcription / vowel marks / English on and off), **Words** (every word taught, searchable), **Review** (new words
of finished lessons at 1, 3, 7, 16, 35 days), **Settings** (display, progress file).

## Layout
| Path | What |
|---|---|
| `course/syllabus.yaml` | the plan of the 100 lessons |
| `course/cast.yaml` | the characters |
| `course/lessons/NNN.yaml` | one lesson: dialogue (Arabic, transcription, English), notes, new words, practice |
| `app/index.template.html` | the app; `tools/build_app.py` fills it with the lessons and fonts |
| `tools/lint.py` | checks the lessons (every Arabic word has its transcription word, notes point at a real word) |
| `tools/smoke.py` | clicks through every lesson in a phone-sized browser |

## Writing a lesson
One file per lesson in `course/lessons/`. In a dialogue line, `ar` and `tr` must have the same number of words (a
separate `w` "and" counts with the next word, as the Arabic joins و). A note points at a word with `line` and `at`
(word number in the line, from the right in the Arabic). In notes, cite a word as `{Arabic|transcription}`.
`^F` before a word marks a French word said the French way (shown as a small F).

Licences: code MIT (`LICENSE`), course text CC BY-SA 4.0 (`LICENSE-CONTENT.md`), fonts OFL.
