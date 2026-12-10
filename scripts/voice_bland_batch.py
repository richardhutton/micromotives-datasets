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
import difflib
import hashlib
import json
import random
import re
import sys
import time
from collections import Counter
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
ROWS = [VOICE / "bnc_selected.jsonl"]
OUT = VOICE / "bnc_blanded.jsonl"
# --set extra (voice-v6, rich, 7 Dec 2026): the BNC short pieces and eval_full rows
# (scripts/voice_short_rows.py) and the BES answers (scripts/voice_bes_rows.py), through the
# same stages with their own state, as one batch.
SETS = {
    "main": (VOICE / "bland", [VOICE / "bnc_selected.jsonl"], VOICE / "bnc_blanded.jsonl"),
    "extra": (
        VOICE / "bland_extra",
        [VOICE / "bnc_extra.jsonl", VOICE / "bes_extra.jsonl"],
        VOICE / "extra_blanded.jsonl",
    ),
    # --set trim (voice-v7, rich, 10 Dec 2026): the BNC rows whose unfinished last sentence
    # scripts/voice_punctuate.py cut off, written afresh from the cut text.
    "trim": (VOICE / "bland_trim", [VOICE / "bnc_trim.jsonl"], VOICE / "trim_blanded.jsonl"),
}
THRESHOLD = 0.2
MODELS = {
    "haiku": vf.FRONTIER_MODEL,
    "sonnet": vf.FRONTIER_FALLBACK_MODEL,  # redo of Haiku's failures (2 Dec)
    "gemini": "gemini-3.8-flash",  # tried 3 Dec, dropped: slipped in 7 of 20 against Haiku's 2
    "sonnet_mix": vf.FRONTIER_FALLBACK_MODEL,
    "opus": "claude-opus-5-5",
    "sonnet_mix2": vf.FRONTIER_FALLBACK_MODEL,
}
# Which model writes each row's bland text (rich, 3 Dec 2026): several writers, so the voice
# model copes with plain input from any of them. Fixed per row by its id.
# Haiku only (rich, 3 Dec 2026). A mix of writers was tried for variety: Gemini 3.8 Flash
# slipped in 7 of 20 hand-read bland texts and Sonnet in 4-6, against Haiku's 1-2; stronger
# models interpret and fill gaps, which restyle must not learn. Faithful input wins over
# variety. The Opus and Sonnet mix batches were cancelled before any request completed.
MIX = (("haiku", 100),)


def assigned(row_key: str) -> str:
    h = int(hashlib.sha256(f"mix:{row_key}".encode()).hexdigest(), 16) % 100
    for name, share in MIX:
        if h < share:
            return name
        h -= share
    return MIX[-1][0]


JEV_WORKERS = 8


def row_id(row: dict[str, Any]) -> str:
    """Stable id for a row, independent of its position in the file."""
    key = f"{row['speaker_id']}|{row['conversation_id']}|{row['turns']}|{row['text']}"
    if row.get("source") == "bes":
        # One respondent can write the same words to two questions; BNC ids are unchanged.
        key += f"|{row['wave']}|{row['context']}"
    return "b" + hashlib.sha256(key.encode()).hexdigest()[:20]


def load_rows() -> dict[str, dict[str, Any]]:
    rows = [json.loads(line) for path in ROWS for line in path.open(encoding="utf-8")]
    out = {row_id(r): r for r in rows}
    assert len(out) == len(rows), "row ids collide"
    return out


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.open(encoding="utf-8")] if path.exists() else []


LENGTH_GUARD = 0.5  # a plain line under half the original's words has lost content (spec)


def failed(rec: dict[str, Any]) -> bool:
    return rec.get("bland") is None or min(rec["all_points_kept"], rec["nothing_added"]) < THRESHOLD


LONG_GUARD = 1.15  # a plain line well over the original's length has added content (checker)
# BES answers are short and often not sentences ("against brexit"), so a faithful frontier
# version is relatively longer. Provisional: set from the length ratios of the BES batch
# before merge (voice-v6, rich, 7 Dec 2026).
BES_LONG_GUARD = 2.0
_BRACKET = re.compile(r"\[[^\]]+\]")


def too_short(bland: str, text: str) -> bool:
    return len(bland.split()) < LENGTH_GUARD * len(text.split())


