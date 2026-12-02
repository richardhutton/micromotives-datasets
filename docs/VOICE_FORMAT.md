# Voice model: prompt formats

Draft for rich's review, 2 December 2026. This file and
`src/micromotives_datasets/voice_format.py` ship with the voice dataset, so the training agent
sees exactly how every example was built. The same code builds the prompt at run time in
micromotives-service. There is one definition only: a second copy would drift, and the model
would be given prompts in a form it never learned.

Design: `docs/VOICE_DATASET_SPEC.md`. Tests: `tests/test_voice_format.py`.

## The parts every prompt shares

```
Persona: 40-49, female, East Midlands, Degree or other higher education, working, White, divorced
Register: spoken
```

- **Persona** is the seven unified fields in a fixed order: age band, gender, region, education,
  work, ethnicity, marital status. Blank fields are left out, never written as "null".
- **Register** is `spoken` (BNC, and chat at run time) or `written` (BES, and quotes at run time).
- Lines are separated by a single line break. The target is always the person's own words, and
  the prompt is masked out of the loss.

## Chat: BNC rows, and chat at run time

```
Persona: 18-29, male, South East, Degree or other higher education, student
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
Plain: No, it was very cold.
Task: restyle
```
Target: the same `text`. Built only when the row has a `bland` line, so never for BES.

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

**The plain line at run time must look like the bland lines in training.** The bland lines are
written by the blanding model under one instruction (neutral standard English, no fillers, every
point kept, nothing added). If the content step writes plain text in a different style (longer,
more formal, in lists), the voice model gets input unlike what it learned from. So the content
step's final "say it plainly" instruction is the blanding instruction itself, run by the same
model. Both live in one place when the blanding pass is built.

`runtime_chat_prompt` (chat without a plain line) stays for turns that need no facts from the
record, such as small talk, but restyle is the main chat path.

## Quote: BES rows, and quotes at run time

With the person's closed answer:
```
Persona: 50-59, male, East of England, GCSE or below, retired, White, married or civil partnership
Register: written
Question: What is the main reason you plan to vote for this party?
Answer: Conservative
Task: explain
```
Without one (most important issue, for example):
```
Persona: …
Register: written
Question: As far as you’re concerned, what is the SINGLE MOST important issue facing the country at the present time?
Task: write
```
Target: their written answer (`text`).

**At run time**, the experiment's condition and outcome stand where BES has its question, and
the experiment model's answer stands where BES has the person's closed answer:
```
Persona: …
Register: written
Question: <condition>
<outcome>
Answer: <the experiment model's answer>
Task: explain
```

This changes the dataset row for BES: the closed answer is its own field, `answer`, not text
added to `context`. About 60,000 BES rows have one (the vote and non-vote reason questions).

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
  does, so without this their presence would mark a row as a written BES answer, and every
  profile (which always has them) would pull chat towards BES style.
- **10%** for every other field, on every row: light practice for real personas with a gap,
  kept low because each dropped field is information lost.

Check after training: the same profile with and without ethnicity and marital status should give
the same style. If it doesn't, raise the BES rate.

## Settings the model has seen little of

BNC recordings by relationship: close family, partners and very close friends 911; friends and
wider family 263; colleagues 35; acquaintances 29; strangers 8. The default run-time setting is
the one the model has heard least, so the export weights up the colleague, acquaintance and
stranger recordings (rich, 2 December). The relationship labels stay as the BNC recorded them.

## The plain-English instruction

`PLAIN_INSTRUCTION` in `voice_format.py` is used twice: to write the bland lines for BNC rows in
training, and as the run-time content step's final "say it plainly" step. Same text, same model,
so the voice model's input at run time looks like what it trained on.

**Swearing stays in the voice** (rich, 2 December: "it's part of English life"). The plain line
neutralises it, so the voice model learns to put it back for people who swear, and profiles
swear in chat when the person would.

- **Model: Claude Haiku 5.5** (rich, 2 December), run through the Batch API for the dataset.
  Pairs that fail the meaning check are redone once with Claude Sonnet 5.5.
- **Output:** `{"bland": "...", "topic": "..."}`; the topic (at most six words) only for BNC.
- **Meaning check:** Jev, for each pair: does the plain version keep every point and add
  nothing? The threshold is set from a first sample.
- **Cost:** about 20,000 Haiku calls, roughly $3 through the Batch API; Sonnet for failures,
  roughly $3 if 5% fail; Jev for the meaning checks costs about $0.35 (about 400 input tokens a pair at $0.042 per million input tokens, output free; docs.typesafe.ai/pricing, 2 Dec 2026).

**Placeholders stay in the plain line** (rich, 2 December). `[name]`, `[place]` and the rest are
content: a specific person, a specific place. At run time the content step writes real names,
which the voice model passes through; it learns where names sit in a sentence from the
placeholders, and copying a name across is easy.


## Decisions on the run-time formats

None at present. Decided on 2 December:
- **Markers in chat output** are kept in what the model writes; the app decides how to show them
  (for example *(laughs)*).
- **Long experiment conditions in quotes** are tested on held-out experiment rows (condition,
  outcome and a real answer) before quotes are switched on: each quote must fit its answer and
  invent nothing outside the condition.
- **Restyle at run time** gets its plain content from the content step above.
