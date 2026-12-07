# Voice model: handoff to micromotives-training

For the agent that looks after `micromotives-training`. Updated 7 December 2026. The voice
dataset is at v5: v3, which passed an independent review, with the persona relaid (v4)
and one line and one column renamed (v5). This note says what it is and what a voice
training path needs. That repo's own rules decide how to build it.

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

`hf://richhutton/micromotives-exports/voice/v5@voice-v5` (private; in a browser:
https://huggingface.co/datasets/richhutton/micromotives-exports/tree/voice-v5/voice/v5),
uploaded 7 December 2026, built from micromotives-datasets commit 2e33094; every file's
sha256 was checked against `manifest.json` after downloading it back. Train on v5; the voice
configs in micromotives-training point at it. v4 has been deleted from the repo; v3, v2 and
v1 are superseded.

What changed in v5 (rich, 7 December): the restyle line holding the frontier model's version
of what the person said was `Plain:` and is now `Frontier version:`, and the column naming
the model that wrote it was `bland_model` and is now `frontier_model`. Nothing else changed:
checked against v4, the same rows, ids, targets and other columns, and every prompt identical
apart from that label.

What changed in v4 (micromotives-training's request, agreed with rich, 7 December): the
persona is laid out like the experiment persona, `Persona:` then one `Label: value` line per
field with `persona/render.py`'s labels and order (Age, Sex, Ethnicity, Region, Education,
Employment, Marital status; Sex and Employment as the Innovation Panel rows use), values
first letter capitalised. Nothing else changed. Checked against v3: the same rows and ids in
every file, targets and every other column identical, and every prompt identical outside the
persona block. With the Qwen3 tokenizer and chat template the longest example is 1,382 tokens
(v3: 1,374) and the mean 138.5 (v3: 123.9), so `max_seq_length: 2560` still covers it. The
frontier version was not written again; its writer's message keeps the one-line persona.

What changed in v3: the model that wrote the frontier version now sees the speaker's full persona,
as the run-time content step does (rich, 4 December). The BES rows and BNC targets are the
same as v2; the restyle prompts' Frontier versions and the chat prompts' topics are new.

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
`bes:`), `persona` (JSON, before dropout), `register`, `context`, `frontier_model` and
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
  - `eval_full` rows outside the headline eval have no frontier version and keep the recording's
    long header topics, so their prompts differ from training. Compare `eval_full` between
    runs, not with training loss.
  - The headline BNC eval rests on 27 speakers and has no stranger or colleague
    conversations; use it for run-to-run comparison, not population fit.
  - The style checks (spread within a persona group, style embeddings, spoken habits leaking
    into written quotes and back, quotes compared with real BES reasons, and whether restyle
    keeps the frontier version's facts) are being built in micromotives-datasets and need
    generations from the trained model.

## Things the model will see that it should not copy blindly

All are listed in the export's README and accepted for the first run (rich):

- **Frontier version slips.** The frontier versions in restyle prompts were written by Claude Haiku 5.5,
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
model. rich has since dropped the comparison with them (micromotives-training ledger 20).

On the training side, base models keep the Qwen chat template, and each answer ends with
`<|endoftext|>`, because the base model never learned to write `<|im_end|>`
(micromotives-training ledger 18 and 19). This has been tested and works.

## Not decided

- The base model and size for the voice model. A move to Qwen3.5-9B, base and instruct, is
  proposed for voice and for the experiment model; not yet decided.
- Epochs and learning rate. A first run should be small and looked at before a full one.
