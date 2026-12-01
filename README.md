# Shami · شامي

A free, progressive 100-lesson course in **Lebanese Arabic** (Beirut), in the spirit of the classic
"one lesson a day" method, with **bridge lessons to Modern Standard Arabic** after every revision.

- Explanations in English; Arabic script with partial vowels, plus a transcription line.
- Usage, spelling and transcription follow Lingualism's Lebanese Arabic as the reference standard.
  The course text is written from scratch for this project.
- Synthetic Lebanese voices (Microsoft neural, ar-LB) as a guide to rhythm and melody, not a native speaker.

**Status (December 2026):** restarting from lesson 1 in Lebanese. The syllabus is being reworked.

## Layout

| Path | What |
|---|---|
| `SYLLABUS.md` | the plan (being rewritten for Lebanese) |
| `lessons/Wnn.yaml` | one week: lessons and its bridge lesson (dialogue, notes, words, practice) |
| `audio/<lesson>/<line>.mp3` | synthetic voice for each dialogue line |
| `tools/make_audio.py` | generates the audio (`pip install edge-tts pyyaml`) |
| `tools/build_preview.py` | builds a single-file preview page of one week |
