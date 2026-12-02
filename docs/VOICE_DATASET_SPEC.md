# Voice dataset: spec

Written by rich, 2 December 2026.

## Purpose

Build one master persona → text dataset from two sources, to train a single voice model on how UK people talk and explain their views in their own words:

- **Spoken BNC2014**: everyday conversation, for how people sound.
- **British Election Study Internet Panel**: written answers to opinion questions, for how people explain a view.

One file, one schema, one training run.

## Inputs

**BNC2014**
- Spoken BNC2014 XML download, from corpora.lancs.ac.uk/bnc2014/signup.php. Each file is one conversation, with speaker IDs on every turn and a speaker metadata table (age, gender, region, social class, dialect).

**BES**
- `BES Combined Wave 1-25 open ended response data` (the "Strings" file): respondent id, wave, question id, verbatim text.
- `BES 2014-2023 Combined Internet Panel, waves 1-25` (the main file): respondent id, wave, demographics and attitudes.
- Both from britishelectionstudy.com after free registration, or UK Data Service study 8202.

## Step 1: Select text

**BNC2014**
- One row per speaker turn, or per run of consecutive turns by the same speaker.
- Drop turns under 8 words, and turns that are only backchannel ("yeah", "mm", "okay").
- Record the conversation's topic tag from the recording metadata where present.
- Keep the transcript as is, including fillers, false starts and dialect spellings. Strip the XML markup only.

**BES**
- Keep every open-ended question that asks for an opinion or reason. Start with "most important issue facing the country" (every wave) and the EU referendum "what matters most" question (wave 7). Log every other open-ended question found and flag it for review.
- Drop rows where the text is empty, under three words, "don't know", "none", or a single category word with no reasoning ("immigration", "the NHS"). Keep anything with a clause of reasoning.
- Keep the raw text. Do not correct spelling, grammar or punctuation.

## Step 2: Build the persona

One persona schema for both sources. Fields a source lacks stay blank. Never fill a blank in.

| Field | BNC2014 source | BES source (check codebook) | Notes |
|---|---|---|---|
| age | speaker age | age | Exact age where given; always add a 10-year band |
| age_band | derived | derived | 18-24, 25-34, … 65+ |
| gender | speaker gender | gender | |
| region | speaker region / dialect area | gor | Map both to one list of UK regions |
| class | speaker social class | ns_sec | Map both to one class scheme; record the original value too |
| education | blank | education / p_education | Highest qualification |
| income_band | blank | p_gross_household | Band, not amount |
| party | blank | partyId | At that wave |
| eu_ref_vote | blank | euRefVote | Where asked |
| work | blank | p_work_stat | |

For BES, join on respondent id and wave, so the persona is as the person was when they wrote.

## Step 3: Make the bland text

For every row, generate a plain version of the text with a model: same meaning, neutral standard English, no dialect, slang, filler or false starts. Store it in the row.

Example:
- text: "Cost of living. Everything's gone up and wages haven't, can't make ends meet on what I get."
- bland: "The cost of living. Prices have risen but wages have not, and I cannot cover my expenses on my income."

Rule for the blanding model: change the voice, keep every point. Add nothing, drop nothing.

## Step 4: Output rows

One JSON line per text, same schema for both sources:

```json
{"source":"bes","speaker_id":"...","wave":12,"register":"written",
 "context":"What is the single most important issue facing the country?",
 "persona":{"age":58,"age_band":"55-64","gender":"female","region":"Yorkshire and the Humber",
            "class":"routine","education":"GCSE or equivalent","income_band":"£20,000 to £24,999",
            "party":"Labour","eu_ref_vote":"leave","work":"retired"},
 "text":"Cost of living. Everything's gone up and wages haven't, can't make ends meet on what I get.",
 "bland":"The cost of living. Prices have risen but wages have not, and I cannot cover my expenses on my income."}
```

```json
{"source":"bnc","speaker_id":"S0192","wave":null,"register":"spoken",
 "context":"conversation about work",
 "persona":{"age":34,"age_band":"25-34","gender":"male","region":"North East","class":"intermediate",
            "education":null,"income_band":null,"party":null,"eu_ref_vote":null,"work":null},
 "text":"...","bland":"..."}
```

