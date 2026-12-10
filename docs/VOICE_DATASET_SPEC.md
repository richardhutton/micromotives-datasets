# Voice dataset: design

Rich's design, brought up to date on 2 December 2026 with every decision made in discussion
that day. Earlier drafts and the change requests that led here are in git history.

**Voice-v6 (7 December 2026) supersedes parts of this design;** where they disagree, v6 wins.
The decisions and the sign-off with micromotives-training are in `docs/VOICE_V6_PLAN.md`, the
formats in `docs/VOICE_FORMAT.md`. In short: one task, `speak` (frontier version in, the
person's own words out), for chat (spoken, BNC) and for experiment quotes (written, BES);
no earlier conversation in any prompt and no "reply in the conversation" examples; short BNC
examples; Haiku frontier versions for BES answers; three BES questions held out; the BES
`quote` task kept as it was.

## Purpose

Build one persona → text dataset from two sources and train one voice model on it, so that it
learns how UK people talk and how they explain their views in their own words.

- **Spoken BNC2014**: everyday conversation, for how people sound.
- **British Election Study Internet Panel (BES)**: written answers to opinion questions, for how
  people explain a view.

One file, one schema, one training run.

### What the voice model is for

1. **Chat with profiles.** The model speaks as a profile, for example one of the 1,062
   Innovation Panel profiles. Its input is the profile's persona, so the persona it learns from
   is the persona a profile carries (Step 3).
2. **Quotes for experiment answers, at run time.** The experiment model answers the outcome.
   The voice model is then given persona, condition, outcome and that answer, and writes the
   person's reason in their own words. This only happens for the respondents someone is looking
   at. BES teaches this, because its open-ended answers are real people's reasons.

Quotes are **not** added to the experiment dataset, and there is **no on-policy distillation**.
The experiment model trains only on real answers and never on synthetic text, so it cannot
inherit the voice model's narrowed spread or its habits. Serving two models is accepted. The
voice model's base can be chosen freely; it no longer has to share a tokenizer with the
experiment model.

Run-time quotes follow the November design: a small sample per segment, more on demand,
checks on every quote, each respondent's quote cached so it never changes, always labelled
simulated.

### What each source teaches

| Source | Task | What the model learns | Used for |
|---|---|---|---|
| BNC | generate | Given who the speaker is, the setting and topic, and what the others just said, produce what they said next, with real speech habits (fillers, false starts, `[laughs]`, trailing off). | chat |
| BNC | restyle | Given the plain content, say it the way this person said it. | chat at run time: a content step that knows the profile's real answers writes what they would say in plain English, and the voice model says it in their voice (`docs/VOICE_FORMAT.md`) |
| BES | generate | Given who the person is and the question (plus the party, for vote questions), write their own reason: what they focus on, the words they choose, how long and blunt they are. | run-time quotes, and opinion turns in chat |

BES has no restyle task. Its answers were typed into a form in fairly standard English, so a
bland version came out almost identical to the original and the model would learn to copy its
input. BES voice is in the choice of words and the argument, which only the generate task can
teach, because there the model has to find the words itself.

## Inputs

**BNC2014.** Spoken BNC2014 XML, from corpora.lancs.ac.uk/bnc2014/signup.php, held in
`data/raw/bnc2014/`. One file per recording, with a header (recording metadata and a
`<speakerInfo>` block), then turns as `<u n="..." who="S0123">` elements. 1,251 recordings.

**BES.** We hold newer files than the 1–25 release, covering it fully:
- Open-ended answers ("Strings"), waves 1–30: `BES2024_W30Strings_v30.1.sav`.
- Panel, waves 1–31: `BES2024_W31_Panel_v31.05.sav`, for each person's demographics at the wave
  they wrote.

Both are in `data/raw/bes_panel/`. Raw files never enter git.

## Step 1: Select and chunk text

### BNC2014: one row per speaker stretch

For each conversation, for each adult speaker:

1. Walk the speaker's turns in order.
2. Gather turns into one row until the speaker's own word count reaches 100. One long turn can
   carry a row past 150 (about 3% of rows).
3. Close the row early and start a new one at `<pause dur="long"/>`, or at an event that
   interrupts the recording ("abrupt end", "recording skips"). Other events are dropped without
   splitting.
4. Put every other speaker's turns that fall between the speaker's first and last turn into
   `prior`, in order, one per line, prefixed with the speaker ID (`S0235: ...`). Unknown speakers
   keep the corpus codes (`UNKMALE`, `UNKFEMALE`, `UNKMULTI`) and appear only in `prior`.
5. Cap `prior` at 250 words, keeping whole turns from the end backwards. If turns were dropped,
   the first line is `[...]`.
6. Drop a row where the speaker has under 30 words.
7. Drop a row where fewer than three of the speaker's words are content words (anything beyond
   fillers and backchannel: yeah, mm, okay, I know, right).
