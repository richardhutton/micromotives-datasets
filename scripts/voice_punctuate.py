"""Punctuate the BNC voice targets and cut off an unfinished last sentence (voice-v7, rich,
10 Dec 2026).

BNC2014 is transcribed with question marks and nothing else, so every BNC target was one
unbroken stream of words while its frontier version was punctuated: the voice model learned to
turn sentences into a stream. And about a fifth of targets stopped part-way through a sentence
(a turn broken off by an interruption or a long pause), which the frontier version copied: the
model learned to trail off. Haiku adds punctuation and capitals and names the unfinished last
sentence; code then checks that not one word changed and cuts the unfinished sentence off.
Words are never changed (CLAUDE.md: typography may be normalised, words never are).

Stages, each resumable; state in data/processed/voice/punct/ (gitignored):

    source ~/.bash_profile && uv run scripts/voice_punctuate.py cost
    source ~/.bash_profile && uv run scripts/voice_punctuate.py submit
    source ~/.bash_profile && uv run scripts/voice_punctuate.py collect
    uv run scripts/voice_punctuate.py apply          # checks; writes bnc_trim.jsonl
    source ~/.bash_profile && uv run scripts/voice_punctuate.py submit --retry   # failures, once
    source ~/.bash_profile && uv run scripts/voice_punctuate.py collect --retry
    uv run scripts/voice_punctuate.py apply
    # new frontier versions for the cut rows, the usual way:
    source ~/.bash_profile && uv run scripts/voice_bland_batch.py submit haiku --set trim
    ... collect / check / submit sonnet / collect / check, then merge --set trim
    uv run scripts/voice_punctuate.py final          # writes the *_v7.jsonl row files

`final` writes bnc_blanded_v7.jsonl and extra_blanded_v7.jsonl: every BNC row that had a
frontier version, with `text` punctuated (and cut where its last sentence was unfinished) and
`text_raw` the transcript as it was. A cut row takes the frontier version written from its cut
text, or none if that failed the checks. A row whose punctuation failed twice, or with under
MIN_WORDS words left after the cut, gets no frontier version and so no example. BES rows pass
through unchanged: people typed them, punctuation and all.
"""

from __future__ import annotations

import argparse
import difflib
import json
import random
import re
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any, cast

import anthropic

sys.path.insert(0, str(Path(__file__).resolve().parent))
import voice_bland as vb
import voice_bland_batch as vbb
from micromotives_datasets import voice_format as vf

VOICE = Path(__file__).resolve().parents[1] / "data" / "processed" / "voice"
STATE = VOICE / "punct"
INPUTS = {"bnc": VOICE / "bnc_blanded.jsonl", "extra": VOICE / "extra_blanded.jsonl"}
TRIM_ROWS = VOICE / "bnc_trim.jsonl"
TRIM_BLANDED = VOICE / "trim_blanded.jsonl"
MODEL = vf.FRONTIER_MODEL
MIN_WORDS = 10  # the shortest BNC piece (scripts/voice_short_rows.py)

SYSTEM_PROMPT = "\n".join(
    [
        "Add punctuation and capital letters to this transcript of one person's speech, so"
        " it reads as sentences.",
        "",
        "- Keep every word exactly as it is and in the same order, including fillers (erm,"
        " er, mm), repeated words, false starts, cut-off words, slang and dialect. Add no"
        " word, drop no word, change no spelling.",
        "- Use only full stops, commas, question marks, exclamation marks and capital"
        " letters. No dashes, ellipses, quotation marks, colons or semicolons.",
        "- Keep bracketed tokens such as [name], [place] and [laughs] exactly as written,"
        " in lower case.",
        "- The transcript may stop part-way through a sentence, because the recording of"
        " this stretch ends there. If the last sentence is unfinished, copy that whole"
        " sentence, from its first word, into unfinished_end. If the last sentence is"
        " complete, give an empty string. A short reply such as yes, thanks or a name is"
        " complete.",
    ]
)

TOOL = {
    "name": "punctuated",
    "description": "Return the transcript with punctuation added, and its unfinished end.",
    "input_schema": {
        "type": "object",
        "properties": {
            "punctuated": {"type": "string", "description": "The same words, punctuated."},
            "unfinished_end": {
                "type": "string",
                "description": "The unfinished last sentence, from its first word, or ''.",
            },
        },
        "required": ["punctuated", "unfinished_end"],
    },
}


