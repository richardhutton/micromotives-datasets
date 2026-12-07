# Voice model: handoff to micromotives-training

For the agent that looks after `micromotives-training`. Updated 7 December 2026. The voice
dataset v3 is built and has passed an independent review. This note says what it is and
what a voice training path needs. That repo's own rules decide how to build it.

## What the voice model is

A second model, separate from the experiment model (rich: two models to serve is fine). It
turns plain English into how a given kind of British person would say or write it. In
micromotives it does two jobs:

- **Chat.** A content step (another model that knows the profile's real record) decides what
  the profile says, in plain English. The voice model restyles that into the person's voice.
- **Quotes.** It writes a short reason explaining an experiment answer, in the person's words.

The design is `docs/VOICE_DATASET_SPEC.md`; the prompt formats are `docs/VOICE_FORMAT.md`.

It does not fit the experiment contract (persona, condition, outcome, response as a single
value). Its target is free text, so it needs its own path, not a variant of the experiment one.

## The export

`hf://richhutton/micromotives-exports/voice/v3@voice-v3` (private; in a browser:
https://huggingface.co/datasets/richhutton/micromotives-exports/tree/voice-v3/voice/v3),
uploaded 7 December 2026 with rich's OK, built from micromotives-datasets commit 308afad;
every file's sha256 was checked against `manifest.json` after downloading it back. v2 has
been deleted from the repo and v1 is superseded: train on v3 only. The smoke run that used
v2 should be rerun on v3.

What changed in v3: the model that wrote the bland text now sees the speaker's full persona,
as the run-time content step does (rich, 4 December). The BES rows and BNC targets are the
same as v2; the restyle prompts' Plain lines and the chat prompts' topics are new.

| File | Examples | Use |
|---|---|---|
| `train.parquet` | 115,797 | training |
| `eval.parquet` | 6,284 | headline eval, for comparing runs |
| `eval_full.parquet` | 2,769 | BNC only, every row of the held-out speakers, for per-group reporting |
| `VOICE_FORMAT.md`, `voice_format.py` | | the prompt formats; run-time code must build prompts with the same file |
| `README.md` | | counts, training notes and known limits: read it |

Train is made of three tasks:

| Task | Source | Examples | What the model learns |
|---|---|---|---|
| `quote` | BES survey open answers | 103,415 | write a person's reason, given the question (and their vote, where there is one) |
| `restyle` | BNC spoken corpus | 7,810 | say a plain-English line the way this person would |
| `chat` | BNC spoken corpus | 4,572 | reply in a conversation in this person's voice |

Target words in train: BNC 1.32M, BES 1.01M. Eval has 5,642 quote, 414 restyle and 228 chat.

Each row has `messages` ready for a chat template (user = prompt, assistant = target), plus
`prompt`, `target`, `task`, `source` (bnc, bes), `split`, `speaker_id` (namespaced `bnc:` or
`bes:`), `persona` (JSON, before dropout), `register`, `context`, `bland_model` and
`target_words`.

Lengths (rough, 3.6 characters a token): median 73 tokens an example, 99th percentile about
750, longest about 1,750. The experiment config's `max_seq_length: 2560` covers it.

## What carries over from the experiment path

- Training on the assistant turn only (`train_on_responses_only`), and the check that the loss
  covers the response and its end marker and nothing of the prompt. It works unchanged on
  free-text targets.
- Pinned export, manifest hash check before reading a row, and a leakage check. For voice the
  unit is the person: no `speaker_id` may be in both train and an eval file. The export already
  asserts this; the training side should check it too, as it does for studies.

## What is different

- **No `format_row`.** The prompts are built by `voice_format.py` and are already in
  `messages`. Do not rebuild them.
- **Do not resample or filter rows.** Field dropout (persona fields blanked at random) and
  the restyle/chat choice for each BNC row are already applied in the export with fixed
  seeds, and the mix by age, education and source was set deliberately.
- **Average the loss over target tokens, not per example.** The sources are balanced by words,
  not examples (BNC about 12,400 examples, BES about 103,400). Per-example averaging would let
  the short BES answers dominate the voice. Please confirm what the trainer does and record it
  in run.json.
- **Evaluation is not the experiment metrics.** There is no value to score. To start, report
  per-token loss on `eval` by `task` and `source`, and on `eval_full` by persona group.
  - Group by the `persona` column, not the prompt: eval prompts carry the same dropout as
    training.
  - `eval_full` rows outside the headline eval have no bland text and keep the recording's
    long header topics, so their prompts differ from training. Compare `eval_full` between
    runs, not with training loss.
  - The headline BNC eval rests on 27 speakers and has no stranger or colleague
    conversations; use it for run-to-run comparison, not population fit.
  - The style checks (spread within a persona group, style embeddings, spoken habits leaking
    into written quotes and back, quotes compared with real BES reasons, and whether restyle
    keeps the bland text's facts) are being built in micromotives-datasets and need
    generations from the trained model.

## Things the model will see that it should not copy blindly

All are listed in the export's README and accepted for the first run (rich):

- **Bland text slips.** The bland lines in restyle prompts were written by Claude Haiku 5.5,
  given the speaker's persona, and filtered by an LLM judge and a local word check, but hand
  reads still find small slips (3 in 20). One in v3 filled a gap from the persona ('for my
  mm' became 'for my degree'). Restyle may learn to drift slightly from its input; the eval
  checks this.
- **Markers and placeholders in targets.** Speech targets contain sound markers ([laughs],
  [sighs]...) and placeholders for removed personal details ([name], [place]...). Both are
  intended. The app maps markers to emoji and handles placeholders after generation.
- **Persona at run time differs by job.** Chat and restyle prompts at run time leave out
  ethnicity and marital status (the speech data never has them); quote prompts keep them.
  `voice_format.py` does this; training data is unchanged.

## Decided: train on a base model as well as an instruct model (rich, 3 Dec 2026)

Train each model twice, same export and settings: once on the instruct model (as now) and once
on its base model (the same weights before instruction and preference training). Compare the
evaluation scores. This applies to the experiment model and to the voice model.

Why: preference training is known to narrow models towards moderate, agreeable answers and to
worsen calibration. The experiment model must match how varied real people are, and the voice
model must not sound like an assistant. Kolluri et al. (the SocSci210 work) did not test a base
model, so the instruct run stays the like-for-like comparison with them and the base run is new.

What changes on the training side: a base model has no chat template, so prompts need a plain
format (prompt, then the answer) and "train on the answer only" must mask by position instead
of by the template's assistant marker.

## Not decided

- The base model and size for the voice model. It may not need the 14B the experiment model
  uses: targets are short and the task is style, not prediction. Rich decides, with a cost.
- Epochs and learning rate. A first run should be small and looked at before a full one.
