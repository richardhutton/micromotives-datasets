# Voice model: prompt formats

Draft for rich's review, 2 December 2026. This file and
`src/micromotives_datasets/voice_format.py` ship with the voice dataset, so the training agent
sees exactly how every example was built. The same code builds the prompt at run time in
micromotives-service. There is one definition only: a second copy would drift, and the model
would be given prompts in a form it never learned.

Design: `docs/VOICE_DATASET_SPEC.md`. Tests: `tests/test_voice_format.py`.

## The parts every prompt shares

```
Persona:
Age: 40-49
Sex: Female
Ethnicity: White
Region: East Midlands
Education: Degree or other higher education
Employment: Working
Marital status: Divorced
Register: spoken
```

- **Persona** is laid out like the experiment persona (`persona/render.py`): a `Persona:` line,
  then one `Label: value` line per field, with render.py's labels and order: Age (the band),
  Sex, Ethnicity, Region, Education, Employment, Marital status. The labels are the ones the
  Innovation Panel experiment rows use, so one profile reads the same way to both models apart
  from the age band. Values are the crosswalk's, first letter capitalised as the panel's own
  labels are. Blank fields are left out, never written as "null" (voice-v4, 7 December 2026;
  up to v3 the persona was one unlabelled line).
- **Register** is `spoken` (BNC, and chat at run time) or `written` (BES, and quotes at run time).
- Lines are separated by a single line break. The target is always the person's own words, and
  the prompt is masked out of the loss.

## Chat: BNC rows, and chat at run time

```
Persona:
Age: 18-29
Sex: Male
Region: South East
Education: Degree or other higher education
Employment: Student
Register: spoken
Context: at home with friends or wider family; student night at a casino
Conversation:
[...]
Speaker 1: quite a lot like on a Wednesday or Thursday
Speaker 2: oh
Speaker 3: oh [laughs]
...
Task: reply
```
Target: the speaker's own stretch (`text`).

- Corpus speaker codes (`S0235`, `UNKMULTI`) never reach a prompt. Other speakers are renamed
  "Speaker 1", "Speaker 2"… in order of first appearance. At run time the user is "Speaker 1".
- `[...]` as the first conversation line means earlier turns were cut (the 250-word cap).
- With no other speakers in the stretch, the `Conversation:` block is left out.
- At run time the app chooses the setting for each conversation, because people talk differently
  to family than to a stranger (rich, 2 December). The default for a user chatting with a profile
  is "talking with a stranger", plus a topic if one is known: `runtime_chat_prompt`.

## Restyle: BNC rows only

The chat prompt with one more line before the task:
```
...
Frontier version: No, it was very cold.
Task: restyle
```
Target: the same `text`. Built only when the row has a frontier version, so never for BES. The line was called `Plain:` up to voice-v4 and the column `bland_model`; rich renamed them on 7 December as confusing (voice-v5).

**One example per BNC row** (rich, 2 December): restyle for 70% of rows (when the row has a
frontier version), chat for the rest, drawn per row from a fixed seed. Giving both would train on
every stretch twice and tip the word balance to about 73% speech.

### Chat at run time is restyle (rich, 2 December)

The voice model doesn't know a profile's real views: its prompt carries only the persona and the
conversation. So chat runs in two steps, and the second is this restyle prompt:

1. **Content.** A model that knows the profile's real record (its survey answers and the
   experiments the topic matching pulls in) decides *what* this person would say, in plain
   English.
2. **Voice.** `runtime_restyle_prompt(persona, conversation, plain, setting, topic)` asks the voice
   model to say it the way this person would. It has exactly the shape of the BNC restyle
   examples, so the facts come from the person's record and the voice from real speech. This is
   what the dataset was for from the start: translating standard English into English voice.

**The frontier version at run time must look like the frontier versions in training.** The frontier versions are
written by the blanding model under one instruction (neutral standard English, no fillers, every
point kept, nothing added). If the content step writes plain text in a different style (longer,
more formal, in lists), the voice model gets input unlike what it learned from. So the content
step's final "say it plainly" instruction is the blanding instruction itself, run by the same
model. Both live in one place when the blanding pass is built.

`runtime_chat_prompt` (chat without a frontier version) stays for turns that need no facts from the
record, such as small talk, but restyle is the main chat path.

## Quote: BES rows, and quotes at run time

With the person's closed answer:
```
Persona:
Age: 50-59
Sex: Male
Ethnicity: White
Region: East of England
Education: GCSE or below
Employment: Retired
Marital status: Married or civil partnership
Register: written
Question: What is the main reason you plan to vote for this party?
Answer: Conservative
Task: explain
```
Without one (most important issue, for example):
```
Persona:
…
Register: written
Question: As far as you’re concerned, what is the SINGLE MOST important issue facing the country at the present time?
Task: write
```
Target: their written answer (`text`).

