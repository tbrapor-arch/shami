# How a Shami lesson is written

The standard for every lesson, so that anyone (or any session) can continue the course in the same spirit.
Read this, then two or three written lessons, before writing a new one.

## The spirit: the "one lesson a day" method

- **Passive first.** Lessons 1–49: the learner reads aloud, understands, repeats. Nothing is to be learnt by heart.
  From lesson 50, the second wave: each day, also go back to lesson *n* − 49 and say it from the English.
- **Short, natural, a little funny.** A real scene of Adam's life in Beirut, 4 to 18 lines depending on the week
  (see `syllabus.yaml` and the pacing table in `README.md`). Most dialogues end on a small twist or joke: the wrong
  man at the airport, Tēta's SIM card, the café without croissants, the father who cooks.
- **Meet first, explain after.** A form appears in the dialogue (often a lesson or two before its turn), the note
  explains only what the learner needs now, and the full picture waits for the revision lesson. Notes say so:
  "take it as it is for now", "we'll come back to it", "you will meet it in lesson 20".
- **Reassure.** Short encouraging words at the start of a series (`intro`) and at the end of a revision (`closing`).
  The learner is never told that something is hard.
- **Everyday words first.** Greetings, family, home, food, numbers, time, town, shopping, common verbs; the scene
  decides which. A new word comes back in the following lessons.
- **One step at a time.** One main grammar point per lesson; every 7th lesson is a revision with no new grammar.

## Conventions

- **Lebanese Arabic of Beirut**, with Lingualism's books as the standard for word choice, spelling and
  transcription: ɧ ʂ ɖ ʈ ʐ, 3 = ع, ʔ, ē ō, stress accent where the rule doesn't give it, the article written il
  after a consonant and -l otherwise, `^F` for a French word said the French way (shown as a small F).
- **Arabic script** with partial vowel marks, as Lingualism prints it; ق kept where Beirut says ʔ.
- **Explanations in English.** Notes cite every Arabic word as `{Arabic|transcription}`, are specific to one word or
  pair (never one note for several numbers), and refer back to the lesson where something was met.
- **Literal translations** (`lit`) where the Arabic phrasing differs from the English, in the "word-for-word" style:
  `my-name nice`, `there-is electricity`.
- Every sentence is written from scratch for this course; nothing is copied from any book.

## The parts of a lesson (`lessons/NNN.yaml`)

| Field | What |
|---|---|
| `title` | en, ar, tr |
| `intro` | optional: a few encouraging lines at the start of a series (lessons 1, 8, 15…) |
| `setting` | one or two sentences: where, who, what is going on |
| `dialogue` | lines: `who` (key of `cast.yaml`), optional `stage`, `ar`, `tr`, `en`, optional `lit` |
| `notes` | `line`, `at` (word number in the line, counted from the right in the Arabic), `text` |
| `boxes` | optional: `title`, `text`, for pronunciation or a small table (numbers…) |
| `culture` | optional: a short paragraph on Lebanon linked to the scene |
| `words` | the new words: `ar`, `tr`, `en` (verbs as the perfect "he did", with the form used in the lesson) |
| `exercise1` | Translate: 4 Arabic sentences (`ar`, `tr`, `en`), reusing the lesson's and earlier words |
| `exercise2` | Fill in the missing words: 3 sentences (`en`, `ar`, `tr`, `gaps`: word numbers to hide) |
| `review: true` | revision lessons: the dialogue is a short text, then `review_sections` (`title`, `text`, `rows` of [Arabic, transcription, English with the lesson number]) and `closing` |

In `ar` and `tr`, the number of words must match (a separate `w` "and" counts with the next word, as و is joined
in Arabic): the app puts each transcription word under its Arabic word. `python3 tools/lint.py` checks this.

## The story so far

Adam (mid-twenties, grew up in Paris, his father left Beirut before he was born) comes to Lebanon for the first
time. Week 1: the airport (Rāmi greets the wrong man first), the taxi driver Abu Ali, the uncle's flat in Achrafieh
(Imm Rāmi, the power cut and the generator), Náda and the family photos, Tēta's spare SIM card, a voice message to
his mother. Week 2: a café in Mar Mikhael (no croissant, ka3ke), plans to see the sea and Hamra (Adam is hungry),
the first visit to Tēta in Gemmayzeh (mujaddara "lentils, rice… and love"), lunch (Adam's father cooks every
Sunday, to Tēta's amazement), the neighbour turns out to be Abu Ali, a sunset walk on the Corniche, a voice message
to his father ("do you want to come here?"), which prepares the father's return later in the course.

Week 3 (the past): breakfast and "what did you do yesterday?", Byblos with Abu Ali (Adam slept in the taxi), lemons
at the greengrocer's, Adam's watch still on Paris time, Tēta sends him to the bakery with an endless list, Tēta
teaches him Lebanese coffee ("now wash the pot!"). Week 4 (future, plurals, endings): from lesson 22 **Adam sleeps
at Tēta's in Gemmayzeh**; Saturday in the mountains, Sunday at the sea and lunch at Abu Rāmi's (Abu Ali is his old
friend), "come with us every Saturday, and Tēta too", a service to Náda's university in Hamra (leave the route and
it is a taxi), Tēta sets his watch to Beirut time, his birthday present is a coffee pot ("the pot is for you, the
coffee is for us"). Week 5 (longer sentences): Tēta's photo album (Adam's father as a child, in this house), Abu
Ali says the brothers were little devils, the baker's daughter who said Adam is cute, "if it rains we stay in and
Rāmi washes the pot", the mountains with Tēta ("my coffee is the best thing in Lebanon"), the restaurant bill that
Tēta pays in secret, and Adam's first letter in Arabic to his father. **Lesson 36 should bring the father's answer.**

Before a week is committed, have its story read cold by a reviewer who sees only the settings and the dialogues:
every surprise must be understandable without the notes, days and places must follow from one lesson to the next,
and nothing may contradict an earlier lesson.
