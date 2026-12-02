# Voice dataset: spec

Rich's design, current as of 2 December 2026. It replaces the first draft and the four change
requests of the same day (chunking, context, prior cap, markers), which it folds in; those
are in git history. "Build notes" at the end records how `scripts/build_voice_bnc.py` reads
the points the design leaves open.

## Purpose

Build one master persona → text dataset from two sources, to train a single voice model on how UK people talk and explain their views in their own words:

- **Spoken BNC2014**: everyday conversation, for how people sound.
- **British Election Study Internet Panel**: written answers to opinion questions, for how people explain a view.

One file, one schema, one training run.

### What the voice model is for (rich, 2 December 2026)

1. **Chat with profiles.** It speaks as a profile (for example one of the 1,062 Innovation Panel
   profiles). BNC teaches how people sound in conversation.
2. **Quotes for experiment answers, at run time.** The experiment model answers the outcome.
   Then the voice model, given persona, condition, outcome and that answer, writes the person's
   reason in their own words, only for the respondents someone is looking at. BES teaches this:
   its open-ended answers are real people's reasons in their own words.

Decided 2 December 2026 (rich): quotes are generated at run time by the voice model. They are
**not** added to the experiment dataset and there is **no on-policy distillation**, so the
experiment model trains only on real answers and never on synthetic text (no model collapse, no
inherited tells). Serving two models is accepted. The November runtime notes still apply: a
sample of quotes per segment, more on demand, checks on every quote, each respondent's quote
cached so it never changes, always labelled simulated.

## Inputs

**BNC2014**
- Spoken BNC2014 XML download, from corpora.lancs.ac.uk/bnc2014/signup.php. One file per recording, with a header (recording metadata and a `<speakerInfo>` block), then turns as `<u n="..." who="S0123">` elements.

**BES**
- `BES Combined Wave 1-25 open ended response data` (the "Strings" file): respondent id, wave, question id, verbatim text.
- `BES 2014-2023 Combined Internet Panel, waves 1-25` (the main file): respondent id, wave, demographics and attitudes.
- Both from britishelectionstudy.com after free registration, or UK Data Service study 8202.

## Step 1: Select and chunk text

### BNC2014: one row per speaker stretch

For each conversation, for each speaker:

1. Walk the speaker's turns in order.
2. Gather turns into one row until the speaker's own word count reaches 100 to 150 words.
3. Close the row early and start a new one at `<pause dur="long"/>` or an `<event/>` that interrupts the recording.
4. Collect every other speaker's turns inside the stretch into `prior`, in order, one per line, prefixed with the speaker ID (`S0235: ...`). Unknown speakers keep the corpus codes (`UNKMALE`, `UNKFEMALE`, `UNKMULTI`).
5. Cap `prior` at 250 words, keeping whole turns from the end backwards. If turns were dropped, put `[...]` as the first line.
6. Drop a row where the speaker has under 30 words.
7. Drop a row where fewer than three of the speaker's words are content words (anything beyond fillers and backchannel: yeah, mm, okay, I know, right).

### BES: one row per answer

- Keep every open-ended question that asks for an opinion or reason. Start with "most important issue facing the country" (every wave) and the EU referendum "what matters most" question (wave 7). Log every other open-ended question found and flag it for review.
- Drop rows where the text is empty, under three words, "don't know", "none", or a single category word with no reasoning ("immigration", "the NHS"). Keep anything with a clause of reasoning.
- Keep the raw text. Do not correct spelling, grammar or punctuation.
- `prior` is empty.

## Step 2: Markup to text (BNC)

One fixed spelling per marker. Lowercase, square brackets, third-person present, one space either side. Never attached to a word. No marker is invented for anything not in the source markup.

| Source markup | Output |
|---|---|
| `<vocal desc="laugh"/>` | `[laughs]` |
| `<vocal desc="cough"/>` | `[coughs]` |
| `<vocal desc="sigh"/>` | `[sighs]` |
| `<vocal desc="yawn"/>` | `[yawns]` |
| `<vocal desc="gasp"/>` | `[gasps]` |
| `<vocal desc="sneeze"/>` | `[sneezes]` |
| `<vocal desc="whistle"/>` | `[whistles]` |
| `<vocal desc="misc"/>` | drop |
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
| `<event/>` | drop |
| `<shift new="singing"/>` ... `<shift new="normal"/>` | keep the words, no marker |
| `<foreign lang="...">` | keep the words, no marker |

A validation pass fails the build on any bracketed token not in the Output column.

## Step 3: Persona

One schema for both sources. Fields a source lacks stay blank. Never fill a blank in.