**At run time**, the experiment's condition and outcome stand where BES has its question, and
the experiment model's answer stands where BES has the person's closed answer:
```
Persona:
…
Register: written
Question: <condition>
<outcome>
Answer: <the experiment model's answer>
Task: explain
```

This changes the dataset row for BES: the closed answer is its own field, `answer`, not text
added to `context`. About 26,000 BES rows have one (the vote-reason questions; non-vote reasons have none).

## From a profile to a persona

`persona_from_profile(facts)` turns an Innovation Panel profile's facts into the seven fields,
through the crosswalk's Innovation Panel mappings (`data/catalog/voice_persona_crosswalk.json`).
The exact age becomes its band (47 → 40-49); "Paid employment(ft/pt)" becomes working; "Other
higher degree" becomes Degree or other higher education. A label the crosswalk doesn't know
becomes a blank, never a guess. All 1,062 built profiles map every field (tested).

The experiment model is unaffected: it keeps the exact age and the profile's own persona block.

## Field dropout

Applied when the training examples are written (`dropout_rates`, `drop_fields`; rich, 2
December):
- **30%** for ethnicity and marital status on BES rows. BNC never records them and BES always
  does. Dropout alone does not hide that: 88% of BES prompts still carry at least one of them
  and no BNC prompt does (independent review, 3 December).
- **10%** for every other field, on every row: light practice for real personas with a gap,
  kept low because each dropped field is information lost.

**So chat at run time leaves those two fields out** (rich, 3 December): `runtime_chat_prompt`
and `runtime_restyle_prompt` drop ethnicity and marital status (`CHAT_OMITS`), exactly as in
every BNC training prompt. Quotes keep them, because the BES rows that train quotes have them.
The dataset is unchanged by this rule.

## Settings the model has seen little of

BNC recordings by relationship: close family, partners and very close friends 911; friends and
wider family 263; colleagues 35; acquaintances 29; strangers 8. The default run-time setting is
the one the model has heard least, so the export weights up the colleague, acquaintance and
stranger recordings (rich, 2 December). The relationship labels stay as the BNC recorded them.

## The plain-English instruction

`FRONTIER_SYSTEM_PROMPT` in `voice_format.py` is used twice: to write the frontier versions for BNC rows in
training, and as the run-time content step's final "say it plainly" step. Same text, same model,
so the voice model's input at run time looks like what it trained on.


**The exact prompt** (sent to every bland-text writer; generated from `voice_format.py`):

System instruction:
```
Rewrite what this person said as plain, neutral standard English.

- Keep every point they make, in the order they make it. Add nothing, drop nothing, and don't summarise.
- Keep their perspective: first person stays first person, and questions stay questions.
- Remove what belongs to how they spoke, not what they meant: fillers (erm, like, you know), false starts, repeated words, dialect spellings, slang and swearing (replace with a neutral word of the same meaning), and sound markers such as [laughs].
- Exclamations, reactions and backchannel (oh, ah, wow, yay, oh no, oh dear, right, yeah, Jesus or God as an exclamation) are how they spoke. Drop them, unless one is an answer the listener needs (a yes or no that answers a question): write that plainly, once.
- Keep placeholders for removed personal details exactly as written: [name], [place], [number], [address], [email], [date], [detail].
- Use the persona to understand what they meant. Write in plain, neutral English, not in their style, and add nothing from the persona that they did not say.
- Use the earlier conversation only to understand what they meant. Never bring in anything that only someone else said.
- Write complete sentences, but no longer than needed. Don't add politeness, hedges or explanation.
- If part of what they said is too fragmentary to follow, keep its content as plainly as possible rather than guess.

Also give the topic of this stretch: at most six words naming what it is about, taken from what was said.
```

The message (`frontier_user_message(persona, conversation, said)`), for example:
```
Persona: 50-59, male, South East, A level or equivalent, working

Earlier conversation (for understanding only):
Speaker 1: did you go in though
Speaker 2: was it cold

What this person said:
no it was freezing
```

The answer comes back through a tool call (`FRONTIER_TOOL`: `bland` and `topic`). Every bland
text in the dataset was written by Claude Haiku 5.5, or by Sonnet 5.5 redoing a Haiku failure.

**The writer sees the persona** (rich, 4 December; voice-v3). The run-time content step knows
the profile, so the training frontier version is written the same way: the speaker's full persona
(before field dropout) leads the message, and the instruction says to use it for meaning only.
`frontier_user_message` refuses an empty persona. v2's frontier version was written without it. Persona words
turned up as added words in 8 of 13,024 v3 texts, all rejected by the local word check; one hand
read (below) found a gap filled from the persona that got through. The writer's message keeps
the persona on one line (`persona_line`), as the v3 frontier version was written; the labelled layout
of voice-v4 is for the voice model's prompts only, and the frontier version was not written again.

