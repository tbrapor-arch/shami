# The voice of the lessons

Leva-TTS (Levantine Arabic), chosen on 29 December 2026 after a comparison with Azure, Lahgtna and Shami-TTS.

- `voices.py`: who speaks with which voice, and the name of each line's file (a hash of voice + text).
- `generate.py`: records the missing lines, listens back with a Lebanese speech recogniser, retries unclear takes.
- `audio/report.json`: for each line, what the recogniser heard and its score (0 is perfect; look at those over 0.25).

**After editing a dialogue**: the changed line loses its sound until it is recorded again. Run the "Record the voice"
workflow (Actions tab): it records only the missing lines and commits them.

To record the unclear lines again (up to 20 more takes, the better one is kept):
`python3 tools/voice/generate.py --retake 0.25 --out parts && python3 tools/voice/collect.py parts`

The voice gets the lesson's own spelling and vowels. Leva's own text processor stays off: its lexicon changes vowels
(مْنِحْكي became *minħaki*).