| Field | BNC2014 source | BES source (check codebook) | Notes |
|---|---|---|---|
| age | `exactage` | age | Exact where given |
| age_range | `agerange`, or derived | derived | |
| gender | `gender` | gender | |
| nationality | `nat` | blank | |
| first_language | `l1` | blank | |
| accent | `dialect_rep` | blank | Self-reported, as given |
| lives_in | `hab_city` | blank | |
| region | `dialect_l4` or mapped from `lives_in` when empty | gor | One list of UK regions for both |
| education | `edqual` | education / p_education | |
| occupation | `occupation` | blank | |
| social_grade | `socgrade` | blank | NRS grade |
| class | mapped from `nssec` | mapped from ns_sec | One class scheme for both |
| class_original | `nssec` as given | ns_sec as given | |
| income_band | blank | p_gross_household | Band, not amount |
| party | blank | partyId | At that wave |
| eu_ref_vote | blank | euRefVote | Where asked |
| work | blank | p_work_stat | |

**Students:** where occupation is student, set `occupation` to "student" and leave `social_grade`, `class` and `class_original` blank. The BNC assigns grade E to students; it must not be learned as a voice signal.

For BES, join on respondent id and wave, so the persona is as the person was when they wrote.

### Unified persona (agreed with rich, 2 December 2026)

Supersedes the table above for what goes in the prompt. The voice model speaks as a profile,
so `persona` holds only fields the profiles carry at chat time, in one scheme shared by BNC, BES
and the Innovation Panel profiles. Everything else a source records (accent, town, occupation,
social grade, class, party, EU vote, income) moves to `persona_source`, kept for analysis and
never put in the prompt. Merge-only: a category exists only where every source can supply it.
The mapping is `data/catalog/voice_persona_crosswalk.json`.

| Field | Categories |
|---|---|
| age_band | 18-29, 30-39, 40-49, 50-59, 60-69, 70+ |
| gender | female, male |
| region | the 12 ONS regions (BES "East" = East of England) |
| education | Degree or other higher education; A level or equivalent; GCSE or below |
| work | working; student; retired; not working |
| ethnicity | White, Mixed, Asian, Black, Other (census groups) |
| marital_status | married or civil partnership; living with partner; single; separated; divorced; widowed |

Rich's rulings: HND-type qualifications ("Other higher degree") count as degree level, as BES's
own education level already does; postgraduate merges into degree; unemployed merges into not
working; BES "in a relationship, not living together" counts as single. Under-18s are dropped
(no profile is a minor). BNC has no ethnicity or marital status, and its work status is read from
free-text occupation by rule, with listed exceptions.

**Field dropout at training time.** Ethnicity and marital status exist for BES and the profiles
but never for BNC, so their presence would signal "written BES answer". The export blanks
persona fields at random so that a field being present carries no information about the source.

## Step 4: Context

Short, at most about 15 words.

**BNC:** `"{setting}; {topic}"`.
- Setting from the header's `rec_loc` and `relationships`, as a short phrase: "at home with friends", "in a car with family".
- Topic: written by the blanding model from `prior` and `text`, at most six words, stored in `topic`. Until that pass runs, use the first three items of the header `topics` list; if the header topics are prose rather than a list, use the setting alone.
- The full header `topics` list is not stored on the row.

**BES:** the question asked, as a short phrase.

## Step 5: Bland text

For every row, generate a plain version of `text` with a model: same meaning, neutral standard English, no dialect, slang, fillers, false starts or markers. Store it in `bland`. For BNC rows, the same pass writes `topic`.

Rule for the blanding model: change the voice, keep every point. Add nothing, drop nothing. The length guard applies to the full stretch.

## Step 6: Output rows

One JSON line per text, same schema for both sources. `\n` inside `prior` is a line break between turns.

```json
{"source":"bnc","speaker_id":"S0236","conversation_id":"SUVQ","turns":"7293-7339","wave":null,
 "register":"spoken",
 "context":"at home with friends; student night at a casino","topic":"student night at a casino",
 "prior":"[...]\nS0235: quite a lot like on a Wednesday or Thursday\nS0235: because I only used to work on Friday\nS0198: oh\n...",
 "persona":{"age":28,"age_range":"19-29","gender":"male","nationality":"British","first_language":"English",
   "accent":"Kentish","lives_in":null,"region":null,"education":"Postgrad","occupation":"student",
   "social_grade":null,"class":null,"class_original":null,"income_band":null,"party":null,
   "eu_ref_vote":null,"work":null},
 "text":"when? oh yeah student night buy one get two free mm the worst place in there is the toilet on the second floor ... [laughs] ...",
 "bland":"...","split":"train"}
```

