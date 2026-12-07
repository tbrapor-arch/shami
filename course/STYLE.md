# How a Shami lesson is written

The standard for every lesson, so that anyone (or any session) can continue the course in the same spirit.
Read this, then two or three written lessons, before writing a new one.

## The spirit: the "one lesson a day" method

- **Passive first.** Lessons 1–49: the learner reads aloud, understands, repeats. Nothing is to be learnt by heart.
  From lesson 50, the second wave: each day, also go back to lesson *n* − 49 and say it from the English (the app
  shows the pointer on every lesson from 50 by itself; nothing to add in the YAML).
- **Short, natural, a little funny.** A real scene of Adam's life in Beirut, growing slowly through the course
  (dialogue only, Arabic words): lessons 1–21 about 5–8 lines and 20–35 words; 22–35 about 7–9 lines and 30–45
  words; **36–49: 9–11 lines, 50–65 words**; 50–70: 10–14 lines, 70–100 words; 71–100: 12–17 lines, 95–130 words.
  Sentences get longer rather than more numerous. Most dialogues end on a small twist or joke: the wrong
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
  At the very start of a sentence the course writes il- (ilyōm, iššámis), as it is said from silence; the
  Lingualism readers write l-/CC- there (lyōm, ššámis) and the Hiky dialogues -l: one word, one pronunciation, so
  the course keeps il- for learners and the checker accepts both.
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
| `culture` | a short paragraph on Lebanon linked to the scene: optional up to lesson 35, in every ordinary lesson from 36 |
| `words` | the new words: `ar`, `tr`, `en` (verbs as the perfect "he did", with the form used in the lesson) |
| `exercise1` | Translate: Arabic sentences (`ar`, `tr`, `en`), reusing the lesson's and earlier words: 4 up to lesson 35, 5 from 36, 6 from 50 |
| `exercise2` | Fill in the missing words (`en`, `ar`, `tr`, `gaps`: word numbers to hide): 3 up to lesson 35, 5 from 36, 4 from 50 |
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
Tēta pays in secret, and Adam's first letter in Arabic to his father. Week 6 (verb families, used to, how long): the father answers by voice message (he is coming in two weeks, and
claims his mujaddara is better than Tēta's), Adam learns mujaddara from Tēta and burns the onions, Rāmi works in a
bank in Hamra and has bought Abu Ali's old taxi, Abu Ali tells how the father played football in the street and
ate Tēta's mujaddara every day, Adam buys bread every day to see **Rīm**, the baker's daughter, and the doctor finds
it is his heart, not his stomach. Week 7 (the father's visit): cleaning the father's old room, a photo of his
first love, who is **Imm Rīm (Lēli)**, Rīm's mother; the father, **Karīm**, lands and drives Abu Ali's old taxi from
the airport; the mujaddara contest is won by Adam's plate… made with Imm Rīm; Karīm and Lēli meet again at the
bakery; green shirts for the dinner. Week 8 (second wave starts): the dinner at Tēta's, where **Abu Rīm** (the
baker, Lēli's husband) turns up in a green shirt too; a rainy Thursday that Tēta's knee forecast better than the TV;
Náda reports what Rīm told her (Karīm and Lēli talked an hour at the bakery; Rīm asked if Adam has a girlfriend);
Adam calls Rīm and gets her father first ("the one with the green shirt?"); Adam decides to stay until the summer
and takes a flat in Gemmayzeh, two streets from Tēta, whose window looks onto the bakery (Karīm pays the first
month); Karīm flies back to Paris with Tēta's mujaddara but without his clothes, and says he is coming back in the
summer. Weeks 9–10 (57–66, calendar: 57 = Wed 10 Dec, 62 = Sat 20 Dec, 66 = New Year's Eve): a two-hour bank queue
where an old lady from Gemmayzeh knows everything and tips Adam off that Rīm loves red roses; Adam asks Rīm out
(Monday the 15th, cinema at eight); the barber **Abu Fādi** (Imm Rīm's brother, new cast `barber`) cuts his hair too
short; the film is cancelled by a power cut, the umbrella breaks on the Corniche, best date of Rīm's life; Rāmi and
Náda's "best in Beirut" dinner at the flat; the snow trip at last (Rīm takes a day off; Abu Ali's taxi breaks down);
Náda secretly gets a two-year scholarship to Canada (Adam: go; Tēta not told yet); a storm cuts the street's power
and Abu Rīm brings a blanket, candle and manʔūshe; New Year's Eve at Tēta's with Rīm invited, the power cuts at
midnight, Karīm calls from Paris an hour behind. Weeks 10–12 (67–86; 67 = Sat 3 Jan … 86 = Thu 19 Feb): Náda tells Rāmi (opinions); lunch at Rīm's parents
(polite refusals, the "third no means coffee"); Adam teaches French at a language school in Ashrafieh on Monday,
Thursday and Friday evenings, Abu Ali is his student (French/English loans, ^F and ^E); Tēta finds out about
Canada and says go (70); Rīm describes her family before the wedding of her cousin Fādi (Abu Fādi's son) and Maya
(71–72, Measure VI); Tēta's story: she worked at the same bakery (Lēli's grandfather's) and met Adam's grandfather
there (73, kēn + past = had done); TV news at Abu Rāmi's (74); the family village, Abu Nabīl (new cast
`villager`), Adam is given the olive tree planted the day Karīm was born (75); tabbouleh with Tēta and Rīm (76,
verbal nouns); old photos, Tēta used to follow Karīm and Lēli to the Hamra cinema (78); the novel Rīm lent Adam
(79, topic first); Tēta cheats at cards (80); Samīr from Damascus works at the bakery (81, Syrian vs Lebanese, new
cast `samir`); the school offers Adam a one-year contract (82); family debate, Adam stays a year, Karīm to come in
the summer and bring Adam's clothes (83); Tēta's TV series (85, set expressions); Rāmi at the gym (86, new cast
`coach`). Weeks 13–14 (87–93; story year: Jan–Aug 2026, 87 = Sat 28 Feb, 92 = Wed 15 Apr, 93 = Fri 8 May): Náda books a
one-way ticket to Canada for 15 July, with a one-night stopover in Paris at Karīm's (new cast `agent`); a rainy
Sunday of wishes at the bakery, Adam invites Rīm to Paris and Abu Rīm overhears ("we'll talk"); Karīm phones Tēta:
Adam needn't come to Paris, Karīm comes to Beirut at the end of July for a month and will sleep at Adam's, "closer
to… everything" (Tēta's proverbs); spring cleaning at Tēta's, Rāmi arrives when it's over and washes the pot; the
owner of the language school (new cast `owner`) turns out to be Karīm's old classmate who let him copy; Rīm hears
from Náda that Adam "might" go back to Paris after the year: their first quarrel in the street, and Abu Rīm takes
Adam in for a coffee. Weeks 14–15 (94–100): Adam and Rīm make up at dawn
with a burnt manʔūshe baked with Abu Rīm all night; Adam's last French class of the year, Abu Ali's three words of
French and a French–Lebanese dictionary, Tēta signs up for September; Náda's departure at the airport on 15 July
(Adam sends Karīm a photo of himself and Rīm; Rāmi waves at the wrong girl, as in lesson 1); Náda's voice message
from Canada (Karīm already knew: Tēta told him; the Lebanese baker there knows Abu Ali); Karīm lands on 30 July,
Adam's suitcase stays in Paris again; lesson 100 (Sun 2 Aug), everyone on Tēta's balcony: Abu Rīm says yes to
Paris with Rīm next year (Rīm sleeps at Karīm's, Adam at a hotel), Karīm will come back to Gemmayzeh when he stops
working, Adam washes the pot and is "one hundred per cent Lebanese". **The first course is complete.** Open threads
for the Perfectionnement: Paris with Rīm, Karīm's return, Náda in Canada, Adam's second year (contract Sept–Aug).

Before a week is committed, have its story read cold by a reviewer who sees only the settings and the dialogues:
every surprise must be understandable without the notes, days and places must follow from one lesson to the next,
and nothing may contradict an earlier lesson.

## The Perfectionnement (second course)

Plan and lengths in `perfectionnement/PLAN.md`. Same fields; files `perfectionnement/lessons/pNNN.yaml` with
`n: 100 + NNN`. Story so far: P1–P7 (Sat 28 Aug – Sat 11 Sep 2027): Adam and Rīm back from a month in Paris, where
Adam proposed and Rīm said "ask my father first"; Náda home from Montreal for the summer, in love with Ghassān, the
son of the Lebanese baker there, and back to Canada on 12 Sep; Karīm will stop working at the end of 2027 and move
back to Gemmayzeh; Adam heads the French department, Abu Rīm joins the beginners' class; Tēta has fixed the formal
visit to ask for Rīm's hand for Sunday 19 Sep at six, Abu Rāmi leading the family and Karīm on the phone.
P8–P14 (Tue 14 – Sun 26 Sep 2027, conditionals): Rāmi coaches a nervous Adam on the Corniche; Tēta and Imm Rāmi
teach the customs (sweets, red roses, "we won't drink your coffee unless you give us Rīm"); Karīm, on the phone,
remembers the question he never asked Lēli's father ("if I hadn't left, there'd be no Adam"); the formal visit on
the 19th: Abu Rīm says "we'll talk…", asks Adam whether the manʔūshe was burnt, likes the honest answer, and the
coffee is drunk; Náda, in Montreal, hears the news from the Lebanese baker there (Abu Ali phoned him) before the
family's message; the rings at the Bourj Hammoud gold souk, Tēta bargains them down with a plate of mujaddara.
Adam and Rīm are engaged. Next: week 3 (P15–P21), Karīm moves back, the passive.
P15–P21 (4–19 Dec 2027, the passive; from here each lesson sweeps a vocabulary theme with a "Words of the theme"
box): Karīm, retired, rents the second-floor flat above Tēta's in her yellow house (the landlady owns that floor);
Rāmi serves him at the bank in Hamra, formally, and the old lady of the bank queue knows everything again; Abu
Ali, once an electrician, blows the fuse; the removal men haul the wardrobe up the façade and Adam's clothes from
Paris finally arrive, too small; Tēta's broken plate (she broke it herself); the welcome dinner cooked by Tēta and
Lēli together. Next: week 4 (P22–P28), news and the street, fuṣḥa in daily life.
P22–P28 (10–23 Jan 2028, fuṣḥa in daily life): the evening news at Tēta's (ministers, parliament, a storm announced
for Thursday, Tēta's knee knew first); the building meeting, where Karīm raises his hand to ask a question and is
elected chairman; parking hunt and a closed museum; the school's tenth birthday, Adam's speech in Lebanese and
Abu Ali's endless one; a second storm on the radio, ended at noon as Tēta's knee predicted; Samīr asks for a raise
and Abu Rīm's "we'll talk" now means yes.
P29–P35 (29 Jan–13 Feb 2028, relative clauses): Abu Ali's box of old photos (his grandfather's thirty grandchildren,
a cousin in Australia, his late wife Imm Ali, his cousin; and young Tēta by her window, "your grandfather got her");
Tēta tells Juḥa and his donkey to Karīm, worn out by the neighbours (Tēta is the neighbour downstairs); a power cut,
by candlelight the war years: the shelter, cards (Tēta cheated even then), Karīm at eight crying at night and little
Lēli bringing him ka3k; Tēta's 80th (Sun 6 Feb), a failed surprise (Abu Rīm drove two streets), the family photo
book, Náda on video; sayings and characters (Abu Ali is "sociable, not nosy"); the village with Karīm and Rīm, the
house where Karīm's father was born, the fig tree, Adam is given his grandfather's pruning shears.
P36–P42 (19 Feb–19 Mar 2028, messages and registers): the formal invitation to the engagement party (Sat 11 Mar,
Cedar restaurant, Gemmayzeh), sent through Abu Ali; Adam's Paris suit too tight, Tēta teaches him the tie; Imm Nabīl
dies (Thu 24 Feb), funeral and condolences in the village; the party: mabrūk and 3a-ʔbēlak, Samīr has a girl his
mother chose in Damascus ("nothing official yet"); Karīm's formal e-mail to the municipality about the street
light, fixed next day by Abu Ali's cousin; Náda's flu in voice messages, Ghassān brings her soup, Tēta invites him
for the summer and will tell Imm Rāmi herself; the complaint at the Cedar (30% off; kibbeh promised for the
wedding, place not yet decided).
P43–P49 (25 Mar–4 Jun 2028, work and money): Samīr plans his own bakery in Mar Mikhael (17,000 dollars, 7,000 saved);
Abu Rīm, sent by Lēli, puts in 5,000 for 20% of the profit; Rāmi's bank lends 5,000 at 12% over two years (about 235
a month) two days before a bank strike, the manager a customer of the bakery; Samīr keeps the night shift at Abu
Rīm's; Tēta bargains the rent down to 1,000 (door at the owner's expense, half the first month); Samīr hires Zēna,
Abu Ali's granddaughter, for weekends; the opening on Sun 30 Apr: Abu Ali first customer, a Brazilian visitor whose
grandfather was Abu Ali's father's cousin, the girl Samīr's mother chose is called Hāla; first month's profit 2,500,
and Abu Ali takes a handful of zaatar a day "for Tēta's breakfast".
P50–P56 (10 Jun–9 Jul 2028, idioms of the body, exaggeration, irony): Fairuz on Tēta's radio, the band for the
wedding (Sat 26 Aug 2028) says yes, Tēta will sing one song; a zajal night at Abu Nabīl's, Abu Ali and Abu Nabīl
neck and neck; at a comedy in Hamra Rāmi lets slip he has his eye on a girl (nobody knows who yet); Tēta's records
on the roof, the old record player fixed by Abu Ali and broken again, Tēta chooses a moon song her husband sang to
her; Adam's school team beats Rāmi's bank team 42–41; the "zaatar thief" turns out to be the shop owner keeping it
safe.
P57–P63 (15 Jul–6 Aug 2028, modern life): Tēta's phone falls in the coffee pot, a yellow one replaces it, the
photos are "on the clouds"; the old taxi breaks down on the motorway and is fixed for one last trip, the wedding
procession, paid by Karīm; Abu Rīm burns his hand (Thu 20 Jul), a week's rest, Lēli at the till; the internet fails,
the honeymoon in Cyprus is booked through the travel agent; the generator man raises the price, Abu Ali exposes the
meter, and the wedding party will be in our street with free power; Zēna films Tēta's kibbeh, ten thousand views.
Náda lands on Mon 7 Aug.
P64–P70 (8–28 Aug 2028, the wedding): Náda arrives with Ghassān, who sleeps at Abu Ali's and takes the bakery night
shift; Tēta runs the calendar; the seating plan puts Abu Nabīl behind the generator, Samīr adds two chairs for Hāla
and her mother, Rāmi one "for someone"; Fri 25 Aug the guests arrive (Hāla and Imm Hāla from Damascus, Abu Ali's
cousin from Australia) and the Cedar brings a tray of kibbeh made from Tēta's video; Sat 26 Aug the zaffe, Abu Ali
driving the old taxi one last time with an olive tree from Tēta's land on the roof, until it stops at the party;
speeches: Karīm without his glasses, Abu Ali's four long verses, Tēta's song, and Rāmi's chair was for Zēna (Abu Ali
answers "we'll talk"); the olive tree planted a minute before midnight; Sun 27 Aug Imm Hāla invites Samīr's family
"for coffee", Imm Rāmi approves of Ghassān (his father comes next summer); Adam and Rīm fly to Cyprus. The
Perfectionnement is complete (P70, Conclusion).
