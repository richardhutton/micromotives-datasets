# Voice model: handoff to micromotives-training

Written 2 December 2026 for the agent that looks after `micromotives-training`. The voice
dataset is built, checked by a separate agent and uploaded. This note says what it is and
what a voice training path needs. That repo's own rules decide how to build it.

## What the voice model is

A second model, separate from the experiment model (rich: two models to serve is fine). It
turns plain English into how a given kind of British person would say or write it. At run time
it does two jobs in micromotives: it restyles a profile's chat replies, and it writes a short
quote explaining an experiment answer. The design is `docs/VOICE_DATASET_SPEC.md`; the prompt
formats are `docs/VOICE_FORMAT.md`.

It does not fit the experiment contract (persona, condition, outcome, response as a single
value). Its target is free text, so it needs its own path, not a variant of the experiment one.

## The export

`hf://richhutton/micromotives-exports/voice/v2@voice-v2` (private; v1 is superseded), built
from the micromotives-datasets commit named in its manifest. NOT YET UPLOADED: v2 waits for an
independent review and rich's go (3 Dec). `manifest.json` holds the sha256 of every file.

| File | Examples | Use |
|---|---|---|
| `train.parquet` | 115,804 | training |
| `eval.parquet` | 6,284 | headline eval, for comparing runs |
| `eval_full.parquet` | 2,769 | BNC only, every row of the held-out speakers, for per-group reporting |
| `VOICE_FORMAT.md`, `voice_format.py` | | the prompt formats; run-time code must build prompts with the same file |
| `README.md` | | counts and training notes |

Each row has `messages` ready for a chat template (user = prompt, assistant = target), plus
`prompt`, `target`, `task` (chat, restyle, quote), `source` (bnc, bes), `split`,
`speaker_id` (namespaced `bnc:` or `bes:`), `persona` (JSON) and `target_words`.

Lengths (rough, 3.6 characters a token): median 73 tokens an example, 99th percentile about
750, longest about 1,750. The experiment config's `max_seq_length: 2560` covers it.

## What carries over from the experiment path

- Training on the assistant turn only (`train_on_responses_only`) and the check that the loss
  covers the response and its end marker and nothing of the prompt. It works unchanged on
  free-text targets.
- Pinned export, manifest hash check before reading a row, and a leakage check. For voice the
  unit is the person: no `speaker_id` may be in both train and an eval file. The export already
  asserts this; the training side should check it too, as it does for studies.
- Field dropout and the restyle/chat split are already applied in the export, with fixed
  seeds. Training must not resample or filter rows.
- Score per persona group with the `persona` column, not the prompt: eval prompts carry the
  same dropout as training. `eval_full` prompts keep header topics and have no plain lines, so
  compare it between runs, not with training loss.

## What is different

- **No `format_row`.** The prompts are built by `voice_format.py` and are already in
  `messages`. Do not rebuild them.
- **Average the loss over target tokens, not per example.** The two sources are balanced by
  words (train: BNC 1.32M, BES 1.02M), not examples (BNC about 12,400, BES about 103,400).
  Per-example averaging would let the short BES answers dominate the voice. Please confirm what
  the trainer does now and record it in run.json.
- **Evaluation is not the experiment metrics.** There is no value to score. To start, report
  per-token loss on `eval` by `task` and `source`, and on `eval_full` by persona group. The
  style checks (spread within a persona group, style embeddings, marker rate, quotes compared
  with real BES reasons) are being built in micromotives-datasets and need generations from
  the trained model.

## Not decided

- The base model and size for the voice model. It may not need the 14B the experiment model
  uses: targets are short and the task is style, not prediction. Rich decides, with a cost.
- Epochs and learning rate. A first run should be small and looked at before a full one.