# Local word check (rich, 3 Dec 2026: a free checker run here, not through a paid API).
# Calibrated by breaking 1,500 accepted plain lines on purpose: NOVEL_MAX catches 93% of an
# added sentence and COVERAGE_MIN half of a deleted longest sentence; together they also flag
# about 6% of good lines (mostly fair rewrites such as "fags" to "cigarettes"), accepted.
NOVEL_MAX = 4
COVERAGE_MIN = 0.7
_COMMON_WORDS = (
    "a an the and or but so if then than that this these those it its is are was were be been "
    "being am i me my mine we us our you your he him his she her they them their there here "
    "what which who whom whose when where why how not no yes do does did done have has had "
    "having will would shall should can could may might must to of in on at by for with about "
    "as from into over under up down out off very just also too only really quite because "
    "going want isn don doesn wasn haven aren didn won wouldn couldn shouldn got get said say "
    "says asked thing things something one ones all right know way though thought until "
    "whether since else around lot people good bad came come "
)
# Informal words a faithful rewrite replaces ("cos" -> "because", "mate" -> "friend"): their
# absence from the plain line is not missing content.
_SLANG = "cos coz cause gonna wanna gotta dunno innit ain mate mates lads bloke quid telly loo"
# Formal wording some writers use more than others (Gemini especially: "cannot", "however",
# "regarding"). Style, not content, so not counted as new words (rich, 3 Dec 2026).
_FORMAL = (
    "cannot however regarding someone anyone everyone person such while during completely "
    "simply similar many therefore although perhaps extremely rather somewhat unable able "
    "certain various several additionally particularly"
)
_COMMON = frozenset(_COMMON_WORDS.split()) | frozenset(_SLANG.split()) | frozenset(_FORMAL.split())
_SWAP = {
    "pounds": "quid",
    "children": "kids",
    "child": "kid",
    "mother": "mum",
    "father": "dad",
    "television": "telly",
    "telephone": "phone",
    "telephoned": "phoned",
    "cigarettes": "fags",
    "friend": "mate",
    "friends": "mates",
    "grandmother": "nan",
    "toilet": "loo",
}


def _words(t: str) -> list[str]:
    return re.findall(r"[a-z]+", t.lower())


def _stem(w: str) -> str:
    return re.sub(r"(ing|ed|es|s|ly|er)$", "", w) if len(w) > 4 else w


def _content(t: str) -> list[str]:
    return [w for w in _words(t) if w not in _COMMON and w not in bnc.FILLER and len(w) > 2]


def novel_words(bland: str, text: str, conversation: str = "") -> list[str]:
    """Meaningful words in the plain line found nowhere in what was said or the conversation."""
    have = {_stem(w) for w in _words(f"{text} {conversation}")}
    return [w for w in _content(bland) if _stem(w) not in have and _SWAP.get(w) not in have]


def _misspelling_of(word: str, have: set[str]) -> bool:
    """A written word the frontier version spells properly ("goverment", "imegrants"): close
    in spelling to a word it has. Only for written answers (voice-v6)."""
    return bool(difflib.get_close_matches(word, have, n=1, cutoff=0.8))


def coverage(bland: str, text: str, written: bool = False) -> float:
    """Share of the speaker's meaningful words that the plain line still has. For a written
    answer, a misspelled word whose corrected spelling is there counts as kept."""
    orig = [_stem(w) for w in _content(text)]
    if not orig:
        return 1.0
    have = {_stem(w) for w in _words(bland)}
    return sum(w in have or (written and _misspelling_of(w, have)) for w in orig) / len(orig)


def rejected(bland: str, text: str, conversation: str = "", written: bool = False) -> str | None:
    """Why a plain line that passed Jev is still unusable, or None. Checks Jev missed
    (checker, 2 Dec 2026): a bracketed token the original lacks is an invented placeholder or
    marker; far longer than the original means content was added. The local word check
    (3 Dec) catches added and dropped content by the words themselves."""
    if too_short(bland, text):
        return "length guard"
    if len(bland.split()) > (BES_LONG_GUARD if written else LONG_GUARD) * len(text.split()):
        return "longer than original"
    if set(_BRACKET.findall(bland)) - set(_BRACKET.findall(text)):
        return "invented placeholder or marker"
    if len(novel_words(bland, text, conversation)) >= NOVEL_MAX:
        return "local check: new words"
    if coverage(bland, text, written) < COVERAGE_MIN:
        return "local check: words missing"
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
    elif which in ("sonnet_mix", "sonnet_mix2", "opus"):
        ids = [i for i in rows if assigned(i) == which]
    elif which == "gemini":
        run_direct("gemini", [i for i in rows if assigned(i) == "gemini"], rows)
        return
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