def request_params(text: str) -> dict[str, Any]:
    return {
        "model": MODEL,
        "max_tokens": 2000,
        "system": SYSTEM_PROMPT,
        "tools": [TOOL],
        "messages": [{"role": "user", "content": text}],
        "thinking": {"type": "disabled"},
        "tool_choice": {"type": "tool", "name": TOOL["name"]},
    }


# --------------------------------------------------------------------------
# the checks: words unchanged, the cut a real ending at a sentence end
# --------------------------------------------------------------------------

# Letters of any alphabet count, so an accented word (cafe with its accent, Pokemon, a
# Turkish word) is one word and is checked whole; [a-z] once cut the accented letters out of
# 127 targets while the word check, blind to them on both sides, passed (checker, 10 Dec).
_TOKEN = re.compile(r"\[[^\]]*\]|[^\W_]+(?:'[^\W_]+)*")
ADDED_OK = set(".,?!")


_NORM = str.maketrans("\u2019\u2018-", "'' ")


def _norm(t: str) -> str:
    """Lower case, curly apostrophes straight, dashes as spaces; one character for one, so
    positions in the result are positions in `t`."""
    return t.lower().translate(_NORM)


def tokens(t: str) -> list[re.Match[str]]:
    return list(_TOKEN.finditer(_norm(t)))


def words(t: str) -> list[str]:
    return [m.group(0) for m in tokens(t)]


def _marks(t: str) -> set[str]:
    return {c for c in t if not c.isalnum() and not c.isspace()}


def punct_problem(raw: str, punct: str) -> str | None:
    """Why a punctuated text is not the raw text with punctuation added, or None."""
    if words(punct) != words(raw):
        return "words changed"
    if re.findall(r"\[[^\]]*\]", punct) != re.findall(r"\[[^\]]*\]", raw):
        return "bracketed token changed"
    extra = _marks(punct.replace("’", "'")) - _marks(raw) - ADDED_OK
    if extra:
        return "new marks: " + "".join(sorted(extra))
    return None


def one_mark(gap: str) -> str:
    """A run of sentence marks ("?.", ",.") as the one that ends the most: ? or !, then the
    full stop, then the comma."""

    def pick(m: re.Match[str]) -> str:
        return next(c for c in "?!.," if c in m.group(0))

    return re.sub(r"[.,?!](?:\s*[.,?!])+", pick, gap)


MAX_RUN = 50  # words without a mark: a stretch Haiku did not really punctuate


def longest_run(text: str) -> int:
    """The most words in a row with no . , ? ! after any of them."""
    best = run = 0
    pt = tokens(text)
    for j, t in enumerate(pt):
        stop = pt[j + 1].start() if j + 1 < len(pt) else len(text)
        run = 0 if any(c in ".,?!" for c in text[t.end() : stop]) else run + 1
        best = max(best, run)
    return best


MAX_CHANGED = 3  # words Haiku may have altered before its answer is refused outright


def rebuild(raw: str, punct: str) -> tuple[str, list[int]] | None:
    """The transcript's own words with Haiku's punctuation and capitals, and for each of
    Haiku's words the index of the transcript word it stands at; None if more than MAX_CHANGED
    words differ. Haiku sometimes corrects a word (its -> it's) or adds one; the rebuilt text
    keeps the transcript's word there, so its words are the transcript's by construction.
    Marks Haiku used that are neither allowed nor in the transcript are dropped."""
    rt, pt = tokens(raw), tokens(punct)
    rw, pw = [m.group(0) for m in rt], [m.group(0) for m in pt]
    ops = difflib.SequenceMatcher(None, rw, pw, autojunk=False).get_opcodes()
    if sum(max(i2 - i1, j2 - j1) for op, i1, i2, j1, j2 in ops if op != "equal") > MAX_CHANGED:
        return None
    allowed = ADDED_OK | _marks(raw)

    def after(j: int) -> str:
        """What Haiku put after its word j: the allowed marks, and a space unless the next
        word is joined on (one-off, [name]'s)."""
        stop = pt[j + 1].start() if j + 1 < len(pt) else len(punct)
        gap = punct[pt[j].end() : stop]
        # Spacing as Haiku left it, so "[name] 's" stays as the transcript has it; a gap that
        # held only dropped marks becomes a space.
        return one_mark("".join(c for c in gap if c in allowed or c.isspace())) or " "

    out: list[str] = []
    at: list[int] = []
    for op, i1, i2, j1, j2 in ops:
        if op == "equal":
            for o in range(i2 - i1):
                j = j1 + o
                out.append(punct[pt[j].start() : pt[j].end()] + after(j))
        else:
            for i in range(i1, i2):
                last = i == i2 - 1 and j2 > j1
                out.append(raw[rt[i].start() : rt[i].end()] + (after(j2 - 1) if last else " "))
        # Haiku's word j stands at transcript word i: matched words one for one; inside a
        # changed stretch, the stretch's first transcript word (so a cut there takes it all).
        at += [i1 + o if op == "equal" else min(i1, len(rw) - 1) for o in range(j2 - j1)]
    return " ".join("".join(out).split()), at


