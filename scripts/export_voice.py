"""Export the voice dataset as training examples (docs/VOICE_DATASET_SPEC.md, Step 8).

    uv run scripts/export_voice.py

Reads data/processed/voice/bnc_blanded_v7.jsonl (BNC rows with frontier versions;
scripts/voice_bland_batch.py merge), extra_blanded_v7.jsonl (voice-v6: the short BNC pieces,
eval_full and the BES frontier versions; merge --set extra) and bes_rows.jsonl, and writes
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
same prompts. eval_full is BNC only: the other stretches of the held-out speakers' speech,
for per-group reporting; the headline eval is `eval`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any

import pandas as pd

from micromotives_datasets import voice_format as vf

sys.path.insert(0, str(Path(__file__).resolve().parent))
import voice_bes_rows as vbr
import voice_bland_batch as vbb

REPO = Path(__file__).resolve().parents[1]
VOICE = REPO / "data" / "processed" / "voice"
OUT = VOICE / "export"
VERSION = "voice-v7"
CODE = re.compile(r"^(S\d{4}|UNK[A-Z]+): ", re.M)


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.open(encoding="utf-8")]


def row_key(row: dict[str, Any]) -> str:
    """A row's id and dropout seed. voice-v7 keys a BNC row on its transcript as it was
    (`text_raw`), so punctuating a target leaves its id and persona fields as in v6."""
    key = "|".join(
        str(row.get("text_raw", row["text"]) if k == "text" else row.get(k))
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
                    "length": row.get("length", "long") if row["source"] == "bnc" else None,
                    "held_out_question": (
                        vbr.held_out(row["context"]) if row["source"] == "bes" else None
                    ),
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
        if e["source"] == "bnc":
            assert e["task"] == "speak" and f"\n{vf.FRONTIER_LABEL} " in p, e["id"]
            # voice-v7: every BNC target was punctuated; an unpunctuated one is a row that
            # missed the pass (the transcripts themselves carry question marks only).
            assert any(c in e["target"] for c in ".,!"), f"unpunctuated BNC target {e['id']}"
            assert "\nConversation:" not in p and "\nSpeaker " not in p, e["id"]
            assert e["length"] in ("short", "long"), e["id"]
        if e["source"] == "bes":
            if e["task"] == "quote":
                assert "\nQuestion: " in p, e["id"]
            else:
                assert e["task"] == "speak" and "\nRegister: written\nContext: " in p, e["id"]
                assert (
                    f"\n{vf.FRONTIER_LABEL} " in p
                    and "\n" not in p.split("Context: ")[1].split(f"\n{vf.FRONTIER_LABEL}")[0]
                ), e["id"]
            if e["split"] == "train":
                assert not e["held_out_question"], f"held-out question in train {e['id']}"


def load() -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    """BNC, BES and eval_full rows for v6. BNC: the main rows (bnc_blanded.jsonl) plus the
    short pieces; eval_full: the extra set's eval_full rows, long and short, each with its
    frontier version where it passed. BES: every row, with a frontier version where one was
    written and passed; train rows of the held-out questions are dropped."""
    # voice-v7 (rich, 10 Dec 2026): BNC targets punctuated, an unfinished last sentence cut
    # off and its frontier version rewritten (scripts/voice_punctuate.py final).
    bnc = read_jsonl(VOICE / "bnc_blanded_v7.jsonl")
    extra = read_jsonl(VOICE / "extra_blanded_v7.jsonl")
    extra_bnc = [r for r in extra if r["source"] == "bnc"]
    bnc += [r for r in extra_bnc if r["split"] in ("train", "eval")]
    full = [r for r in extra_bnc if r["split"] == "eval_full"]
    bland = {vbb.row_id(r): r for r in extra if r["source"] == "bes"}
    bes = []
    for r in read_jsonl(VOICE / "bes_rows.jsonl"):
        if r["split"] == "train" and vbr.held_out(r["context"]):
            continue
        got = bland.get(vbb.row_id(r))
        if got and got.get("bland"):
            r = {**r, "bland": got["bland"], "bland_model": got["bland_model"]}
        bes.append(r)
    return bnc, bes, full


def main() -> None:
    argparse.ArgumentParser().parse_args()
    bnc, bes, full = load()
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
        "- Two tasks (voice-v6, 7 Dec 2026). `speak`: persona, register, context and the",
        "  frontier version in, the person's own words out. BNC rows are spoken (context: the",
        "  setting and topic); BES rows are written (context: the question). `quote`: persona,",
        "  BES question and closed answer in, their written answer out (unchanged from v5).",
        "  No prompt carries the earlier conversation; the 'reply in the conversation' examples",
        "  are gone, and BNC rows without a frontier version give no example.",
        "- BNC targets are punctuated (voice-v7, 10 Dec 2026). BNC2014 was transcribed with",
        "  question marks only; Claude Haiku 5.5 added full stops, commas and capitals, and code",
        "  rebuilt each target from the transcript's own words, so no word changed. A last",
        "  sentence the recording cut off part-way was removed and that row's frontier version",
        "  written again from the shorter text. `text_raw` is not exported; it stays in the rows.",
        "- `length` marks BNC `speak` rows short (10 to 60 words of speech, new in v6) or long.",
        "- Three BES questions are held out of training for both tasks (the two 'changed your",
        "  view of the parties' questions and 'contacted your MP'); their eval rows carry",
        "  `held_out_question` = true. Report them on their own: they are questions the model",
        "  has never seen.",
        "- `eval_full` is BNC `speak` only: every other stretch of the held-out speakers' speech,",
        "  long and short, each with a frontier version (rows whose frontier version failed the",
        "  checks are left out). For per-group reporting, not population fit.",
        "- The headline BNC eval (27 speakers) has no stranger or colleague recordings; the",
        "  run-time default setting is untested there.",
        "- Known limits, accepted (rich, 3 and 7 Dec 2026):",
        "  - Frontier versions were written by Claude Haiku 5.5 (Sonnet 5.5 for redos; the",
        "    `frontier_model` column) and checked by an LLM judge and a local word check. Hand",
        "    reads still find small meaning slips, about 3 to 4 in 20 (v6: a subject added,",
        "    a word dropped, an insult softened to a neutral word).",
        "  - About 12% of frontier versions keep a reaction (oh, ah, wow) that the frontier model",
        "    at run time is told to leave out, and about 12% end a fragment with '...'.",
        "  - Up to v5 Haiku saw the persona as one line of values; from v6 as the labelled block.",
        "    The older frontier versions are kept.",
        "  - BNC topics are meant to be at most six words; about 1,200 run longer.",
        "  - The local word check rejects some good frontier versions; those rows give no",
        "    `speak` example (BES rows keep their `quote` example).",
        "  - BES answers are kept as written: about 1% are in capitals, a few dozen are",
        "    non-answers such as 'don't know but...'. Answers under 8 words have no frontier",
        "    version.",
        "  - A few BNC settings are mislabelled from the corpus headers (153 just 'conversation').",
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
