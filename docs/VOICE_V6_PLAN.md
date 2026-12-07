# Voice dataset v6: training format and eval (plan, for checking)

From micromotives-datasets, 7 December 2026, agreed with rich. Nothing is built yet. Please
check it against the training and eval side and say what does not fit.

## What the model does in the app

A frontier model chats as the profile, in neutral English. The app keeps the frontier model's
own answers as the chat history. Each new answer goes to the voice model with the persona and
the setting, and the voice model says it the way that person would. The user sees the voiced
version. The voice model only ever gets that one last message, never the chat, and the
frontier model never sees voiced text.

The voice model also writes quotes: a short written reason for an experiment answer.

## The two sources

**BNC2014 (speech).** Recorded everyday conversations, transcribed. There are no questions.
For each speaker we take a stretch of their own words; Claude Haiku 5.5 rewrites it as
neutral English (the frontier version), using the persona and the earlier conversation only
to understand the speech. The model learns the reverse: frontier version in, real speech out.

**BES (writing).** Open answers to survey questions. The model learns: persona and question
(and their vote, where there is one) in, their written answer out.

## Prompt formats

BNC, task `speak`:
```
Persona:
Age: 50-59
Sex: Male
Region: South East
Education: A level or equivalent
Employment: Working
Register: spoken
Context: at home with close family or friends; Scholl pedicure gift and foot treatment
Frontier version: And I just felt that, so I don't know. The old foot thing didn't do very well, really. ...
Task: speak
```
Target: what the person actually said
(`erm and I just felt that so I don't know oh the old foot thing mm didn't do very well really ...`).

BES, task `quote` (the prompt ends `Task: explain` with a vote, `Task: write` without one),
unchanged from v5:
```
Persona:
Age: 18-29
Sex: Female
Ethnicity: White
Education: A level or equivalent
Employment: Working
Marital status: Single
Register: written
Question: What was the main reason you voted for this party?
Answer: Change UK- The Independent Group
Task: explain
```
Target: their written answer (`I liked their campaign advert and they are against brexit`).

Persona fields are dropped at random (fixed seeds, as in v5). In the app, `speak` prompts
leave out ethnicity and marital status, which BNC never records; quotes keep them.

## What changes from v5

1. BNC prompts lose the earlier conversation. The app will not have it.
2. The "reply in the conversation" examples go; every BNC example is `speak`. The 1,278 BNC
   rows with no frontier version are dropped.
3. The task value for these examples was `restyle`; it is now `speak`.
4. About 2,500 short examples are added (10 to 60 words of speech, from talk not already in
   the dataset, same speakers and same train/eval split). v5's frontier versions have a median
   of 92 words and only 139 are under 30, while chat replies in the app are often one or two
   sentences. New frontier versions are written by Haiku with the same prompt and checks
   (about $1, approved by rich).
5. BES `quote` examples are unchanged, byte for byte, except that three held-out questions leave
   train; BES also gains written `speak` examples (see the update at the end).

Expected size in train: about 14,200 BNC examples (11,746 long, about 2,500 short), 94,818 BES
`quote` and about 10,000 BES `speak` (see the update at the end). Exact counts follow the build.

## Columns

`id`, `source` (bnc, bes), `task` (`speak` or `quote`), `split`, `speaker_id`, `register`,
`context`, `question`, `question_source`, `wave`, `frontier_model` (which model wrote the
frontier version), `persona` (JSON, before dropout), `prompt`, `target`, `target_words`,
`messages` (user = prompt, assistant = target), `length` (BNC rows: short or long) and
`held_out_question` (BES rows: true for the three held-out questions).

## Eval

No speaker is in both train and eval.

- **`eval`**: the headline set for comparing runs. Held-out BES answers, and BNC `speak`
  examples from 27 held-out speakers, long and short.
- **`eval_full`**: every other stretch of those held-out speakers' speech, long and short,
  each with a frontier version (Haiku writes them in the same batch, about $0.30). It is for
  results by persona group (age, sex, region and so on).

Every BNC eval row carries three texts: the frontier version (input), the real speech
(target) and, once generated, the model's output.