- `register` is `spoken` for BNC, `written` for BES.
- `context` is the question for BES and the topic tag for BNC (or `conversation` if none).

## Step 5: Balance and splits

- Cap each BNC speaker at 200 rows and each BES respondent at 15 rows, sampled at random, so no individual dominates.
- Sample so the two sources end up roughly equal by row count.
- Hold out 5% of speakers from each source, by person not by row, as the evaluation set. All of a held-out person's rows go to eval.
- Shuffle the training set.

## Step 6: Training examples

Each row produces two training examples. The prompt is masked out of the loss; the model is trained only on the target.

**Generate**
```
Prompt:  [persona line] / [register], [context] / Task: write
Target:  text
```

**Restyle**
```
Prompt:  [persona line] / [register], [context] / Task: restyle / Plain: [bland]
Target:  text
```

The persona line is built from the persona fields in a fixed order, skipping blanks, with one template used for every row and at inference.

## Step 7: Checks and report

- Rows in, rows dropped by each rule, rows out, per source.
- Persona distributions in the output against each source's full population.
- Text length (words) by source and, for BES, by wave.
- A sample of 20 text/bland pairs per source, for review of whether the bland version kept the meaning.
- 20 random training examples printed, 10 per task.

## Out of scope

- The BES issue categories; the model learns from the words.
- Any correction or cleaning of the original text beyond stripping markup.

## Change, 2 December 2026: chunk BNC rows by speaker stretch, not by turn

Rich's feature request, replacing "one row per speaker turn" in Step 1.

**Problem.** One-turn rows are too short for a persona to show in the text (four of five
samples were under 15 words). The voice model needs a real sample of one person's speech per row.

**Chunking rule.** For each conversation, for each speaker:
- Walk the speaker's turns in order.
- Gather turns into one row until the speaker's own word count reaches 100 to 150 words.
- Close the row early and start a new one at a long pause (`<pause dur="long"/>`) or an
  `<event/>` that interrupts the recording.
- Collect every other speaker's turns that fall inside the stretch into `prior`, in order,
  prefixed with their speaker ID.
- Drop a row where the speaker has under 30 words.
- Drop a row where fewer than three of the speaker's words are content words (anything beyond
  fillers and backchannel such as yeah, mm, okay, I know, right).

**New field.** `prior`: the other speakers' turns inside the stretch, as a single string, one
turn per line, each prefixed with the speaker ID. Empty for BES rows.

**Text cleaning.**
- `<anon type="name"/>` → [name]; other anon types → [place], [number], etc.
- `<vocal desc="laugh"/>` → [laughs]; other vocals → [cough], [sigh], etc.
- `<unclear>word</unclear>` → the word; `<unclear/>` → drop.
- `<trunc>` → keep the fragment.
- `<pause/>` → drop within a row (long pauses already split rows).
- `<event/>` → drop.

**Persona fix.** For speakers whose occupation is student, set occupation to "student" and
leave class, class_original and social_grade blank. The BNC assigns grade E to students, which
should not be learned as a voice signal.

**Bland text.** Generate bland for the whole row text as now. The length guard applies to the
full stretch.

**Report.** Rows per speaker (min, median, max) after chunking; speaker word count per row;
rows dropped by the 30-word rule and by the backchannel rule; twenty random rows with prior
and text shown together.

**How the build reads the gaps** (`scripts/build_voice_bnc.py`):
- Interrupting events are "abrupt end" and "recording skips"; the 500-odd other event
  descriptions (sounds, overlap markers) are dropped without splitting.
- Vocals "misc" and "nonsense" name no sound and are dropped.
- Student: occupation "student", "PhD student", "Uni Student", "Student at university",
  "student, full time". Not "Student Nurse", "Student advisor" or "student (just graduated)".
- A row closes once the speaker reaches 100 words; one long turn can take it past 150.
- `prior` holds only others' turns between the speaker's first and last turn in the row.
- Speakers outside the metadata table (UNKFEMALE etc.) appear in `prior` only.
- Region is blank until towns are mapped to regions.