8. Drop speakers under 18. No profile is a minor.

Built: 91,585 rows from 630 adult speakers (`scripts/build_voice_bnc.py`).

### BES: one row per answer

**Questions.** Opinion and reason questions only:
- most important issue (30 waves) and long-run most important issue;
- EU referendum "what matters most";
- reasons for a vote or a non-vote (general election, EU election, other reason for vote);
- what changed your view;
- why a party will win;
- what they like or dislike about a leader;
- positive and negative things about leavers and remainers;
- vaccine fears, contacting an MP, and global issues.

"Other, please specify" fields (party names, websites, newspapers) are left out because they
are not opinions.

**Filtering.**
- Drop empty answers, BES's blank codes (`__NA__`, `-99` and the like), "don't know", "none",
  "nothing", and answers under three words.
- Drop respondents under 18.
- Keep the raw text. Spelling, grammar and punctuation are never corrected.

**Stock phrases.** Short answers repeat heavily: 59% of most-important-issue answers exactly
repeat another, and the 20 commonest phrases make up 31% of them. Answers of 8+ words are 99%
unique. So:
- Keep **all answers of 8+ words** (101,698; mean 15.6 words).
- Take about **44,000 answers of 3–7 words, only from wordings that one person wrote**. There
  are 108,626 such answers, so the topic stays and each person's own phrasing of it gets in,
  but "cost of living crisis" repeated thousands of times does not.
- Wording is compared after lower-casing and stripping punctuation. A near-duplicate check on
  the wording (shingles and MinHash, run locally) also catches small variants such as typos and
  an extra "the". It never merges answers by meaning, because different wordings of the same
  idea are exactly what a voice model should learn.

`prior` is empty for BES.

## Step 2: Markup to text (BNC)

One fixed spelling per marker: lowercase, square brackets, third-person present, a word of its
own, never attached to another word. Markers are ordinary text to the tokenizer, so any variant
would split the signal. No marker is invented for anything not in the source markup.

| Source markup | Output |
|---|---|
| `<vocal desc="laugh"/>` | `[laughs]` |
| `<vocal desc="cough"/>` | `[coughs]` |
| `<vocal desc="sigh"/>` | `[sighs]` |
| `<vocal desc="yawn"/>` | `[yawns]` |
| `<vocal desc="gasp"/>` | `[gasps]` |
| `<vocal desc="sneeze"/>` | `[sneezes]` |
| `<vocal desc="whistle"/>` | `[whistles]` |
| `<vocal desc="misc"/>`, `<vocal desc="nonsense"/>` | drop |
| `<anon type="name"/>` (any nameType) | `[name]` |
| `<anon type="place"/>` | `[place]` |
| `<anon type="telephoneNumber"/>` | `[number]` |
| `<anon type="address"/>` | `[address]` |
| `<anon type="email"/>` | `[email]` |
| `<anon type="dateOfBirth"/>` | `[date]` |
| all other `<anon>` types | `[detail]` |
| `<unclear>word</unclear>` | the word |
| `<unclear/>` | drop |
| `<trunc>` | keep the fragment, no marker |
| `<pause dur="long"/>` | row boundary, no marker |
| `<pause dur="short"/>` | drop |
| `<event/>` | drop (two kinds also split the row; Step 1) |
| `<shift new="singing"/>` ... `<shift new="normal"/>` | keep the words, no marker |
| `<foreign lang="...">` | keep the words, no marker |

The build fails on any bracketed token in `text` or `prior` outside this table, apart from the
`[...]` that opens a capped `prior`. The check was mutation-tested: emitting `[laugh]` fails the
build.

## Step 3: Persona

### `persona`: what goes in the prompt

The voice model speaks as a profile, so `persona` holds only fields a profile carries at chat
time. All three sources (BNC, BES, the Innovation Panel profiles) use one scheme. The scheme only
merges, never splits: a category exists only where every source can supply it. The mapping is in
`data/catalog/voice_persona_crosswalk.json`.

