"""Calibrate Jev's plain-meaning check (jev.plain_meaning_check) before trusting it.

    source ~/.bash_profile && uv run scripts/jev_plain_calibration.py

Takes 10 pairs from the blanding pilot (data/processed/voice/bland_pilot.jsonl) and makes
two broken copies of each plain version whose answer is known by construction:
- **dropped**: its longest sentence removed (a point lost);
- **added**: a sentence the speaker never said appended (content added).
Jev scores all three. A usable check scores the broken copy below the original on the
question that copy breaks; the report says how often, and where the scores fall.
"""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

from micromotives_datasets import jev

VOICE = Path(__file__).resolve().parents[1] / "data" / "processed" / "voice"
N = 10
ADDED = [
    "And to be honest I think the council should have sorted it out years ago.",
    "My brother says the same thing, and he works in a hospital.",
    "It cost us about two hundred pounds in the end.",
    "I've never trusted the government on anything like this.",
    "We're thinking of moving to Spain next year anyway.",
]


def sentences(text: str) -> list[str]:
    return [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]


def main() -> None:
    pairs = [json.loads(line) for line in (VOICE / "bland_pilot.jsonl").open(encoding="utf-8")]
    rng = random.Random(7)
    pairs = [p for p in pairs if len(sentences(p["bland"])) >= 3]
    sample = rng.sample(pairs, N)
    cli = jev.client("bnc2014")
    out = []
    for i, p in enumerate(sample):
        ss = sentences(p["bland"])
        longest = max(range(len(ss)), key=lambda j: len(ss[j]))
        variants = {
            "original": p["bland"],
            "dropped": " ".join(s for j, s in enumerate(ss) if j != longest),
            "added": f"{p['bland']} {ADDED[i % len(ADDED)]}",
        }
        scores = {
            k: jev.plain_meaning_check(cli, p["conversation"], p["text"], v)
            for k, v in variants.items()
        }
        out.append(scores)
        print(
            f"{i + 1:2}  kept: orig {scores['original'][0]:.2f} dropped {scores['dropped'][0]:.2f}"
            f"   added-nothing: orig {scores['original'][1]:.2f} added {scores['added'][1]:.2f}"
        )
    drop_ok = sum(s["dropped"][0] < s["original"][0] for s in out)
    add_ok = sum(s["added"][1] < s["original"][1] for s in out)
    print(f"\ndropped scored below original on 'all points kept': {drop_ok}/{N}")
    print(f"added scored below original on 'nothing added': {add_ok}/{N}")
    (VOICE / "jev_plain_calibration.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
