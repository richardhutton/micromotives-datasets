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

## Open, for rich

1. **Markers at run time.** The model will write `[laughs]` and the like in chat. Show them, turn
   them into something else, or strip them before display?
2. **Condition length.** An experiment condition is usually much longer than a BES question. The
   quote prompt has the right shape, but whether the model copes with long questions has to be
   tested on held-out data before it is relied on.
3. **Restyle at run time** still needs a source of plain content (Known gaps, item 5).
