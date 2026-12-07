# Voice model: prompt formats

Voice-v6, 7 December 2026. This file and `src/micromotives_datasets/voice_format.py` ship with
the voice dataset, so the training agent sees exactly how every example was built. The same
code builds the prompts at inference. There is one definition only: a second copy would drift,
and the model would be given prompts in a form it never learned.

Design: `docs/VOICE_DATASET_SPEC.md`. Plan and sign-off: `docs/VOICE_V6_PLAN.md`. Tests:
`tests/test_voice_format.py`.

## What the model does

The voice model turns plain English written by a frontier model into a particular person's own
words. It is used in two ways:

1. **Chat with a profile.** The frontier model replies as the profile in plain English and
   keeps its own plain replies as the chat history. Its last reply goes to the voice model,
   which says it the way this person would (spoken). The voice model never sees the chat, and
   the frontier model never sees voiced text.
2. **A quote for an experiment answer.** The experiment model answers an experiment for a
   persona. The frontier model is given the scenario, the question, the options, that answer
   and the persona, and writes the reason in plain English. The voice model turns that reason
   into the person's own written words.

Both use the task `speak`. A third task, `quote`, is kept from earlier versions.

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
  then one `Label: value` line per field: Age (the band), Sex, Ethnicity, Region, Education,
  Employment, Marital status. Values are the crosswalk's, first letter capitalised. Blank
  fields are left out (voice-v4).
- **Register** is `spoken` (BNC, and chat) or `written` (BES, and quotes).
- Lines are separated by a single line break. The target is always the person's own words, and
  the prompt is masked out of the loss.

## `speak`, spoken: BNC rows, and chat

```
Persona:
Age: 30-39
Sex: Male
Region: Wales
Education: Degree or other higher education
Employment: Working
Register: spoken
Context: at home with close family or friends; Jars, sealing lids, and the dog
Frontier version: Yes, please. Right, the lid's in the... oh, it's all right, it's sealed, is it? ...
Task: speak
```
Target: what the person actually said (`text`).

- Context is the recording's setting and a topic of at most six words.
- No earlier conversation (removed in v6: the voice model never has it in use).
- A BNC row without a frontier version gives no example.
- `length` marks each row `long` (the main rows, median about 90 words) or `short` (10 to 60
  words of speech, new in v6, because chat replies are often a sentence or two).

In chat: `runtime_speak_prompt(persona, frontier_answer, setting, topic)`. The setting defaults
to "talking with a stranger". Ethnicity and marital status are left out (`CHAT_OMITS`), because
BNC never records them. The frontier model ends its chat prompt with `FRONTIER_CHAT_STYLE`, so
its replies read like the frontier versions in training.

## `speak`, written: BES rows, and quotes (new in v6)

```
Persona:
Age: 18-29
Sex: Female
Ethnicity: White
Education: A level or equivalent
Employment: Working
Marital status: Single
Register: written
Context: What was the main reason you voted for this party?
Frontier version: I liked their campaign advert, and they oppose Brexit.
Task: speak
```
Target: their real written answer (`I liked their campaign advert and they are against brexit`).

- Context is the BES question, on one line.
- Only answers of 8 or more words have a frontier version.
- The same row also gives a `quote` example, with the same persona fields.

For a quote: `experiment_question(outcome)` removes the experiment model's "Only return ..."
instruction from the outcome, and `runtime_written_speak_prompt(persona, question, reason)`
builds the prompt above with that question as the context and the frontier model's reason as the
frontier version. The frontier model writes the reason under `FRONTIER_QUOTE_STYLE`. Quotes keep
every persona field.

**Held-out questions.** Three BES questions are kept out of training for both tasks: the two
"changed your view of the parties" questions and "contacted your MP". Their eval rows carry
`held_out_question` = true and test written answers on questions the model has never seen.

## `quote`: BES rows (unchanged from v5)

With the person's closed answer:
```
Persona:
...
Register: written
Question: What is the main reason you plan to vote for this party?
Answer: Conservative
Task: explain
```
Without one (most important issue, for example), the `Answer:` line is left out and the task
line is `Task: write`. Target: their written answer.

## From a profile to a persona

`persona_from_profile(facts)` turns an Innovation Panel profile's facts into the seven fields
through the crosswalk (`data/catalog/voice_persona_crosswalk.json`). The exact age becomes its
band; a label the crosswalk does not know becomes a blank, never a guess. Experiment personas
from other sources (US labels, for example) have no conversion yet.

## Field dropout

Applied when the training examples are written (`dropout_rates`, `drop_fields`): 30% for
ethnicity and marital status on BES rows, 10% for every other field on every row. It is the
first draw from each row's seeded generator, so a row keeps the same persona fields across
versions.

## How the frontier versions were written

Claude Haiku 5.5 through the Batch API, thinking off, with the tool `plain_version` forced (its
field is `bland`, the name it was first sent with). Pairs that fail the meaning check are redone
once with Claude Sonnet 5.5. The `frontier_model` column names the writer.

**Spoken (BNC).** System prompt `FRONTIER_SYSTEM_PROMPT` plus `FRONTIER_TOPIC_PROMPT`; message
`frontier_user_message(persona, conversation, said)`:
```
Persona:
Age: 18-29
Sex: Male
Region: North West
Education: GCSE or below
Employment: Student

Earlier conversation (for understanding only):
Speaker 1: ah
Speaker 2: you actually knew you were spending it

What this person said:
I didn't even pre-drink ... so I spent about a hundred pound
```
Haiku uses the earlier conversation to understand the words; the voice model never sees it.

**Written (BES).** System prompt `FRONTIER_WRITTEN_SYSTEM_PROMPT` (it names writing habits:
misspellings, capitals, punctuation, shorthand); tool `FRONTIER_WRITTEN_TOOL` (no topic);
message `frontier_written_message(persona, question, answer, wrote)`:
```
Persona:
...

Question they were answering (for understanding only):
What was the main reason you voted for this party?
Their answer to it: Change UK- The Independent Group

What this person wrote:
I liked their campaign advert and they are against brexit
```

**The persona Haiku sees.** From v6, the labelled block above. The frontier versions written up
to v5 (11,746) were written from a one-line form (`persona_line`) and are kept.

**Checks.**
- Jev asks two yes/no questions of each pair: every point kept, and nothing added. A pair fails
  if either is under 0.2 and goes to Sonnet. Written answers get a written version of the
  question.
- A free local word check (`scripts/voice_bland_batch.py`) rejects a frontier version with too
  many new words or too many of the person's words missing; for written answers, a misspelled
  word whose correct spelling is there counts as kept. It also rejects a frontier version under
  half the original's length, or longer than 1.15 times it (2 times for written answers, which
  are often not sentences), and any invented placeholder.

**v6 batch (7 December).** 16,882 requests: Haiku $1.37, Sonnet redo of 276 failures $0.61.
Jev failed 0.2% of BES pairs and about 4.5% of BNC pairs. Hand reads of 20 final pairs found
3 to 4 small slips (a subject added, a word dropped, an insult softened), as in earlier
versions.

**Known limits.** About 12% of frontier versions keep a reaction (oh, ah, wow) that the
frontier model in chat is told to leave out. Swearing is neutralised in the frontier version, so
the voice model learns to put it back for people who swear. Placeholders (`[name]`, `[place]`)
are kept as content.

## For the training run: loss averaging

Average the loss over target tokens, not per example. Averaged per example, each short BES
answer would weigh as much as a long BNC stretch, and BES would dominate. v6 train target words:
BNC about 1.26M, BES about 1.00M.
