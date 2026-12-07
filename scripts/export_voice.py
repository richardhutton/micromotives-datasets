"""Export the voice dataset as training examples (docs/VOICE_DATASET_SPEC.md, Step 8).

    uv run scripts/export_voice.py

Reads data/processed/voice/bnc_blanded.jsonl (BNC rows with plain lines; scripts/
voice_bland_batch.py merge), bnc_eval_full.jsonl and bes_rows.jsonl, and writes
data/processed/voice/export/ (gitignored):

- train.parquet, eval.parquet, eval_full.parquet: one row per training example.
  `prompt` and `target` as built by voice_format.training_examples, and `messages` (user =
  prompt, assistant = target) for a chat template; train on the assistant turn only.
- VOICE_FORMAT.md and voice_format.py: the prompt formats, shipped so the training run and
  the run-time code build prompts the same way.
- README.md: counts and the training notes (average the loss over target tokens).
- manifest.json: the sha256 of every file above, the version and the commit it was built from
  (marked -dirty if the working tree had uncommitted changes).

Field dropout is drawn per row from a seed derived from the row, so a re-export gives the
same prompts. eval_full is BNC only: all rows of the held-out speakers, for per-group
reporting; the headline eval is `eval`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import shutil
import subprocess
from collections import Counter
from pathlib import Path
from typing import Any

import pandas as pd

from micromotives_datasets import voice_format as vf

REPO = Path(__file__).resolve().parents[1]
VOICE = REPO / "data" / "processed" / "voice"
OUT = VOICE / "export"
VERSION = "voice-v5"
CODE = re.compile(r"^(S\d{4}|UNK[A-Z]+): ", re.M)


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.open(encoding="utf-8")]


def row_key(row: dict[str, Any]) -> str:
    key = "|".join(
        str(row.get(k))
        for k in ("source", "speaker_id", "conversation_id", "turns", "wave", "question", "text")
    )
    return hashlib.sha256(key.encode()).hexdigest()


def examples(rows: list[dict[str, Any]], split: str) -> list[dict[str, Any]]:
    out = []
    for row in rows:
        key = row_key(row)
        rng = random.Random(int(key[:16], 16))
        for ex in vf.training_examples(row, rng):
            out.append(
                {
                    "id": f"{key[:20]}:{ex['task']}",
                    "source": row["source"],
                    "task": ex["task"],
                    "split": split,
                    "speaker_id": f"{row['source']}:{row['speaker_id']}",
                    "register": row["register"],
                    "context": row["context"],
                    "question": row.get("question"),
                    "question_source": row.get("question_source"),
                    "wave": row.get("wave"),
                    "frontier_model": row.get("bland_model"),
                    "persona": json.dumps(row["persona"], ensure_ascii=False),
                    "prompt": ex["prompt"],
                    "target": ex["target"],
                    "target_words": len(ex["target"].split()),
                    "messages": [
                        {"role": "user", "content": ex["prompt"]},
                        {"role": "assistant", "content": ex["target"]},
                    ],
                }
            )
    return out


def check(exs: list[dict[str, Any]]) -> None:
    """Fail loudly on anything that must never reach training."""
    for e in exs:
        p = e["prompt"]
        assert e["target"].strip(), e["id"]
        assert p.startswith("Persona:\n") and "\nRegister: " in p, e["id"]
        assert not CODE.search(p), f"corpus speaker code in prompt {e['id']}"
        block = p.split("\nRegister: ")[0]
        assert "None" not in block and ": \n" not in block + "\n", f"blank in persona {e['id']}"
        if e["task"] == "restyle":
            assert f"\n{vf.FRONTIER_LABEL} " in p, e["id"]
        if e["source"] == "bes":
            assert "\nQuestion: " in p and e["task"] == "quote", e["id"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bnc", default="bnc_blanded.jsonl", help="dry run: bnc_selected.jsonl")
    bnc = read_jsonl(VOICE / ap.parse_args().bnc)
    bes = read_jsonl(VOICE / "bes_rows.jsonl")
    full = read_jsonl(VOICE / "bnc_eval_full.jsonl")
    splits = {
        "train": examples([r for r in bnc + bes if r["split"] == "train"], "train"),
        "eval": examples([r for r in bnc + bes if r["split"] == "eval"], "eval"),
        "eval_full": examples(full, "eval_full"),
    }
    train_speakers = {e["speaker_id"] for e in splits["train"]}
    for name in ("eval", "eval_full"):
        leak = train_speakers & {e["speaker_id"] for e in splits[name]}
        assert not leak, f"{len(leak)} speakers in both train and {name}"

    OUT.mkdir(parents=True, exist_ok=True)
    lines = ["# micromotives voice dataset", "", "Built by scripts/export_voice.py.", ""]
    for name, exs in splits.items():
        check(exs)
        pd.DataFrame(exs).to_parquet(OUT / f"{name}.parquet", index=False)
        by = Counter((e["source"], e["task"]) for e in exs)
        words: Counter[str] = Counter()
        for e in exs:
            words[e["source"]] += e["target_words"]
        lines += [
            f"## {name}: {len(exs):,} examples",
            "",
            *(f"- {s} {t}: {n:,}" for (s, t), n in sorted(by.items())),
            *(f"- {s} target words: {n:,}" for s, n in sorted(words.items())),
            "",
        ]
    lines += [
        "## Training notes",
        "",
        "- Train on the assistant turn only; the prompt is context.",
        "- Average the loss over target tokens, not per example: the two sources are balanced",
        "  by words, and per-example averaging would let short BES answers dominate.",
        "- `eval` is the headline set (run-to-run comparison; BNC part rests on 27 speakers).",
        "  `eval_full` (BNC only, every row of the held-out speakers) is for per-group",
        "  reporting, not population fit.",
        "- Score per persona group with the `persona` column, not the prompt: eval prompts carry",
        "  the same field dropout as training.",
        "- `eval_full` rows outside the headline eval have no frontier version and keep the recording's",
        "  header topics in `context`, so their prompts differ from training: use it for",
        "  per-group comparisons between runs, not as a like-for-like loss.",
        "- The headline BNC eval (27 speakers) has no stranger or colleague recordings; the",
        "  run-time default setting is untested there.",
        "- Known limits, accepted for the first run (rich, 3 Dec 2026):",
        "  - The 'Frontier version:' lines (restyle prompts) were written by Claude Haiku 5.5",
        "    (Sonnet 5.5 for redos; the `frontier_model` column), given the speaker's",
        "    persona as the run-time content step is (voice-v3, rich 4 Dec 2026), and checked by",
        "    an LLM judge and a local word check. Hand reads still find small meaning slips: 3 in",
        "    20 (v2 and v3 alike), one in v3 a gap filled from the persona ('for my mm' became",
        "    'for my degree'). Check after training whether restyle output keeps the frontier",
        "    version's facts.",
        "  - About 12% of frontier versions end a fragment with '...' where the speaker trailed off;",
        "    a few keep 'er' (54) or a swear word (21).",
        "  - BNC topics are meant to be at most six words; about 1,200 run longer.",
        "  - The local word check also rejects about 5% of good frontier versions; those rows give",
        "    chat examples only. Rows with swearing lose theirs more often (16% against 8%),",
        "    so restyle sees fewer swearing examples; chat still has them.",
        "  - BES answers are kept as written: about 1% are in capitals, a few dozen are",
        "    non-answers such as 'don't know but...'.",
        "  - A few BNC settings are mislabelled from the corpus headers (153 just 'conversation').",
        "  - Eval speakers' words can appear in train prompts as the other side of a",
        "    conversation (masked from the loss); no eval target appears in train.",
        "- The persona is laid out like the experiment persona: 'Persona:' then one",
        "  'Label: value' line per field (voice-v4, 7 Dec 2026). Only the layout changed from",
        "  v3; the values, dropout, frontier versions and targets are the same.",
        "- The line holding the frontier model's version of what the person said is",
        "  'Frontier version:' and the column naming its writer is `frontier_model` (voice-v5,",
        "  7 Dec 2026; up to v4 they were 'Plain:' and `bland_model`). Nothing else changed.",
        "- Prompts are built by voice_format.py, shipped here; run-time code must use it too.",
        "- Under the BNC licence and BES's terms, this export stays private.",
        "",
    ]
    (OUT / "README.md").write_text("\n".join(lines), encoding="utf-8")
    shutil.copy(REPO / "docs" / "VOICE_FORMAT.md", OUT / "VOICE_FORMAT.md")
    shutil.copy(REPO / "src" / "micromotives_datasets" / "voice_format.py", OUT / "voice_format.py")
    commit = subprocess.run(
        ["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=REPO
    ).stdout.strip()
    dirty = subprocess.run(
        ["git", "status", "--porcelain"], capture_output=True, text=True, cwd=REPO
    ).stdout.strip()
    manifest = {
        "dataset": "micromotives voice",
        "version": VERSION,
        "built_from_commit": commit + ("-dirty" if dirty else ""),
        "files": {
            f.name: hashlib.sha256(f.read_bytes()).hexdigest()
            for f in sorted(OUT.iterdir())
            if f.is_file() and f.name != "manifest.json"
        },
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