def cut(raw: str, punct: str, start: int) -> tuple[str, str] | str:
    """The punctuated and raw texts (the same words) with the unfinished last sentence, whose
    first word is word `start`, removed, or why not. Where Haiku's unfinished part starts
    mid-sentence, the cut goes back to the sentence end before it, so the whole unfinished
    sentence goes; at least MIN_WORDS words must be left."""
    pt, rt = tokens(punct), tokens(raw)
    before = punct[: pt[start].start()]
    idx = max(before.rfind(c) for c in ".?!")
    m = sum(1 for t in pt if t.start() < idx) if idx >= 0 else 0
    if m < MIN_WORDS:
        return "too short after cut"
    return punct[: idx + 1], raw[: rt[m].start()].rstrip()


def end_start(punct: str, end: str) -> int | None:
    """The index of the first word of `end` in Haiku's text, if `end` is its last words."""
    pw, ew = words(punct), words(end)
    k = len(ew)
    return len(pw) - k if 0 < k <= len(pw) and pw[len(pw) - k :] == ew else None


# --------------------------------------------------------------------------
# stages
# --------------------------------------------------------------------------


def load_rows() -> dict[str, dict[str, Any]]:
    """Every BNC row that has a frontier version (only those make examples), by row id."""
    out: dict[str, dict[str, Any]] = {}
    for path in INPUTS.values():
        for r in vbb.read_jsonl(path):
            if r["source"] == "bnc" and r.get("bland"):
                out[vbb.row_id(r)] = r
    return out


def _results() -> dict[str, dict[str, Any]]:
    """The latest answer per row: a retry replaces the first answer."""
    got: dict[str, dict[str, Any]] = {}
    for name in ("raw.jsonl", "raw_retry.jsonl"):
        for r in vbb.read_jsonl(STATE / name):
            got[r["id"]] = r
    return got


def cost() -> None:
    rows = load_rows()
    ids = list(rows)
    client = anthropic.Anthropic()
    sample = random.Random(1).sample(ids, min(200, len(ids)))

    def count(i: str) -> int:
        p = request_params(rows[i]["text"])
        keep = ("model", "system", "tools", "messages", "thinking", "tool_choice")
        res = client.messages.count_tokens(**{k: v for k, v in p.items() if k in keep})
        return int(res.input_tokens)

    with ThreadPoolExecutor(4) as pool:
        counted = list(pool.map(count, sample))
    tin = sum(counted) / len(sample) * len(ids)
    # Output: the same words again plus marks and the tool wrapper. Text tokens counted as
    # input tokens minus the fixed part (the shortest sample's overhead is an upper bound).
    fixed = min(c - len(rows[i]["text"].split()) for c, i in zip(counted, sample, strict=True))
    tout = sum(counted) / len(sample) * len(ids) - fixed * len(ids)
    tout = tout * 1.4 + 40 * len(ids)  # marks, capitals, the end, the tool call
    pin, pout = vb.PRICES[MODEL]
    print(
        f"{len(ids):,} rows: about {tin:,.0f} input, {tout:,.0f} output tokens; "
        f"batch cost about ${(tin * pin + tout * pout) / 2:.2f}"
    )