Writer (rich, 3 December): Claude Haiku 5.5 for every row; Sonnet 5.5 only redoes Haiku's
failures. A mix of writers was tried for variety and dropped: in side-by-side reads of 20 rows,
Gemini 3.8 Flash slipped in 7, Sonnet in 4-6, Haiku in 1-2. Stronger models interpret and fill
gaps, which restyle must not learn.

Every frontier version also passes a free local word check (`scripts/voice_bland_batch.py`): too many
words found nowhere in what was said or the conversation, or too many of the speaker's words
missing, and it is rejected. Calibrated by breaking 1,500 texts on purpose: it catches about
90% of an added sentence and half of a deleted one, and also rejects about 5% of good texts.

**Swearing stays in the voice** (rich, 2 December: "it's part of English life"). The frontier version
neutralises it, so the voice model learns to put it back for people who swear, and profiles
swear in chat when the person would.

- **Model: Claude Haiku 5.5** (rich, 2 December), run through the Batch API for the dataset.
  Pairs that fail the meaning check are redone once with Claude Sonnet 5.5.
- **Output:** `{"bland": "...", "topic": "..."}`; the topic (at most six words) only for BNC.
- **Meaning check:** Jev asks two yes/no questions of each pair: every point kept, and nothing
  added. A pair fails if either is under 0.2, and goes to Sonnet. Set on 2 December from a
  calibration on 10 pilot pairs with broken copies made on purpose (`scripts/jev_plain_calibration.py`):
  Jev scored every broken copy below its original, 10 of 10 both ways. Added content scored
  0.03-0.08 against originals at 0.37-0.90. Dropped points (0.01-0.38) overlap a little with
  faithful rewrites that leave out a small aside.
- **Pilot (2 December, 50 rows).** The first instruction left most interjections in ("Oh Jesus",
  "Yes, no", "Oh no, oh no"); Sonnet did the same, so the fix was the instruction, not the model.
  A bullet on exclamations and backchannel took interjections in the frontier versions from 100 to 4
  (originals 223); frontier versions are now 86% of the original's length (median). 6 of 50 pairs
  fail the check, including one where "I bet you sighed" became "Yes, I sighed", which Jev
  scored 0.08.
- **What the checks miss (independent reviews, 3 December).** Jev and the local word check
  catch gross errors but not small ones. Hand reads of frontier versions that passed: 36 read before
  the local word check found small slips in about 28% and content changes in about 14%; 20 read
  after it found slips in 3 (2 of them content). Accepted for the first run (rich); measured
  after training. About 1,200 topics also run past the six words asked for.
- **v3 (4 December, persona given).** 13,024 rows: Haiku 11,429, Sonnet redo 317, none 1,278
  (chat only). 727 Haiku texts failed the meaning check (v2: 789); the local word check
  rejected 667 (v2: 562). 20 hand-read final texts: 3 slips, as in v2. One filled a trailing
  "for my mm" with "for my degree", from the persona; one rebuilt a broken sentence with a
  different meaning; one guessed "two or three doors" from "two yo doors". Cost $1.72 Haiku,
  $1.94 Sonnet, through the Batch API.
- **Cost:** about 13,700 BNC rows (train and eval), about $1.80 on Haiku through the Batch API
  (pilot: $0.00026 a row direct); Sonnet for the roughly 12% that fail, about $4 through the
  Batch API (pilot: $0.005 a row direct); Jev for the meaning checks costs about $0.35 (about 400 input tokens a pair at $0.042 per million input tokens, output free; docs.typesafe.ai/pricing, 2 Dec 2026).

**Placeholders stay in the frontier version** (rich, 2 December). `[name]`, `[place]` and the rest are
content: a specific person, a specific place. At run time the content step writes real names,
which the voice model passes through; it learns where names sit in a sentence from the
placeholders, and copying a name across is easy.


## For the training run: loss averaging

The two sources are balanced by **words** (train: BNC about 1.32M, BES about 1.02M), not by
examples: BNC gives about 12,400 examples (one per row) and BES about 103,400. Average the loss over
target tokens, not per example. Averaged per example, each short BES answer would weigh as much
as a 120-word BNC stretch, and BES would dominate the voice again.

## Decisions on the run-time formats

None at present. Decided on 2 December:
- **Markers in chat output** are kept in what the model writes; the app decides how to show them
  (for example *(laughs)*).
- **Long experiment conditions in quotes** are tested on held-out experiment rows (condition,
  outcome and a real answer) before quotes are switched on: each quote must fit its answer and
  invent nothing outside the condition.
- **Restyle at run time** gets its plain content from the content step above.
