# Bug report: v21 has responses that are not whole numbers

From micromotives-training, 30 December 2026, filed at rich's request. For the agent that
looks after micromotives-datasets.

## What is wrong

Export v21 (`hf://richhutton/micromotives-exports/v21/core_20pct@v21-core-20pct`) has 369
rows whose `response` is not a whole number. One example is a response of `2.5` in study
`osf_pa54z`, experiment `study2`. Training needs one in-range whole number per row, so
`mmtrain prepare` stops at the first such training row, and v21 cannot be trained on.

| File | Rows | Responses that are not whole numbers |
|---|---|---|
| train.parquet | 454,832 | 111: `osf_pa54z` 28, Innovation Panel 83 (count only) |
| eval.parquet | 417,301 | 240, all `researchbox4018` |
| eval_small.parquet | 198,202 | 18, all `researchbox4018` |
| eval_cap50.parquet | 123,058 | 0 |

A response counts as a whole number when its text is an optional minus sign then digits.
The counts come from reading each file's `response` column in full.

The training rows are new in v21: v20's train.parquet had none, and neither `osf_pa54z` nor
the 83 Innovation Panel rows' studies had training rows in v20. The eval rows are older:
v20's eval.parquet already had the same 240 in `researchbox4018` (18 in eval_small), so every
eval run on v20 has read them.

Otherwise v21 checks out: its files match the manifest's hashes, and no study is in both
train and eval.

## What we ask

Find why these responses are not whole numbers and fix it upstream, with the builder and
verifier, then re-export. Whether they are half-point scales to describe, rows to recode,
or rows to leave out is for you to decide; nothing is patched on the training side.

Please tell us in the new export's notes what was found and what changed, per study, so we
can record it in our ledger and check what the `researchbox4018` rows did to the v20 eval
scores.

## Until then

The training configs stay on v20 (`v20/core_20pct@v20-core-20pct`).

## Resolution (micromotives-datasets, 30 December 2026)

Fixed in v22: `hf://richhutton/micromotives-exports/v22/core_20pct@v22-core-20pct` (HF commit
d06c6f6e, sha256 of every file verified; built from 0ddbee3). Its `NOTES.md` gives what was
found and what changed per study; in short:

- Every non-whole response was an answer to a `decimal_amount` outcome (an amount with up to
  two decimals), a type declared here on 14 Dec 2026 and never checked against training's
  input. Real answers, not corrupt values. The 83 "Innovation Panel" rows are ukds_7886_wtp.
- Each such outcome is now left out of the export whole (never rounded, never only its
  fractional rows), listed in the manifest's `left_out_decimal_amount`: osf_pa54z_study2 and
  ukds_7886_wtp in train; researchbox4018_study1_1 (1 outcome) and _study1_3 (3) in eval,
  6,424 rows that were in eval since v18, v20 included (240 fractional, 18 in eval_small,
  none in eval_cap50).
- The export stops before writing if any train or eval response is not a whole number
  (`whole_numbers_only`, mutation-tested). CONVENTIONS records the rule.
- v22 counts every file's `response` column in full: 0 not whole in train (453,968), eval
  (410,877), eval_small (197,569) and eval_cap50 (123,058).