def submit(retry: bool) -> None:
    rows = load_rows()
    name = "batch_retry.json" if retry else "batch.json"
    state = STATE / name
    if state.exists():
        sys.exit(f"{state} exists: already submitted ({json.loads(state.read_text())['id']})")
    if retry:
        checked = {r["id"]: r for r in vbb.read_jsonl(STATE / "checked.jsonl")}
        ids = [i for i, r in checked.items() if r["status"] == "failed"]
    else:
        ids = list(rows)
    reqs = [{"custom_id": i, "params": request_params(rows[i]["text"])} for i in ids]
    batch = anthropic.Anthropic().messages.batches.create(requests=cast(Any, reqs))
    STATE.mkdir(parents=True, exist_ok=True)
    state.write_text(json.dumps({"id": batch.id, "n": len(reqs), "submitted": time.time()}))
    print(f"submitted {len(reqs):,} requests, batch {batch.id}")


def collect(retry: bool) -> None:
    client = anthropic.Anthropic()
    bid = json.loads((STATE / ("batch_retry.json" if retry else "batch.json")).read_text())["id"]
    batch = client.messages.batches.retrieve(bid)
    if batch.processing_status != "ended":
        sys.exit(f"batch {bid}: {batch.processing_status}, counts {batch.request_counts}")
    out, kinds, tin, tout = [], Counter[str](), 0, 0
    for res in client.messages.batches.results(bid):
        rec: dict[str, Any] = {"id": res.custom_id, "punctuated": None, "unfinished_end": None}
        if res.result.type == "succeeded":
            msg = res.result.message
            got = next((b.input for b in msg.content if b.type == "tool_use"), None)
            tin += msg.usage.input_tokens
            tout += msg.usage.output_tokens
            if isinstance(got, dict) and got.get("punctuated"):
                rec["punctuated"] = got["punctuated"]
                rec["unfinished_end"] = got.get("unfinished_end") or ""
                kinds["ok"] += 1
            else:
                kinds["no tool call"] += 1
        else:
            rec["error"] = res.result.type
            kinds["errored"] += 1
        out.append(rec)
    path = STATE / ("raw_retry.jsonl" if retry else "raw.jsonl")
    with path.open("w", encoding="utf-8") as fh:
        for r in out:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    pin, pout = vb.PRICES[MODEL]
    print(
        f"collected: {dict(kinds)}; tokens in {tin:,} out {tout:,}; "
        f"batch cost about ${(tin * pin + tout * pout) / 2:.2f}"
    )


def judge(row: dict[str, Any], rec: dict[str, Any] | None) -> dict[str, Any]:
    """One row's outcome: ok (punctuated, complete), cut (punctuated, last sentence removed),
    short (nothing usable left after the cut) or failed."""
    raw = row["text"]
    if not rec or not rec.get("punctuated"):
        return {"status": "failed", "why": "no answer"}
    punct = " ".join(rec["punctuated"].replace("\u2019", "'").split())
    fixed = rebuild(raw, punct)
    if fixed is None:
        return {"status": "failed", "why": "words changed"}
    text, at = fixed
    why = punct_problem(raw, text)
    if why:
        return {"status": "failed", "why": why}
    if longest_run(text) >= MAX_RUN:
        return {"status": "failed", "why": "long unpunctuated run"}
    if not any(c in text for c in ".,!"):
        # Capitals and question marks only: still a stream (1% of the first batch, mostly
        # long runs of backchannel). No example rather than an unpunctuated target.
        return {"status": "failed", "why": "not punctuated"}
    end = (rec.get("unfinished_end") or "").strip()
    if not words(end):
        return {"status": "ok", "text": text}
    if punct.endswith((".", "?", "!")):
        # Haiku closed the last sentence itself: in the pilot every such "unfinished" end
        # was a complete sentence ("What do you want?"), so it stays.
        return {"status": "ok", "text": text}
    start = end_start(punct, end)
    if start is None:
        return {"status": "failed", "why": "end is not the last words"}
    got = cut(raw, text, at[start])
    if got == "too short after cut":
        return {"status": "short", "why": got}
    if isinstance(got, str):
        return {"status": "failed", "why": got}
    if not any(c in got[0] for c in ".,!") or longest_run(got[0]) >= MAX_RUN:
        return {"status": "failed", "why": "not punctuated"}
    return {"status": "cut", "text": got[0], "text_raw": got[1]}


