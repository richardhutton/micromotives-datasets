"""The full blanding pass for the BNC voice rows (approved 2 Dec 2026, about $6.25).

Stages, each resumable; state lives in data/processed/voice/bland/ (gitignored):

    source ~/.bash_profile && uv run scripts/voice_bland_batch.py submit haiku
    source ~/.bash_profile && uv run scripts/voice_bland_batch.py collect haiku
    source ~/.bash_profile && uv run scripts/voice_bland_batch.py check haiku
    source ~/.bash_profile && uv run scripts/voice_bland_batch.py submit sonnet   # failures only
    source ~/.bash_profile && uv run scripts/voice_bland_batch.py collect sonnet
    source ~/.bash_profile && uv run scripts/voice_bland_batch.py check sonnet
    uv run scripts/voice_bland_batch.py merge

- Haiku 5.5 through the Batch API for every row of bnc_selected.jsonl (train and eval).
- Jev's two questions on every pair; a pair fails if either is under THRESHOLD (0.2, from
  scripts/jev_plain_calibration.py).
- Failures (and rows where Haiku did not answer) are redone once with Sonnet 5.5 and checked
  again. A row failing twice gets no bland line: it gives a chat example only, never a
  restyle example built on a plain line that changes the meaning.
- merge applies the 50% length guard (a plain line under half the original's words is
  dropped) and writes bnc_blanded.jsonl: each row with `bland`, `topic`, `bland_model` and the Jev
  scores, and the context's topic replaced by the written topic.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, cast

import anthropic

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_voice_bnc as bnc
import voice_bland as vb
from micromotives_datasets import jev
from micromotives_datasets import voice_format as vf

VOICE = Path(__file__).resolve().parents[1] / "data" / "processed" / "voice"
STATE = VOICE / "bland"
ROWS = VOICE / "bnc_selected.jsonl"
THRESHOLD = 0.2
MODELS = {"haiku": vf.PLAIN_MODEL, "sonnet": vf.PLAIN_FALLBACK_MODEL}
JEV_WORKERS = 8


def row_id(row: dict[str, Any]) -> str:
    """Stable id for a row, independent of its position in the file."""
    key = f"{row['speaker_id']}|{row['conversation_id']}|{row['turns']}|{row['text']}"
    return "b" + hashlib.sha256(key.encode()).hexdigest()[:20]


def load_rows() -> dict[str, dict[str, Any]]:
    rows = [json.loads(line) for line in ROWS.open(encoding="utf-8")]
    out = {row_id(r): r for r in rows}
    assert len(out) == len(rows), "row ids collide"
    return out


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.open(encoding="utf-8")] if path.exists() else []


LENGTH_GUARD = 0.5  # a plain line under half the original's words has lost content (spec)


def failed(rec: dict[str, Any]) -> bool:
    return rec.get("bland") is None or min(rec["all_points_kept"], rec["nothing_added"]) < THRESHOLD


LONG_GUARD = 1.15  # a plain line well over the original's length has added content (checker)
_BRACKET = re.compile(r"\[[^\]]+\]")


def too_short(bland: str, text: str) -> bool:
    return len(bland.split()) < LENGTH_GUARD * len(text.split())


def rejected(bland: str, text: str) -> str | None:
    """Why a plain line that passed Jev is still unusable, or None. Checks Jev missed
    (checker, 2 Dec 2026): a bracketed token the original lacks is an invented placeholder or
    marker; far longer than the original means content was added."""
    if too_short(bland, text):
        return "length guard"
    if len(bland.split()) > LONG_GUARD * len(text.split()):
        return "longer than original"
    if set(_BRACKET.findall(bland)) - set(_BRACKET.findall(text)):
        return "invented placeholder or marker"
    return None


# The corpus's own sound markers (scripts/build_voice_bnc.py VOCAL). Only these are stripped;
# any other bracketed token in a plain line is left for `rejected` to catch as invented.
SOUND_MARKERS = set(bnc.VOCAL.values())


def clean_plain(bland: str) -> str:
    """The plain line on one line, with the corpus's sound markers ([laughs], [sighs]...)
    removed: they belong to how it was said (rich, 3 Dec 2026). Placeholders, and any token the
    model invented, are left as they are."""
    kept = _BRACKET.sub(lambda m: " " if m.group(0) in SOUND_MARKERS else m.group(0), bland)
    return " ".join(kept.split())


def submit(which: str) -> None:
    rows = load_rows()
    if which == "haiku":
        ids = list(rows)
    else:
        checked = read_jsonl(STATE / "checked_haiku.jsonl")
        ids = [r["id"] for r in checked if failed(r)]
    state = STATE / f"batch_{which}.json"
    if state.exists():
        sys.exit(f"{state} exists: batch already submitted ({json.loads(state.read_text())['id']})")
    client = anthropic.Anthropic()
    reqs = [{"custom_id": i, "params": vb.request_params(rows[i], MODELS[which])} for i in ids]
    batch = client.messages.batches.create(requests=cast(Any, reqs))
    STATE.mkdir(parents=True, exist_ok=True)
    state.write_text(json.dumps({"id": batch.id, "n": len(reqs), "submitted": time.time()}))
    print(f"submitted {which}: {len(reqs):,} requests, batch {batch.id}")


def collect(which: str) -> None:
    client = anthropic.Anthropic()
    bid = json.loads((STATE / f"batch_{which}.json").read_text())["id"]
    batch = client.messages.batches.retrieve(bid)
    if batch.processing_status != "ended":
        sys.exit(f"batch {bid}: {batch.processing_status}, counts {batch.request_counts}")
    out, kinds, tin, tout = [], {"ok": 0, "no tool call": 0, "errored": 0}, 0, 0
    for res in client.messages.batches.results(bid):
        rec: dict[str, Any] = {"id": res.custom_id, "model": MODELS[which], "bland": None}
        if res.result.type == "succeeded":
            parsed = vb.parse(res.result.message)
            if parsed:
                rec.update(parsed)
                tin += parsed["in_tokens"]
                tout += parsed["out_tokens"]
                kinds["ok"] += 1
            else:
                kinds["no tool call"] += 1
        else:
            rec["error"] = res.result.type
            kinds["errored"] += 1
        out.append(rec)
    with (STATE / f"raw_{which}.jsonl").open("w", encoding="utf-8") as fh:
        for r in out:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    pin, pout = vb.PRICES[MODELS[which]]
    print(
        f"collected {which}: {kinds}; tokens in {tin:,} out {tout:,}; "
        f"batch cost about ${(tin * pin + tout * pout) / 2:.2f}"
    )


def check(which: str) -> None:
    rows = load_rows()
    raw = read_jsonl(STATE / f"raw_{which}.jsonl")
    path = STATE / f"checked_{which}.jsonl"
    done = {r["id"] for r in read_jsonl(path)}
    todo = [r for r in raw if r["id"] not in done]
    cli = jev.client("bnc2014")

    def one(rec: dict[str, Any]) -> dict[str, Any]:
        if rec["bland"] is None:
            return {**rec, "all_points_kept": 0.0, "nothing_added": 0.0}
        row = rows[rec["id"]]
        conv = "\n".join(vf.relabel_speakers(row["prior"]))
        kept, added = jev.plain_meaning_check(cli, conv, row["text"], rec["bland"])
        return {**rec, "all_points_kept": kept, "nothing_added": added}

    with path.open("a", encoding="utf-8") as fh, ThreadPoolExecutor(JEV_WORKERS) as pool:
        futures = [pool.submit(one, r) for r in todo]
        for n, f in enumerate(as_completed(futures), 1):
            fh.write(json.dumps(f.result(), ensure_ascii=False) + "\n")
            fh.flush()
            if n % 500 == 0:
                print(f"checked {n:,}/{len(todo):,}", flush=True)
    recs = read_jsonl(path)
    nf = sum(failed(r) for r in recs)
    print(f"checked {which}: {len(recs):,} pairs, {nf:,} fail ({100 * nf / len(recs):.1f}%)")


def merge() -> None:
    rows = load_rows()
    best: dict[str, dict[str, Any]] = {}
    topics: dict[str, str] = {}  # the written topic, kept even when the plain line is not
    for which in ("haiku", "sonnet"):
        for rec in read_jsonl(STATE / f"checked_{which}.jsonl"):
            if rec.get("topic") and rec["id"] not in topics:
                topics[rec["id"]] = rec["topic"]
            if not failed(rec):
                best[rec["id"]] = rec
    out_path = VOICE / "bnc_blanded.jsonl"
    counts = {"haiku": 0, "sonnet": 0, "none": 0}
    with out_path.open("w", encoding="utf-8") as fh:
        for i, base in rows.items():
            got = best.get(i)
            row = base
            why = rejected(clean_plain(got["bland"]), base["text"]) if got else None
            if why:
                got = None
                counts[why] = counts.get(why, 0) + 1
            setting = row["context"].split(";")[0]
            topic = got["topic"] if got and got.get("topic") else topics.get(i)
            context = f"{setting}; {topic}" if topic else setting
            if got:
                row = {
                    **row,
                    "bland": clean_plain(got["bland"]),
                    "topic": topic,
                    "context": context,
                    "bland_model": got["model"],
                    "all_points_kept": got["all_points_kept"],
                    "nothing_added": got["nothing_added"],
                }
                counts["haiku" if got["model"] == vf.PLAIN_MODEL else "sonnet"] += 1
            else:
                row = {
                    **base,
                    "bland": None,
                    "bland_model": None,
                    "topic": topic,
                    "context": context,
                }
                counts["none"] += 1
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"merged {len(rows):,} rows: bland from {counts}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["submit", "collect", "check", "merge"])
    ap.add_argument("which", nargs="?", choices=list(MODELS))
    a = ap.parse_args()
    if a.stage == "merge":
        merge()
    else:
        {"submit": submit, "collect": collect, "check": check}[a.stage](a.which)


if __name__ == "__main__":
    main()