| Field | Categories | BNC | BES | Profiles |
|---|---|---|---|---|
| age_band | 18-29, 30-39, 40-49, 50-59, 60-69, 70+ | exact age, else its decade band | age | dvage |
| gender | female, male | gender | gender | sex |
| region | the 12 ONS regions | dialect area, else town lived in | gor ("East" = East of England) | gor_dv |
| education | Degree or other higher education; A level or equivalent; GCSE or below | edqual | p_edlevel | hiqual_dv |
| work | working; student; retired; not working | occupation text, read by rule | p_work_stat | jbstat |
| ethnicity | White, Mixed, Asian, Black, Other | not recorded | p_ethnicity2 | racel_dv |
| marital_status | married or civil partnership; living with partner; single; separated; divorced; widowed | not recorded | p_marital | mastat_dv |

Rulings (rich, 2 December):
- HND-type qualifications (the panel's "Other higher degree") count as degree level. BES's own
  education level already does this for nursing, teaching and university diplomas.
- Postgraduate merges into degree, because the panel doesn't separate them.
- Unemployed merges into "not working", because BNC's occupation text can't tell unemployed from
  caring or illness.
- BES "in a relationship, not living together" counts as single, as the panel records it.
- Ethnicity uses the census groups: Roma counts as White, Arab as Other.

BNC region is mostly the speaker's dialect area, which may differ from where they live. For a
voice model that is arguably the better signal. The town-to-region table for speakers without a
dialect area was written by hand and checked by rich (2 December); it is in
`data/catalog/bnc2014_regions.json`.

### `persona_source`: kept, never prompted

Everything else a source records stays on the row for analysis: BNC accent, town, nationality,
first language, occupation, social grade and NS-SEC class; BES party ID, EU vote, income band
and class. Where the BNC occupation is student, social grade and class are left blank, because
the BNC gives students grade E.

For BES, persona and persona_source come from the panel wave the answer was written in.
Rulings for BES (2 December):
- **Education carried forward**, and only education: when the answer's wave has no education
  value and the person is 25 or over, the most recent earlier wave's value is used, and the row
  records it in `education_from_wave`. Education rarely changes after 25. Party, work and income
  are never carried forward, because they move.
- **Encoding**: the panel file stores its income labels double-encoded, so they read as "Â£"
  whatever encoding is chosen. They are repaired on read so that "£" comes out as "£".

### Field dropout at training time

Ethnicity and marital status exist for BES and the profiles but never for BNC. Left alone, a
persona that has them would signal "written BES answer", and every profile in chat would look
like one. The export blanks persona fields at random so that whether a field is present carries
no information about the source.

### Why so few fields

The text teaches the voice and the persona only points at which group to draw from. What we
want out is a plausible member of that group. With 630 BNC speakers, fine-grained personas would
leave one speaker per group, and the model would copy that one person's voice onto every profile
that lands there. Broad fields keep many speakers in each group, so the model has to learn the
spread within it.

## Step 4: Context

At most about 15 words.

**BNC: `"{setting}; {topic}"`.**
- Setting comes from the header's `rec_loc` (445 free-text values) and `relationships`.
  - `rec_loc` maps to one of: at home, at work, in a cafe, pub or restaurant, at a school or
    university, on a journey, on holiday, out and about. A location naming only a town gives no
    place.
  - `relationships` uses the BNC's own categories as recorded, so "Close family, partners, very
    close friends" reads "with close family or friends", never "with family" alone.
- Topic is written by the blanding model from `prior` and `text`, at most six words, and stored
  in `topic`. Until that pass runs, it is the first three items of the header topic list. If the
  header is prose (one of those items runs past five words), the context is the setting alone.
- The full header topic list is never stored on the row; it can be looked up by
  `conversation_id`.

**BES:** the question as respondents saw it, word for word from the BES questionnaire for that
wave (`data/raw/bes_panel/bes_questions.pdf`), never the Strings file's internal variable label.
Wording can change by wave (the EU question was reworded in wave 15), so it is taken per question
per wave. These questions are short already, so they are not shortened. For questions about a
vote, the row also carries the party they chose, in its own field `answer` (not added to the
context), because "why did you vote Labour" needs Labour to make sense. That is the vote at that
wave, which can differ from party identification (kept in `persona_source`). This matches the
run-time quote, where the experiment model's answer fills the same slot (`docs/VOICE_FORMAT.md`).

Where a wave's questionnaire is not in our PDF (wave 18, for one), the wording comes from the
variable label and the row records `question_source: "label"` (otherwise `"questionnaire"`). BES
publishes each wave's questionnaire, so these are to be confirmed and replaced.

## Step 5: Frontier version

**BNC rows only.** The blanding instruction is also the run-time content step's "say it plainly" instruction, run by the same model, so the plain text the voice model gets in chat looks like what it trained on. For every BNC row, a model writes a plain version of `text`: same meaning, neutral standard English,
no dialect, slang, fillers, false starts or markers. It goes in `bland`. For BNC rows the same
pass writes `topic`.

Rule for the blanding model: change the voice, keep every point. Add nothing, drop nothing.

`bland` is only ever an input (the restyle task), never a target, so its own style is not
learned. But if it adds or drops a point, the restyle task teaches the model to invent or drop
content. Reconstructing text from a paraphrase is known to cause invented content (TinyStyler,
citing Jangra et al. 2022). So **every pair is checked automatically for meaning, not just a
sample**, and pairs that fail are regenerated or dropped. A length guard rejects a bland under
half the length of its text. Fillers and repeats are only about a tenth of a typical BNC stretch
(a median of 89% of its words are content), so a faithful bland should come out at roughly three
quarters of the original or more, and the guard catches only gross losses; the meaning check
catches the rest. After the pass, the report gives the bland-to-text length ratio across all
rows, and anything that doesn't fit that picture is flagged (rich, 2 December).

**BES rows get no frontier version and no restyle task** (rich, 2 December). BES answers are typed
into a form, so they are already close to standard English, and their voice lies in the choice
of words and the argument, which a frontier version keeps. Restyle on BES would teach the model to copy
its input. BES is used for the generate task only, which is already the shape of a run-time
quote: persona and question in, the person's own reason out.

This is the one paid step, now about 19,000 BNC rows. It runs only after rich approves a dollar
figure.

### Step 5b: Punctuating BNC targets (voice-v7, rich, 10 December)

BNC2014 is transcribed with question marks and nothing else, so up to v6 every BNC target was
one unbroken stream of words while its frontier version was punctuated, and the voice model
learned to turn sentences into a stream. About a fifth of targets also stopped part-way through
a sentence, where an interruption or a long pause broke the turn, and the frontier version
copied the broken end, so the model learned to trail off. rich saw both in chat on 9 December.

`scripts/voice_punctuate.py` fixes both, after Step 5 and before export:

- Claude Haiku 5.5 adds full stops, commas, question marks, exclamation marks and capitals to
  each target, and names its last sentence if that sentence is unfinished.
- Code rebuilds the target from the transcript's own words and takes only Haiku's marks and
  capitals, so no word can change; where Haiku altered a word (its to it's) the transcript's
  word stays. More than three altered words fails the row. Any other mark (dashes, colons,
  quotation marks) is dropped unless the transcript already had it.
- An unfinished last sentence is cut off, back to the sentence end before it. Haiku is only
  believed when it left that sentence open: in the pilot, every "unfinished" sentence it had
  itself closed with a full stop or question mark was complete ("What do you want?"). A row with
  under 10 words left is dropped.
- A cut row's frontier version is written again from the shorter text, through the same batch,
  Jev check and word guards as Step 5 (`voice_bland_batch.py --set trim`).
- `text` is the punctuated target; `text_raw` keeps the transcript as it was. A row whose
  punctuation fails twice gives no example, so no target goes out unpunctuated.

Pilot (40 rows): every row passed after the rebuild, and 6 were cut, at least 5 of them
plainly broken off ("Is it", "That was a Scotch something on the inside to"). Asking Haiku to
leave unfinished sentences open made it cut complete ones too, so that wording was dropped.

## Step 6: Output rows

One JSON line per text, same schema for both sources. `\n` inside `prior` is a line break
between turns. Output goes to `data/processed/voice/`, which is gitignored.

```json
{"source":"bnc","speaker_id":"S0236","conversation_id":"SUVQ","turns":"7293-7339","wave":null,
 "register":"spoken",
 "context":"at home with friends or wider family; student night at a casino",
 "topic":"student night at a casino",
 "prior":"[...]\nS0235: quite a lot like on a Wednesday or Thursday\nS0235: because I only used to work on Friday\nS0198: oh\n...",
 "persona":{"age_band":"18-29","gender":"male","region":"South East",
   "education":"Degree or other higher education","work":"student",
   "ethnicity":null,"marital_status":null},
 "persona_source":{"age":28,"age_range":"19-29","nationality":"British","first_language":"English",
   "accent":"Kentish","lives_in":null,"occupation":"student","social_grade":null,"class":null,
   "class_original":null},
 "text":"when? oh yeah student night buy one get two free mm the worst place in there is the toilet on the second floor ... [laughs] ...",
 "bland":"...","split":"train"}
```

```json
{"source":"bes","speaker_id":"...","conversation_id":null,"turns":null,"wave":12,
 "register":"written",
 "context":"What is the single most important issue facing the country?","answer":null,"topic":null,
 "prior":"",
 "persona":{"age_band":"50-59","gender":"female","region":"Yorkshire and the Humber",
   "education":"GCSE or below","work":"retired","ethnicity":"White",
   "marital_status":"married or civil partnership"},
 "persona_source":{"age":58,"party":"Labour","eu_ref_vote":"leave",
   "income_band":"£20,000 to £24,999","class":"Routine occupations","class_original":"70"},
 "text":"Cost of living. Everything's gone up and wages haven't, can't make ends meet on what I get.",
 "bland":null,"question_source":"questionnaire",
 "split":"train"}
```

### Shape per source

| Field | BNC | BES |
|---|---|---|
| context | setting; topic | the question asked |
| answer | none | the closed answer, where the question has one (the party, for vote questions) |
| prior | up to 250 words of other speakers, most recent kept | empty |
| text | about 100–150 words of the speaker's own talk | the written answer as given |

## Step 7: Balance and splits

**Balance by words, not rows.** BNC rows run to about 100 words and BES answers to about 8, so
equal row counts would give roughly 5 million spoken words against 400,000 written ones. Short
rows also cost almost as much to train as long ones, since every row carries a full prompt.

| Source | Selection | Rows | Words |
|---|---|---|---|
| BNC | quotas raked to the census from a 40-row base; unfamiliar settings first; no speaker over 120 rows or 15% of their region's rows | 12,382 train | 1.32M |
| BES | 8+ word answers and single-use short ones, one copy of each wording, sampled by age and education towards the census | 103,415 train | 1.01M |

Built figures (3 Dec, after the second round of fixes). The BNC weighting gives some speakers
more than 40 rows; none gives more than 120 (rich, 3 Dec). BES is capped at 15 rows per
respondent, and a wording given word for word by several people appears once (rich, 3 Dec).

**Splits.** 5% of people in each source are held out for evaluation, by person, never by row. A
speaker is held out when a SHA-256 of `{source}:{speaker_id}` falls in the lowest 5%. All of a
held-out person's rows go to eval. The training set is shuffled.

## Step 8: Training examples

The exact prompt formats are in `docs/VOICE_FORMAT.md`, built by
`src/micromotives_datasets/voice_format.py` (tested in `tests/test_voice_format.py`). Both ship
with the dataset, and the same code builds prompts at run time, so training and run time cannot
drift apart.

- Each BNC row gives ONE example (rich, 2 December): **restyle** (`Task: restyle`) for 70% of
  rows that have a frontier version, **chat** (`Task: reply`) otherwise.
- Each BES row gives a **quote** example: `Task: explain` when the row has the person's closed
  answer, `Task: write` when it doesn't.
- The prompt is masked out of the loss; the target is always the person's own words.
- Corpus speaker codes are replaced by "Speaker 1", "Speaker 2"… so that at run time the user is
  simply "Speaker 1".
- Field dropout (Step 3) is applied when the examples are written.

At inference, stop on a token limit or end-of-sequence, never on `]`, so a marker mid-output
does not cut it short.

## Step 9: Checks and report

The build reports:
- rows in, rows dropped by each rule, rows out, per source;
- rows per speaker (min, median, max) after chunking;
- speaker word count per row; `prior` words before and after the cap; share of rows capped;
- text words as a share of all prompt words;
- `context` length in words;
- the count of each marker in `text` and `prior`;
- persona fields filled, and persona distributions against each source's full population and
  against the profiles;
- text length by source and, for BES, by wave and question;
- repeat rates for BES (exact and near-duplicate) before and after selection;
- 20 random rows per source with `context`, `prior`, `text` and `bland` together;
- 20 random training examples, 10 per task.

## Step 10: Evaluating the trained model

The risk to measure is **mode collapse**: the model falling back on the commonest, safest
wording and losing the tails, the unusual people and phrasings. Synthetic respondents are known
to keep the averages and lose the spread (Bisbee et al.).

- **Spread within a group.** On held-out speakers, compare how much the outputs vary for one
  persona group with how much real speakers in that group vary. Similar spread means the persona
  is navigating to a group. Much narrower spread means the model has collapsed to a stereotype.
- **Style embeddings, run locally.** Use authorship style embeddings (Wegmann et al. 2022), which
  are trained to recognise one author across topics and so measure style rather than meaning.
  They show whether output sounds like the right kind of speaker and whether quotes all sound
  alike. They run locally, so no text leaves the machine.
- **Marker rate.** Compare how often the model writes `[laughs]` and the other markers with the
  real rate. Generated text tends to overuse style markers (PersonaFactory).
- **Quotes against real reasons.** Compare run-time quotes with real BES reasons for spread and
  wording, and check that each quote fits its answer and invents nothing outside the condition.

## Decided on 2 December

- **BNC weighting: yes.** Under-represented groups (older, no degree, not working) contribute more
  rows per speaker and over-represented groups fewer, around the 40-row baseline. The resulting
  mix is shown to rich before the build.
- **Chat setting chosen at run time; less familiar settings weighted up.** Voice changes with who
  you are talking to, so the app picks the setting per conversation (default "talking with a
  stranger"). BNC is dominated by family talk (911 of 1,251 recordings) and has 8 with strangers,
  so the weighting also raises recordings with colleagues, acquaintances and strangers.
- **Permissions: yes.** Training on BES's open-ended text and sending BNC text to a model for
  blanding are both covered (rich). Sending BES open-ended answers, with the persona, to Haiku
  and Sonnet (Batch API) and to Jev for frontier versions is also covered (rich, 7 Dec 2026).
- **BNC: 40 rows per speaker as the baseline** for the weighted quotas; no speaker gives more
  than 120 (rich, 3 Dec).
- **Length guard: 50%**, checked against the full length-ratio statistics after the pass.

## Known gaps: not built, not decided, or not yet matched

Written on 2 December after rich found the first of these only by asking. Each one is a place
where the design as written does not yet hold end to end. Nothing here is solved by the dataset
build alone.

### At run time: what the voice model is given

1. **Drafted 2 Dec: `persona_from_profile` in `voice_format.py`.** Before that, nothing turned a profile into a persona line. The crosswalk rules exist
   (`data/catalog/voice_persona_crosswalk.json`), but no code applies them. It must be one shared
   function, used both by the export that builds the training examples and by whatever calls the
   voice model at run time. Two separate versions would drift apart silently, and the model would
   be given personas in a form it never learned. Where it lives (this repo or micromotives-service)
   is undecided.
2. **Drafted 2 Dec: BES rows now carry `answer`, and the quote prompt has the run-time shape (`docs/VOICE_FORMAT.md`); the long-condition test is still to do.** The run-time quote prompt had a shape the model never trained on. At run time a quote is
   asked for with persona, condition, outcome and the experiment model's answer. BES training rows
   have persona and question, plus the party for vote questions. No training row contains an
   experiment condition, and most contain no closed answer at all (most-important-issue has none).
   So the closest training shape is "question in, reason out", and the model would meet
   "condition plus outcome plus answer" for the first time in production. How to close this is
   undecided. Options include shaping BES rows to the run-time format (the question as the
   outcome, the closed answer where BES has one) and testing on held-out rows before relying on it.
3. **Drafted 2 Dec: speaker codes become "Speaker N" and the user is "Speaker 1"; the run-time context is a draft.** The chat prompt was not defined. BNC rows train with `prior` lines prefixed by corpus
   speaker codes (`S0235: …`) and a context of "setting; topic". In chat, the other speaker is the
   user. Nothing yet says how the user's messages are written into `prior`, what speaker code they
   get, or what goes in the context when there is no recording setting.
4. **Drafted 2 Dec: chat is spoken, quotes written.** Register at run time was not set. Chat should presumably be `spoken` and quotes `written`,
   but this is not written down or tested.
5. **Solved 2 Dec: chat at run time is restyle.** A content step that knows the profile's real
   record writes what the person would say in plain English; the voice model restyles it
   (`runtime_restyle_prompt`). Its frontier version must be written under the same instruction, by the
   same model, as the training frontier versions. Before this, restyle at run time had no source of
   plain content, and chat replies could not reflect the profile's real views.

### In the training examples

6. **Drafted 2 Dec in `voice_format.py`.** The persona-line template was not written. Step 8 says one fixed template; it does not
   exist yet.
7. **Field dropout: done (2 Dec), 30% for ethnicity and marital status on BES rows, 10% for other fields.**
8. **BNC weighting: option A chosen (rich, 2 Dec).** Per-speaker quotas raked towards Census 2021
   on age band and education (age bands split from the census's own bands, so approximate); every
   colleague, acquaintance and stranger row taken first. About 13.4k train rows, 1.43M words:
   18-29 39%→22%, degree 64%→48%, GCSE or below 11%→31% (census 48%; capped by BNC's 70 such
   speakers). If BNC (1.4M) and BES (1.8M) need evening up, take fewer BES short answers rather
   than adding BNC rows back. For more GCSE-or-below speech later, the Spoken BNC1994 is the
   candidate source (not to be touched now); the regions it would need to add *speakers* (not
   rows) for are East Midlands, North East, South East and Scotland (rich). No region weighting
   (rich). A cap holds every speaker to at most 15% of their region's rows, and Northern Ireland
   (one speaker) is dropped. Built by `scripts/select_voice_bnc.py`
   (`data/processed/voice/bnc_selected.jsonl`): 12,382 train rows, 1.32M words, 602 speakers, no
   speaker over 120 rows (rich, 3 Dec); the region cap trims speakers in Wales, the North East,
   the East Midlands, Yorkshire and the Humber, and the South West. Eval (5% of speakers by hash, 27 speakers): the headline eval
   is quota-matched the same way (642 rows, 4.9% of rows; no region cap, as most regions have
   one or two eval speakers); all 2,769 of their rows are kept as `eval_full`
   (`bnc_eval_full.jsonl`), used only for per-group reporting (rich). With 27 speakers the
   headline eval matches the training mix only roughly (one speaker aged 70+, four with GCSE or
   below). So the headline eval is for run-to-run comparison, not population fit; group-level
   fit comes from `eval_full` (rich). The headline eval has no stranger or colleague recordings
   (54% acquaintances), so the run-time default setting is untested there (accepted, 3 Dec).
9. **BNC is missing whole fields.** No BNC speaker has ethnicity or marital status, and 67 of 630
   have no region. Field dropout makes this tolerable; it does not fill the gap.

### In the build

10. **BES half built 2 Dec (`scripts/build_voice_bes.py`, questions in
    `data/catalog/bes_voice_questions.json`).** 129,057 rows, 1.50M words, 55,653 respondents
    (eval 6,772 rows from 2,771 respondents); 39,115 rows carry a closed answer. BNC (1.39M) and
    BES (1.50M) were close before weighting. **Weighted 2 Dec (rich):** BES is now
    sampled by age band and education towards Census 2021 at about 1.06M words, as BNC was:
    109,057 rows, 1.07M words, 51,359 respondents (eval 5,642 rows), after the fixes below;
    25,936 rows carry a closed answer. Aged 18-29 went from 9% to
    15% (census 19%; the young give few answers, so the census is reachable only at about
    0.8M words), 60+ from 47% to 34%, GCSE or below from 27% to 42%. Still open:
    - **Held back for want of a question (rich: no question, no row).** About 14,000 answers of
      8+ words: what changed your view in waves 18, 19, 28 and 29; the EU leavers/remainers
      things (W7); long-run issue (W25); global issues (W23); vaccine fears (W22). Their wording
      is in neither the codebook nor the waves 1-20 questionnaire. The per-wave questionnaires
      need a free BES login; if rich downloads them, these can be added. Checked 2 Dec: the
      wave downloads (.sav) carry only short labels, and BES's documentation PDFs are combined
      codebooks with the same gaps, so the published material is exhausted. Only an email to
      BES could recover these.
    - **Wave 18 vote reasons** (18,589 rows) use the variable label as the wording
      (`question_source: "label"`), to be confirmed from the same questionnaires.
    - `conwinreasonopen` was listed here as "why a party will win" by mistake: it is the
      "other, please specify" box for the information behind a constituency estimate, and is
      excluded.
    - A vote-reason row whose party is missing, "don't know" or a non-vote is dropped (241).
11. **The blanding pass: done 2 Dec** (`scripts/voice_bland_batch.py`). Haiku 5.5 through the
    Batch API on all 13,733 BNC rows ($1.77); Jev failed 789 (5.7%); Sonnet 5.5 redid them
    ($2.04) and rescued 407, of which the length guard then removed 11; 45 frontier versions in all
    were under half the original's words and were dropped. Result: 13,306 rows with a plain
    line (12,910 Haiku, 396 Sonnet), 427 without (chat only). Frontier versions are 86% of the
    original's words (median); interjections fell from 5.8 to 0.9 per 100 words. Whole pass
    with pilots and Jev: about $4.50. The written topic replaces the header topics in context.
    `eval_full` rows outside the headline eval have no frontier version and keep the header topics, so
    per-group reporting covers chat only and is not like-for-like with training (accepted,
    3 Dec; README says so).
    **Checker (2 Dec, separate agent on Sonnet) and fixes:** no leaks, prompt shapes, BES
    wording, dropout and balance all passed. Fixed: 152 frontier versions with a placeholder or marker
    the original lacks (`[detail]`, `[date]`, `[slur]`, `[Name]`) and 3 more than 15% longer than
    the original (one opened with an invented sentence) lose their frontier version; 2 multi-paragraph
    frontier versions folded onto one line; 34 BES answers with double-encoded characters ("Â£")
    repaired; dropout never blanks a whole persona; `ReasonForvoteOth` (5,059 rows, the "Other"
    write-in under a question about a card of reasons the model never sees) excluded (rich).
    Now 13,151 rows with a frontier version (12,758 Haiku, 393 Sonnet), 582 chat only.
    **Second round (3 Dec, rich):** speakers capped at 120 rows (one had 281); repeated BES
    wordings kept once; sound markers stripped from frontier versions (placeholders and invented
    tokens are not stripped, so invented ones are still rejected). Small meaning slips Jev
    passes (the checker found 4 in 14 random frontier versions) are accepted (rich). After: 13,024
    BNC rows, 12,510 with a frontier version, 514 chat only.
    **Third round (3 Dec, rich):** a free local word check added on every frontier version (rejects
    one with four or more words found nowhere in the speech or conversation, or missing over
    30% of the speaker's words; catches about 90% of a planted added sentence, rejects about 5%
    of good texts). A mix of writers (Gemini, Sonnet, Opus) was tried for variety and dropped
    after side-by-side reads: Gemini slipped in 7 of 20, Sonnet 4-6, Haiku 1-2. Haiku only.
    After: 13,024 BNC rows, 11,879 with a frontier version (11,577 Haiku, 302 Sonnet redo), 1,145
    chat only; train has 7,875 restyle and 4,507 chat examples. Spent on the tries: Gemini
    $3.79, Sonnet mix $3.34; the Opus and Sonnet batches were cancelled unprocessed.
    **Independent review (3 Dec, fresh agent on Sonnet) and fixes:** personas, closed answers and
    BES wording recomputed from the raw files with 0 mismatches; no leaks. Fixed: the manifest is
    now written by the export; 2,876 BES answers with Windows-1252 bytes or UTF-8 mojibake
    repaired (7 that could not be rescued, Cyrillic decoded as Latin-1 or a half-decoded
    apostrophe, dropped) and curly quotes straightened (typography only); the written topic kept on
    chat-only rows (20 rows now lack one, against 533); chat prompts at run time leave out
    ethnicity and marital status (`docs/VOICE_FORMAT.md`). Accepted (rich): frontier versions with
    small meaning slips (the review read 36: about 28% with a slip, 14% changing content, one
    reversing it), to be measured after training; minor plain-line artefacts ("..." for
    trailing speech, 55 with "er", 22 with a swear word); topics over six words (1,219); BES
    non-answers and all-caps answers (about 1%); a few mislabelled BNC settings; eval speakers'
    words appearing as other-speaker context in train prompts (masked from the loss).
    **v3: the bland writer sees the persona (4 Dec, rich).** The run-time content step knows
    the profile, so the frontier version was rewritten with the speaker's full persona in the message
    and a rule to use it for meaning only (`docs/VOICE_FORMAT.md`). Same rows, checks and
    models: Haiku $1.72, Sonnet redo $1.94. After: 13,024 BNC rows, 11,746 with a frontier version
    (11,429 Haiku, 317 Sonnet redo), 1,278 chat only. Hand read of 20: 3 slips, as in v2, one
    of them a gap filled from the persona ("for my mm" became "for my degree"). BES unchanged.

### In the app, after training (rich, 3 Dec)

- **Markers to emoji.** Sound markers have one fixed spelling, so the app maps them after the
  model writes (for example [laughs] to a laughing face) and stores the raw text.
- **Placeholders in output.** The model learned from text with `[name]`, `[place]` and the like.
  Restyle copies real names from the frontier version, but plain chat may write "[name]". The app
  needs a rule: a vague word in its place, or regenerate.

### After training

12. **The voice model's base model and training run are not chosen or costed.**
13. **No evaluation tooling exists.** The style-embedding model has not been tried on this data,
    and the spread-within-group test is described but not built.

## Still open

1. **The blanding cost** is agreed in principle (Haiku, about $3; Sonnet for failures, about $3). Jev for the meaning check costs about $0.35 (about 400 input tokens a pair at $0.042 per million input tokens, output free; docs.typesafe.ai/pricing, 2 Dec 2026).

## Out of scope

- The BES issue categories; the model learns from the words.
- Any correction or cleaning of the original text beyond the markup table above.