def run_direct(which: str, ids: list[str], rows: dict[str, dict[str, Any]]) -> None:
    """Non-Anthropic models, called directly (no batch), several at once; resumable: rows
    already in raw_<which>.jsonl are skipped. A reply that is not usable JSON is recorded with
    no bland text, so it falls back like any failure."""
    path = STATE / f"raw_{which}.jsonl"
    done = {r["id"] for r in read_jsonl(path)}
    todo = [i for i in ids if i not in done]
    model = MODELS[which]

    def one(i: str) -> dict[str, Any]:
        rec: dict[str, Any] = {"id": i, "model": model, "bland": None}
        try:
            out = vb.bland_other(rows[i], model)
        except Exception as e:
            rec["error"] = type(e).__name__
            return rec
        if out:
            rec.update(out)
        return rec

    STATE.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh, ThreadPoolExecutor(JEV_WORKERS) as pool:
        for n, f in enumerate(as_completed([pool.submit(one, i) for i in todo]), 1):
            fh.write(json.dumps(f.result(), ensure_ascii=False) + "\n")
            fh.flush()
            if n % 500 == 0:
                print(f"{which}: {n:,}/{len(todo):,}", flush=True)
    recs = read_jsonl(path)
    tin = sum(r.get("in_tokens", 0) for r in recs)
    tout = sum(r.get("out_tokens", 0) for r in recs)
    pin, pout = vb.PRICES[model]
    errs = sum(r["bland"] is None for r in recs)
    print(
        f"{which}: {len(recs):,} rows, {errs} without bland, cost about ${tin * pin + tout * pout:.2f}"
    )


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


def understanding(row: dict[str, Any]) -> str:
    """What the writer was given to understand the words, for Jev and the local word check:
    the earlier conversation for speech; the question and their closed answer for BES."""
    if row.get("source") == "bes":
        answer = f"\nTheir answer to it: {row['answer']}" if row.get("answer") else ""
        return f"Question they were answering: {row['context']}{answer}"
    return "\n".join(vf.relabel_speakers(row["prior"]))


def check(which: str) -> None:
    rows = load_rows()
    raw = read_jsonl(STATE / f"raw_{which}.jsonl")
    path = STATE / f"checked_{which}.jsonl"
    done = {r["id"] for r in read_jsonl(path)}
    todo = [r for r in raw if r["id"] not in done]
    sources = {r.get("source") for r in rows.values()}
    clients = {s: jev.client("bes" if s == "bes" else "bnc2014") for s in sources}

    def one(rec: dict[str, Any]) -> dict[str, Any]:
        if rec["bland"] is None:
            return {**rec, "all_points_kept": 0.0, "nothing_added": 0.0}
        row = rows[rec["id"]]
        cli = clients[row.get("source")]
        kept, added = jev.plain_meaning_check(
            cli, understanding(row), row["text"], rec["bland"], row.get("source") == "bes"
        )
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


# Letters of another script (Chinese, Cyrillic, Arabic...): Haiku wrote two topics half in
# Chinese ("People's活动"). A topic with any is dropped; the context keeps the setting only.
_FOREIGN = re.compile(
    r"[\u0400-\u04ff\u0590-\u06ff\u0e00-\u0e7f\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]"
)


def english_topic(topic: str | None) -> str | None:
    return None if not topic or _FOREIGN.search(topic) else topic