```json
{"source":"bes","speaker_id":"...","conversation_id":null,"turns":null,"wave":12,
 "register":"written",
 "context":"What is the single most important issue facing the country?","topic":null,
 "prior":"",
 "persona":{"age":58,"age_range":"50-59","gender":"female","nationality":null,"first_language":null,
   "accent":null,"lives_in":null,"region":"Yorkshire and the Humber","education":"GCSE or equivalent",
   "occupation":null,"social_grade":null,"class":"routine","class_original":"7","income_band":"£20,000 to £24,999",
   "party":"Labour","eu_ref_vote":"leave","work":"retired"},
 "text":"Cost of living. Everything's gone up and wages haven't, can't make ends meet on what I get.",
 "bland":"The cost of living. Prices have risen but wages have not, and I cannot cover my expenses on my income.",
 "split":"train"}
```

### Shape per source

| Field | BNC | BES |
|---|---|---|
| context | setting; topic | the question asked |
| prior | up to 250 words of other speakers, most recent kept | empty |
| text | 100 to 150 words of the target's speech | the written answer as given |

## Step 7: Balance and splits

- Cap each BNC speaker at 200 rows and each BES respondent at 15 rows, sampled at random, so no individual dominates.
- Sample so the two sources end up roughly equal by row count. Raise the BNC share if the spoken voice needs more weight for chats.
- Hold out 5% of speakers from each source, by person not by row, as the evaluation set. All of a held-out person's rows go to eval.
- Shuffle the training set.

## Step 8: Training examples

Each row produces two training examples. The prompt is masked out of the loss; the model is trained only on the target.

**Generate**
```
Prompt:  [persona line] / [register], [context] / [prior, if any] / Task: write
Target:  text
```

**Restyle**
```
Prompt:  [persona line] / [register], [context] / [prior, if any] / Task: restyle / Plain: [bland]
Target:  text
```

The persona line is built from the persona fields in a fixed order, skipping blanks, with one template used for every row and at inference.

At inference, stop on a token limit or end-of-sequence, never on `]`, so a marker mid-output does not cut it short.

## Step 9: Checks and report

- Rows in, rows dropped by each rule, rows out, per source.
- Rows per speaker (min, median, max) after chunking.
- Speaker word count per row; `prior` word count before and after the cap; share of rows capped.
- Ratio of `text` words to total prompt words, as a distribution.
- `context` length in words.
- Count of each marker in `text` and `prior`.
- Persona distributions in the output against each source's full population.
- Text length (words) by source and, for BES, by wave.
- 20 random rows per source showing `context`, `prior`, `text` and `bland` together.
- 20 random training examples printed, 10 per task.

## Out of scope

- The BES issue categories; the model learns from the words.
- Any correction or cleaning of the original text beyond the markup table above.

---

## Build notes (BNC, `scripts/build_voice_bnc.py`)

How the build reads what the design leaves open. Each is a decision rich can revisit.

- **Interrupting events** are "abrupt end" (340) and "recording skips" (186). The 500-odd other
  event descriptions (sounds, overlap markers) are dropped without splitting the row.
- **Vocals not in the table**: "nonsense" (183) is dropped like "misc".
- **`[...]`** is the one bracketed token allowed outside the marker table, as the first line of a
  capped `prior`. The validation pass was mutation-tested: emitting `[laugh]` fails the build.
- **Row close**: at 100 of the speaker's words; one long turn can carry a row past 150 (3.2% of rows).
- **`prior`** holds only others' turns between the speaker's first and last turn in the row. When
  the last turn alone passes 250 words, nothing is kept and `prior` is just `[...]` (10 rows).
- **Speakers outside the metadata table** (UNK codes) appear in `prior` only, never as a row's speaker.
- **Students**: occupation "student", "PhD student", "Uni Student", "Student at university",
  "student, full time". Not "Student Nurse", "Student advisor" or "student (just graduated)".
- **Setting**: `rec_loc` has 445 free-text values; an ordered list of patterns maps them to at
  home, at work, in a cafe, pub or restaurant, at a school or university, on a journey, on
  holiday, or out and about. A location naming only a town (19 values) gives no place.
- **Relationships** use the BNC's categories as recorded, so "Close family, partners, very close
  friends" reads "with close family or friends", never "with family" or "with friends" alone.
- **Prose topics**: a header counts as prose when one of its first three comma- or
  semicolon-separated items runs past five words; context is then the setting alone.
- **Region**: `data/catalog/bnc2014_regions.json`. `dialect_l4` areas map to ONS regions
  (liverpool → North West; r_ireland and non_uk give none). When `dialect_l4` is unspecified
  (354 speakers), `hab_city` maps by a town table written by hand on 2 Dec 2026 for rich to
  check; 14 town values stay blank (outside the UK, ambiguous, or unidentifiable), listed in the
  file. `dialect_l4` is the speaker's dialect area, which may differ from where they live.
- **Splits**: a speaker is in eval when a SHA-256 of `bnc:{speaker_id}` falls in the lowest 5%.
