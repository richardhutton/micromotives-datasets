"""Voice v6: the short BNC pieces and the eval_full rows that need frontier versions.

    uv run scripts/voice_short_rows.py

The frontier versions in v5 have a median of 92 words; chat answers in the app are often a
sentence or two, so v6 adds short pairs (rich, 7 Dec 2026: 2,500 for training). Short pieces
are cut with the same chunker as the main rows (scripts/build_voice_bnc.py), each with a word
target drawn from 10 to 60, and:

- never overlap speech already in the dataset: a piece is dropped if it shares a turn with a
  row of bnc_selected.jsonl or bnc_eval_full.jsonl by the same speaker in the same
  conversation;
- keep each speaker's train/eval split (the same hash as the main rows);
- training pieces follow the main selection's mix of people: a speaker is drawn in
  proportion to their rows in the selected training set, then one of their pieces at random;
- eval speakers give SHORT_EVAL pieces to `eval` and SHORT_EVAL_FULL to `eval_full`.

Writes data/processed/voice/bnc_extra.jsonl (gitignored): the short pieces (`length`
"short") and the 2,769 eval_full rows (`length` "long", split "eval_full"), for
scripts/voice_bland_batch.py --set extra to write their frontier versions.
"""

from __future__ import annotations

import hashlib
import json
import random
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_voice_bnc as bnc

VOICE = Path(__file__).resolve().parents[1] / "data" / "processed" / "voice"
SHORT_MIN, SHORT_MAX = 10, 60
SHORT_TRAIN = 2500
SHORT_EVAL = 250
SHORT_EVAL_FULL = 500
SEED = 20261207


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.open(encoding="utf-8")]


def span(row: dict[str, Any]) -> tuple[int, int]:
    a, b = row["turns"].split("-")
    return int(a), int(b)


def candidates() -> list[dict[str, Any]]:
    drops: Counter = Counter()
    out = []
    for f in sorted((bnc.SRC / "untagged").glob("*.xml")):
        root = ET.parse(f).getroot()
        seed = int(hashlib.sha256(f"short:{root.get('id')}".encode()).hexdigest()[:16], 16)
        rng = random.Random(seed)
        rows = bnc.chunk(root, drops, lambda r=rng: r.randint(SHORT_MIN, SHORT_MAX), SHORT_MIN)
        out += [r for r in rows if r["words"] <= SHORT_MAX]
    return out


def main() -> None:
    selected = read_jsonl(VOICE / "bnc_selected.jsonl")
    eval_full = read_jsonl(VOICE / "bnc_eval_full.jsonl")
    used: dict[tuple[str, str], list[tuple[int, int]]] = defaultdict(list)
    for r in selected + eval_full:
        used[(r["speaker_id"], r["conversation_id"])].append(span(r))

    def overlaps(r: dict[str, Any]) -> bool:
        a, b = span(r)
        return any(a <= y and x <= b for x, y in used[(r["speaker_id"], r["conversation_id"])])

    pool = [r for r in candidates() if not overlaps(r)]
    by_speaker: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in pool:
        by_speaker[r["speaker_id"]].append(r)
    rng = random.Random(SEED)

    # Training: speakers in proportion to their selected training rows.
    weight = Counter(r["speaker_id"] for r in selected if r["split"] == "train")
    left = {s: rng.sample(rows, len(rows)) for s, rows in by_speaker.items() if s in weight}
    train: list[dict[str, Any]] = []
    while len(train) < SHORT_TRAIN and left:
        names = sorted(left)
        (s,) = rng.choices(names, weights=[weight[n] for n in names])
        train.append({**left[s].pop(), "split": "train"})
        if not left[s]:
            del left[s]

    # Eval speakers: a random draw of their pieces, split between eval and eval_full.
    eval_pool = [r for r in pool if r["split"] == "eval"]
    eval_pick = rng.sample(eval_pool, min(len(eval_pool), SHORT_EVAL + SHORT_EVAL_FULL))
    evals = [{**r, "split": "eval"} for r in eval_pick[:SHORT_EVAL]]
    evals += [{**r, "split": "eval_full"} for r in eval_pick[SHORT_EVAL:]]

    keep = ("words", "prior_uncapped_words")
    short = [{**{k: v for k, v in r.items() if k not in keep}, "length": "short"} for r in train]
    short += [{**{k: v for k, v in r.items() if k not in keep}, "length": "short"} for r in evals]
    full = [{**r, "length": "long"} for r in eval_full]
    train_speakers = {r["speaker_id"] for r in selected if r["split"] == "train"}
    assert not train_speakers & {r["speaker_id"] for r in evals + full}, "speaker leak"
    with (VOICE / "bnc_extra.jsonl").open("w", encoding="utf-8") as fh:
        for r in short + full:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")

    w = sorted(len(bnc.words(r["text"])) for r in short)
    print(
        f"candidate short pieces {len(pool):,} (after dropping overlaps), {len(by_speaker)} speakers"
    )
    print(
        f"short: train {len(train):,}, eval {SHORT_EVAL}, eval_full "
        f"{len(evals) - SHORT_EVAL}; words min {w[0]}, median {w[len(w) // 2]}, max {w[-1]}"
    )
    print(f"train short pieces from {len({r['speaker_id'] for r in train})} speakers")
    print(
        f"eval_full long rows {len(full):,}; total rows for frontier versions {len(short) + len(full):,}"
    )


if __name__ == "__main__":
    main()
