# Voice model: handoff to micromotives-training

For the agent that looks after `micromotives-training`. Updated 7 December 2026. The voice
dataset is at v6, the redesign agreed in `docs/VOICE_V6_PLAN.md` (checked by you before the
paid batch). This note says what it is and what a voice training path needs. That repo's own
rules decide how to build it.

## What the voice model is

A second model, separate from the experiment model. It turns plain English written by a
frontier model into how a given kind of British person would say or write it:

- **Chat with a profile.** The frontier model replies as the profile in plain English and keeps
  its own plain replies as the chat history. Only its last reply goes to the voice model, which
  says it in the person's spoken voice. The voice model never sees the chat.
- **A quote for an experiment answer.** The experiment model answers; the frontier model writes
  the reason in plain English; the voice model writes it as the person would type it.

The prompt formats are `docs/VOICE_FORMAT.md` (shipped in the export).

## The export

`hf://richhutton/micromotives-exports/voice/v6@voice-v6` (private; in a browser:
https://huggingface.co/datasets/richhutton/micromotives-exports/tree/voice-v6/voice/v6),
uploaded 7 December 2026, built from micromotives-datasets commit 396ec48; every file's sha256
was checked against `manifest.json` after downloading it back. Train on v6; the voice configs
point at it. Earlier versions (v1 to v5) have been deleted from the repo.

What changed in v6 (rich, 7 December):
- Two tasks: `speak` and `quote`. Every BNC example is `speak` (the v5 task with the frontier
  version, renamed); the "reply in the conversation" examples are gone.
- No prompt carries the earlier conversation.
- 2,234 short BNC examples in train (10 to 60 words of speech), marked by `length`.
- BES gains written `speak` examples: Haiku wrote frontier versions for BES answers of 8 or more
  words; frontier version in, the real written answer out, with the question as context.
- Three BES questions are held out of training for both tasks (`held_out_question`).
- `eval_full` has frontier versions for every row (rows that failed the checks are left out).
- Checked against v5: all 94,818 kept BES quote examples and all 5,642 eval quote examples
  are identical (id, prompt, target); every v5 BNC example with a frontier version has the same
  target, frontier version and persona block in v6.

| File | Examples | Use |
|---|---|---|
| `train.parquet` | 117,107 | training |
| `eval.parquet` | 7,615 | headline eval, for comparing runs |
| `eval_full.parquet` | 2,592 | BNC `speak` only, the other stretches of the held-out speakers |
| `VOICE_FORMAT.md`, `voice_format.py` | | the prompt formats; inference code must use the same file |
| `README.md` | | counts, training notes and known limits: read it |

| Split | BNC `speak` long | BNC `speak` short | BES `speak` | BES `quote` |
|---|---|---|---|---|
| train | 11,164 | 2,234 | 8,891 | 94,818 |
| eval | 582 | 206 | 1,185 (290 held-out questions) | 5,642 (470 held-out questions) |
| eval_full | 2,563 | 29 | | |

Target words in train: BNC 1.26M, BES 1.00M.

Columns: `id`, `source` (bnc, bes), `task` (`speak`, `quote`), `split`, `speaker_id`
(namespaced), `register` (spoken, written), `context`, `question`, `question_source`, `wave`,
`frontier_model`, `length` (BNC: short, long), `held_out_question` (BES: true, false),
`persona` (JSON, before dropout), `prompt`, `target`, `target_words`, `messages`.

Lengths with the Qwen3 tokenizer and chat template: longest 2,400 tokens (one BNC example with
a 1,042-word target; the next is 1,370), mean 110, 99th percentile 359. `max_seq_length: 2560`
still covers it.

**Needed on your side:** `voice/evaluate.py` has `TASKS = ("chat", "restyle", "quote")`; it
must become `("speak", "quote")`, with its tests. Report `speak` by `register` and `length`,
and the `held_out_question` rows on their own.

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
  are already applied in the export with fixed seeds, and the mix by age, education and
  source was set deliberately.
- **Average the loss over target tokens, not per example.** The sources are balanced by words,
  not examples (BNC about 13,400 examples, BES about 103,700). Per-example averaging would let
  the short BES answers dominate the voice. Please confirm what the trainer does and record it
  in run.json.
- **Evaluation is not the experiment metrics.** There is no value to score. To start, report
  per-token loss on `eval` by `task` and `source`, and on `eval_full` by persona group.
  - Group by the `persona` column, not the prompt: eval prompts carry the same dropout as
    training.
  - The headline BNC eval rests on 27 speakers and has no stranger or colleague
    conversations; use it for run-to-run comparison, not population fit.
  - The style checks (spread within a persona group, style embeddings, spoken habits leaking
    into written quotes and back, quotes compared with real BES reasons, and whether `speak`
    keeps the frontier version's facts) are being built in micromotives-datasets and need
    generations from the trained model.

## Things the model will see that it should not copy blindly

All are listed in the export's README and accepted for the first run (rich):

- **Frontier version slips.** The frontier versions were written by Claude Haiku 5.5, given
  the person's persona, and filtered by an LLM judge and a local word check, but hand reads
  still find small slips (3 to 4 in 20). The model may learn to drift slightly from its
  input; the eval checks this.
- **Reactions in frontier versions.** About 12% keep an oh, ah or wow that the frontier model
  in chat is told to leave out.
- **Markers and placeholders in targets.** Speech targets contain sound markers ([laughs],
  [sighs]...) and placeholders for removed personal details ([name], [place]...). Both are
  intended. The app maps markers to emoji and handles placeholders after generation.
- **Persona at inference differs by job.** Chat prompts leave out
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