def apply() -> None:
    rows = load_rows()
    got = _results()
    counts: Counter[str] = Counter()
    STATE.mkdir(parents=True, exist_ok=True)
    with (
        (STATE / "checked.jsonl").open("w", encoding="utf-8") as fh,
        TRIM_ROWS.open("w", encoding="utf-8") as trim,
    ):
        for i, row in rows.items():
            out = {"id": i, **judge(row, got.get(i))}
            counts[out["status"]] += 1
            if out.get("why"):
                counts[f"{out['status']}: {out['why'].split(':')[0]}"] += 1
            fh.write(json.dumps(out, ensure_ascii=False) + "\n")
            if out["status"] == "cut":
                # The cut raw text goes to the frontier-version batch, as every row's raw
                # text did; its own fields are reset so nothing of the old version remains.
                base = {
                    k: v
                    for k, v in row.items()
                    if k not in ("bland", "bland_model", "all_points_kept", "nothing_added")
                }
                base["context"] = base["context"].split(";")[0]
                trim.write(
                    json.dumps(
                        {**base, "text": out["text_raw"], "bland": None, "orig_id": i},
                        ensure_ascii=False,
                    )
                    + "\n"
                )
    print(f"{len(rows):,} rows: " + ", ".join(f"{k} {v:,}" for k, v in sorted(counts.items())))


# Rows the checker found with a frontier version that brings back words from the cut-off tail
# ("it hasn't flooded since": "flooded since" exists only in the removed part; 10 Dec 2026).
LEAKED = {("S8RU", "897-919")}  # (conversation_id, turns)


def rewritten(bland: str) -> bool:
    """A frontier version that was really written: it has a full stop, exclamation mark or
    comma. One with only question marks and no capitals was the transcript passed back
    (SN59 83-99: "...worst enemies can you? it's rubbish"; checker, 10 Dec)."""
    return any(c in bland for c in ".!,")


def cut_bland_ok(row: dict[str, Any], new: dict[str, Any], cut_raw: str) -> bool:
    """A cut row's new frontier version is usable: written from exactly this cut text,
    punctuated (an unpunctuated one was never rewritten), and not on the leaked list."""
    return (
        bool(new.get("bland"))
        and new["text"] == cut_raw
        and rewritten(new["bland"])
        and (row["conversation_id"], row["turns"]) not in LEAKED
    )


def final() -> None:
    checked = {r["id"]: r for r in vbb.read_jsonl(STATE / "checked.jsonl")}
    redone = {r["orig_id"]: r for r in vbb.read_jsonl(TRIM_BLANDED)}
    counts: Counter[str] = Counter()
    for path in INPUTS.values():
        dest = path.with_name(path.stem + "_v7.jsonl")
        with dest.open("w", encoding="utf-8") as fh:
            for row in vbb.read_jsonl(path):
                if row["source"] == "bnc" and row.get("bland"):
                    c = checked[vbb.row_id(row)]
                    row = {**row, "text_raw": row["text"], "punct_status": c["status"]}
                    if c["status"] == "ok":
                        row["text"] = c["text"]
                        if not rewritten(row["bland"]):
                            row["bland"] = None
                    elif c["status"] == "cut":
                        new = redone.get(c["id"], {})
                        row.update(
                            text=c["text"],
                            bland=new["bland"] if cut_bland_ok(row, new, c["text_raw"]) else None,
                            bland_model=new.get("bland_model"),
                            all_points_kept=new.get("all_points_kept"),
                            nothing_added=new.get("nothing_added"),
                            topic=new.get("topic"),
                            context=new.get("context", row["context"]),
                        )
                    else:
                        row["bland"] = None  # no example: never an unpunctuated target
                    counts[f"{c['status']}{'' if row['bland'] else ' (no example)'}"] += 1
                fh.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(f"wrote {dest.name}")
    print(", ".join(f"{k} {v:,}" for k, v in sorted(counts.items())))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["cost", "submit", "collect", "apply", "final"])
    ap.add_argument("--retry", action="store_true")
    a = ap.parse_args()
    if a.stage == "cost":
        cost()
    elif a.stage == "submit":
        submit(a.retry)
    elif a.stage == "collect":
        collect(a.retry)
    elif a.stage == "apply":
        apply()
    else:
        final()


if __name__ == "__main__":
    main()