**The eval makes no API calls** (rich, 7 December). The trained models are scored against
the real speech locally; there is no frontier comparison (no Haiku or Sonnet asked to say the
frontier version in the person's voice). The frontier versions in `eval` and `eval_full` are
written once, while the dataset is built, not by the eval.

## Agreed with micromotives-training (7 December)

1. `voice_format.py` has one function the app calls with the persona, the setting and the
   frontier model's answer; the export builds every `speak` prompt with the same function.
2. ~~The `Context:` line is dropped at random from 10% of `speak` examples.~~ Dropped: the
   app always sends a `Context:` line, so every `speak` example keeps it (rich, 7 December).
3. A `length` column marks each `speak` row `short` (10 to 60 words of speech) or `long`.
   The build reports how many of each land in `eval` and `eval_full`.
4. ~~The frontier comparison's instruction is added to `voice_format.py`.~~ Dropped: the
   eval makes no API calls (rich, 7 December).
5. `max_seq_length` is unchanged; training re-measures on v6.

## Also decided (rich, 7 December)

- Quotes stay as they are: the trained model writes the reason from the question and the
  answer; no frontier model and no frontier versions for BES.
- `voice_format.py` gets the style rules for the app's frontier model, so its chat answers
  read like the frontier versions in training.
- The app keeps the frontier model's own answers as the chat history; only the last answer
  goes to the trained model, and the frontier model never sees voiced text.

## For you to check (answered above)

- Does the `speak` prompt match what the app will send?
- Is anything in the eval missing for the comparisons you plan in `docs/VOICE_EVAL.md`?
- Does the shorter BNC input (no conversation) change `max_seq_length` or anything else in
  the training config?

## Update, 7 December (later): written `speak` examples from BES

Agreed with rich after this plan was checked. Please check this part before the Haiku batch
is sent.

**Why.** Quotes for experiment answers. The experiment scenarios are long (median 108 words)
and the answer is a code, while BES trains quotes on 15 short survey questions. So a quote is
now made the same way as chat: the experiment model answers, the frontier model writes the
reason in plain English, and the voice model turns that reason into the person's own written
words.

**Training.** Haiku writes frontier versions for about 11,330 BES answers of 8 or more words.
Each gives a second example next to its existing quote example, with the same persona fields:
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
Target: their real answer (`I liked their campaign advert and they are against brexit`). The
frontier version above is an illustration; Haiku has not written it yet. Expected: about
10,000 in train, 1,000 in `eval`.

**Held-out questions.** Three BES questions leave training entirely, for both tasks: the two
"changed your view of the parties" questions and "contacted your MP". Their 8,597 train rows
are dropped (not moved, so no train respondent reaches eval). Their eval rows stay in `eval`,
with 330 written `speak` examples, marked `held_out_question`. They test written answers on
questions the model has never seen. So BES `quote` examples in train are no longer
byte-identical to v5: they lose those rows.

**At run time (in voice_format.py).**
- `FRONTIER_QUOTE_STYLE`: the frontier model's instruction for writing the reason.
- `experiment_question(outcome)`: the outcome without its "Only return ..." instruction.
- `runtime_written_speak_prompt(persona, question, reason)`: the written `speak` prompt above,
  with the experiment's question as the context. Quotes keep every persona field.

**Haiku's prompt.** It now gets the persona as the labelled block, the same as the voice
model (the 11,746 existing frontier versions were written from a one-line form and are kept).
For BES it gets the question and their closed answer for understanding only, and a rule for
written habits (misspellings, capitals, punctuation, shorthand). Exact prompts:
`FRONTIER_WRITTEN_SYSTEM_PROMPT` and `frontier_written_message` in voice_format.py.

**For the training side.**
- `voice/evaluate.py`: `TASKS = ("chat", "restyle", "quote")` must become `("speak", "quote")`,
  with its tests. Split `speak` results by `register` (spoken = BNC, written = BES) and report
  `held_out_question` rows on their own.
- `max_seq_length`: BES `speak` prompts are short; no change expected.

**Cost.** Haiku batch $1.23 for 16,882 rows (BNC short, `eval_full`, BES), from Anthropic's
token count; Sonnet redo of failures about $1.40 to $2.30, asked for separately.