## Change, 2 December 2026: context describes the row, not the recording

Rich's bug report. `context` was the header's whole topic list (over 1,000 characters on
SUVQ). It is now "{setting}; {topic}", at most about 15 words:
- **Setting**, from the header's `rec_loc` and `relationships`, as a short phrase ("at home
  with close family or friends").
- **Topic of the stretch**: preferred, a topic of at most six words that the blanding model
  writes from `prior` and `text`, stored as `topic`. Fallback until then: the first three
  items of the header topics list.
- The full header topic list stays out of the row; look it up by `conversation_id`.
- Report: context length in words, and twenty rows showing context, prior and text.

**How the build reads it** (`scripts/build_voice_bnc.py`):
- `rec_loc` has 445 free-text values. An ordered list of patterns maps them to one of: at
  home, at work, in a cafe, pub or restaurant, at a school or university, on a journey, on
  holiday, out and about. A location naming only a town (19 values) gives no place.
- `relationships` uses the BNC's own categories as recorded, so "Close family, partners, very
  close friends" reads "with close family or friends", never "with family".
- The fallback topic also splits on full stops (some headers are sentences) and keeps at most
  10 words. Until `topic` is filled, context runs to 21 words at most (median 11).

## Change, 2 December 2026: cap prior at 250 words, most recent kept

Rich's feature request. The target stretch stays at 100 to 150 of the speaker's words.
`prior` is counted from the end backwards, keeping whole turns until the next would take it
past 250 words; kept turns are stored in order, one per line, speaker ID prefixed. If any turn
was cut, `prior` starts with a single line `[...]`.

| Field | BNC | BES |
|---|---|---|
| context | setting; topic | the question asked |
| prior | up to 250 words of other speakers, most recent kept | empty |
| text | 100 to 150 words of the target's speech | the written answer as given |

Report: prior words before and after the cap, share of rows capped, and text words as a share
of context + prior + text. When the last turn alone passes 250 words, nothing is kept and
`prior` is just `[...]` (10 rows).

## Change, 2 December 2026: one fixed spelling for every bracketed marker

Rich's feature request. Markers are ordinary text to the tokenizer, so each has exactly one
spelling: lowercase, square brackets, third-person present, a word of its own, never attached
to a word. No marker is invented for anything not in the source markup.

| Source markup | Output |
|---|---|
| `<vocal desc="laugh"/>` | [laughs] |
| `<vocal desc="cough"/>` | [coughs] |
| `<vocal desc="sigh"/>` | [sighs] |
| `<vocal desc="yawn"/>` | [yawns] |
| `<vocal desc="gasp"/>` | [gasps] |
| `<vocal desc="sneeze"/>` | [sneezes] |
| `<vocal desc="whistle"/>` | [whistles] |
| `<vocal desc="misc"/>` | drop |
| `<anon type="name"/>` | [name] (all nameType values) |
| `<anon type="place"/>` | [place] |
| `<anon type="telephoneNumber"/>` | [number] |
| `<anon type="address"/>` | [address] |
| `<anon type="email"/>` | [email] |
| `<anon type="dateOfBirth"/>` | [date] |
| all other `<anon>` types | [detail] |
| `<unclear>word</unclear>` | the word |
| `<unclear/>` | drop |
| `<trunc>` | keep the fragment, no marker |
| `<pause dur="long"/>` | row boundary, no marker |
| `<pause dur="short"/>` | drop |
| `<event/>` | drop |
| `<shift new="singing"/>` … `<shift new="normal"/>` | keep the words, no marker |
| `<foreign lang="...">` | keep the words, no marker |

**Generation note.** At inference, stop on a token limit or end-of-sequence, never on `]`, so a
marker mid-quote does not cut the output short.

**Check.** The build fails on any bracketed token in `text` or `prior` outside the Output
column (plus `[...]`, the first line of a capped prior). Mutation-tested: emitting `[laugh]`
fails the build. The report counts each marker in text and prior. `<vocal desc="nonsense"/>`,
which the table does not list, is dropped like misc.
