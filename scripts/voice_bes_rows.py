"""Voice v6: the BES answers that get frontier versions, and the held-out questions.

    uv run scripts/voice_bes_rows.py

BES answers so far trained only the quote task (question and answer in, reason out). v6 also
trains a written speak task on them (rich, 7 Dec 2026): Haiku rewrites a real BES answer as a
frontier version, and the model learns frontier version in, the real written answer out, with
the question as the context. At run time this is how a quote for an experiment answer is
written: the frontier model writes the reason, the voice model puts it in the person's words.

- Answers under MIN_WORDS words are left out: the frontier version of "Brexit" is "Brexit.",
  a pair that teaches nothing.
- HELD_OUT questions (rich, 7 Dec 2026) leave training entirely, for both tasks, so eval can
  test written answers on questions the model has never seen. Two families are held out whole
  (a near-twin left in training would not be unseen): the two "changed your view of the
  parties" questions and the "contacted your MP" question. Their train-split rows are dropped,
  not moved, so no train speaker reaches eval; their eval-split rows all go to eval.
- TRAIN rows from the train split and EVAL rows from the eval split (the BES split is by
  respondent), random among the rest.

Writes data/processed/voice/bes_extra.jsonl (gitignored) for
scripts/voice_bland_batch.py --set extra. Prints counts only, never answers.
"""

from __future__ import annotations

import json
import random
from collections import Counter
from pathlib import Path
from typing import Any

VOICE = Path(__file__).resolve().parents[1] / "data" / "processed" / "voice"
MIN_WORDS = 8
TRAIN = 10_000
EVAL = 1_000
SEED = 20261207
HELD_OUT = (
    "Did anything happen during the election campaign that changed your view",
    "Has anything happened in the last few days that has changed your view",
    "Have you contacted your MP",
)


def held_out(question: str) -> bool:
    return question.startswith(HELD_OUT)


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.open(encoding="utf-8")]


def main() -> None:
    rows = read_jsonl(VOICE / "bes_rows.jsonl")
    assert (
        sum(len({r["context"] for r in rows if r["context"].startswith(p)}) for p in HELD_OUT) == 3
    )
    long_enough = [r for r in rows if len(r["text"].split()) >= MIN_WORDS]
    rng = random.Random(SEED)
    pool = {
        split: [r for r in long_enough if r["split"] == split and not held_out(r["context"])]
        for split in ("train", "eval")
    }
    train = rng.sample(pool["train"], TRAIN)
    evals = rng.sample(pool["eval"], EVAL)
    unseen = [r for r in long_enough if r["split"] == "eval" and held_out(r["context"])]
    out = [{**r, "held_out_question": False} for r in train + evals]
    out += [{**r, "held_out_question": True} for r in unseen]
    assert not {r["speaker_id"] for r in train} & {r["speaker_id"] for r in evals + unseen}
    with (VOICE / "bes_extra.jsonl").open("w", encoding="utf-8") as fh:
        for r in out:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")

    share = len(long_enough) / len(rows)
    dropped = sum(1 for r in rows if r["split"] == "train" and held_out(r["context"]))
    print(f"answers of {MIN_WORDS}+ words: {len(long_enough):,} of {len(rows):,} ({share:.0%})")
    print(
        f"sent for frontier versions: train {len(train):,}, eval {len(evals):,}, "
        f"eval on held-out questions {len(unseen):,}; total {len(out):,}"
    )
    print(f"train rows of held-out questions dropped from training (both tasks): {dropped:,}")
    by_q = Counter(r["context"][:60] for r in train)
    print("train sample by question:")
    for q, n in by_q.most_common():
        print(f"  {n:6,}  {q}")


if __name__ == "__main__":
    main()