def merge() -> None:
    """Each row takes the bland text from its assigned model (MIX) when that passes Jev and
    every rule; otherwise Haiku's, otherwise the Sonnet redo's; otherwise none (chat only)."""
    rows = load_rows()
    passed: dict[str, dict[str, dict[str, Any]]] = {}
    topics: dict[str, str] = {}  # the written topic, kept even when the plain line is not
    for which in ("haiku", "opus", "sonnet_mix2", "sonnet_mix", "sonnet"):
        for rec in read_jsonl(STATE / f"checked_{which}.jsonl"):
            if rec.get("topic") and rec["id"] not in topics:
                topics[rec["id"]] = rec["topic"]
            if not failed(rec):
                passed.setdefault(rec["id"], {})[which] = rec
    out_path = OUT
    counts: Counter[str] = Counter()
    with out_path.open("w", encoding="utf-8") as fh:
        for i, base in rows.items():
            conv = understanding(base)
            bes = base.get("source") == "bes"
            got, source = None, None
            for which in dict.fromkeys((assigned(i), "haiku", "sonnet")):
                cand = passed.get(i, {}).get(which)
                if not cand:
                    continue
                why = rejected(clean_plain(cand["bland"]), base["text"], conv, bes)
                if why:
                    counts[f"rejected ({which}): {why}"] += 1
                    continue
                got, source = cand, which
                break
            if bes:
                topic, context = None, base["context"]  # the question is the context
            else:
                setting = base["context"].split(";")[0]
                topic = english_topic(got["topic"] if got and got.get("topic") else None)
                topic = topic or english_topic(topics.get(i))
                context = f"{setting}; {topic}" if topic else setting
            if got and source:
                row = {
                    **base,
                    "bland": clean_plain(got["bland"]),
                    "topic": topic,
                    "context": context,
                    "bland_model": got["model"],
                    "all_points_kept": got["all_points_kept"],
                    "nothing_added": got["nothing_added"],
                }
                counts[f"bland from {got['model']}"] += 1
                if source != assigned(i):
                    counts[f"fell back ({assigned(i)} -> {source})"] += 1
            else:
                row = {
                    **base,
                    "bland": None,
                    "bland_model": None,
                    "topic": topic,
                    "context": context,
                }
                counts["no bland (chat only)"] += 1
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"merged {len(rows):,} rows:")
    for k, v in sorted(counts.items()):
        print(f"  {k}: {v:,}")


def cost(which: str) -> None:
    """What submitting `which` would cost, before anything is sent: input tokens counted
    exactly by the free token-counting endpoint on a fixed sample of requests and scaled up;
    output tokens from the earlier Haiku batch's tokens per word of speech. Batch price is
    half the list price."""
    rows = load_rows()
    ids = list(rows)
    client = anthropic.Anthropic()
    sample = random.Random(1).sample(ids, min(200, len(ids)))
    model = MODELS[which]

    def count(i: str) -> int:
        params = vb.request_params(rows[i], model)
        keep = ("model", "system", "tools", "messages", "thinking", "tool_choice")
        res = client.messages.count_tokens(**{k: v for k, v in params.items() if k in keep})
        return int(res.input_tokens)

    with ThreadPoolExecutor(4) as pool:
        counted = list(pool.map(count, sample))
    tin = sum(counted) / len(sample) * len(ids)
    prev = read_jsonl(VOICE / "bland" / "raw_haiku.jsonl")
    main_rows = {row_id(r): r for r in read_jsonl(VOICE / "bnc_selected.jsonl")}
    pw = [
        (r["out_tokens"], len(main_rows[r["id"]]["text"].split()))
        for r in prev
        if r.get("out_tokens") and r["id"] in main_rows
    ]
    per_word = sum(t for t, _ in pw) / sum(w for _, w in pw)
    tout = per_word * sum(len(r["text"].split()) for r in rows.values())
    pin, pout = vb.PRICES[model]
    print(
        f"{which} on {len(ids):,} rows: about {tin:,.0f} input and {tout:,.0f} output tokens; "
        f"batch cost about ${(tin * pin + tout * pout) / 2:.2f}"
    )


def main() -> None:
    global STATE, ROWS, OUT
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["submit", "collect", "check", "merge", "cost"])
    ap.add_argument("which", nargs="?", choices=list(MODELS))
    ap.add_argument("--set", choices=list(SETS), default="main")
    a = ap.parse_args()
    STATE, ROWS, OUT = SETS[a.set]
    if a.stage == "merge":
        merge()
    elif a.stage == "cost":
        cost(a.which or "haiku")
    else:
        {"submit": submit, "collect": collect, "check": check}[a.stage](a.which)


if __name__ == "__main__":
    main()
