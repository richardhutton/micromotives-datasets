"""Audit each built recipe's rendered conditions and outcomes against its fielded instrument.

The condition is the one part of a row we write (CLAUDE.md, "The row contract"), and an
error there is invisible to every count. This asks Claude to read a recipe's instrument
beside the distinct condition and outcome texts its build renders, and to list any
wording that is missing from the instrument, contradicts it, or was added by us without
being marked as ours. It flags; a person decides (as with Jev).

What goes on the wire: instrument text (questionnaires, .qsf question wording, survey
printouts) and the rendered condition/outcome texts. Never persona, response or any
respondent-level value: only the `condition` and `outcome` columns are read, de-duplicated.

    uv run python scripts/audit_conditions.py --pilot 10           # synchronous, prints cost
    uv run python scripts/audit_conditions.py --recipes a b c       # chosen recipes
    uv run python scripts/audit_conditions.py --estimate            # tokens/cost, no calls

Results: data/catalog/condition_audit/<recipe>.json (metadata only, tracked).
Phased on rich's instruction (22 Dec 2026): every paid phase waits for his yes.
"""

from __future__ import annotations

import argparse
import json
import random
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
OUT = ROOT / "data" / "catalog" / "condition_audit"
LIST = ROOT / "data" / "catalog" / "experiment_list.json"

MODEL = "claude-sonnet-5-6"  # rich, 22 Dec 2026
# $/1M input, output. Sonnet 5.6 (released 21 Dec 2026) is ASSUMED at Sonnet 5.5's rate until
# confirmed; the Console's usage page is the authority on what a run actually cost.
PRICE = {
    "claude-opus-5-5": (4.0, 20.0),
    "claude-sonnet-5-5": (2.0, 10.0),
    "claude-sonnet-5-6": (2.0, 10.0),
}
INSTRUMENT_EXT = {".qsf", ".pdf", ".docx", ".doc", ".txt", ".rtf", ".md"}
MAX_INSTRUMENT_CHARS = 400_000  # ~100k tokens; larger is reported, never cut silently
MAX_TEXTS = 60  # distinct condition texts sent per recipe; the rest are counted

SYSTEM = """You audit a research dataset built from randomised survey experiments. Each row \
shows a respondent a CONDITION (what they saw) and an OUTCOME (the question asked). The \
dataset's builders wrote these texts from the fielded instrument, word-for-word for what \
respondents saw. Typography may differ (curly quotes, dashes, spacing); words may not.

You are given the instrument text and the distinct condition and outcome texts the build \
produced. Find every place where a rendered text:
- contains words that are not in the instrument and are not plainly framing added by the \
builders (short connective lines such as "You then read:" are allowed; invented stimulus \
content, changed numbers, names, prices or claims are not);
- contradicts the instrument (wrong number, wrong option order or label, wrong arm wording, \
text from one arm shown in another);
- omits instrument text that respondents in that arm saw and that changes meaning;
- cites its own position in a sequence ("Scenario 1", "on the previous page") that cannot \
be right for every row.

These lines are the builders' own and are NOT findings, as long as they are consistent with \
the instrument: the answer instruction that ends every outcome ("Only return an integer from \
1 to 7 where 1 means ... nothing else.", "Only return one of 1, 2 or 3, nothing else."), \
whose range and end labels you may check against the instrument's scale; short framing \
lines such as "You are shown the following:", "You were then asked:", "You then read:", \
"On the same page you were first asked:"; and bracketed notes about presentation such as \
"(the statements were shown in a random order)". Do not report a scale, widget or flow \
detail merely because the instrument file does not show it; report it only if the \
instrument contradicts it.
A condition may carry an "arm:" line, the builders' factors for the group of respondents \
who saw it (e.g. "day1_work: no tasks recorded"). A step the factors say that group did \
not go through is correctly absent from its text; it is not an omission.
Quote exactly. Say where the instrument says otherwise. If the instrument provided does \
not cover a text (e.g. the stimulus was an image), say "not checkable" rather than guess. \
Report nothing when everything matches; do not pad."""

SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["coverage", "findings"],
    "properties": {
        "coverage": {
            "type": "string",
            "description": "One sentence: how much of the rendered text the instrument "
            "let you check.",
        },
        "findings": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["kind", "severity", "rendered_quote", "instrument_says"],
                "properties": {
                    "kind": {
                        "type": "string",
                        "enum": [
                            "added_words",
                            "contradiction",
                            "omission",
                            "position_reference",
                            "not_checkable",
                        ],
                    },
                    "severity": {"type": "string", "enum": ["high", "medium", "low"]},
                    "where": {"type": "string"},
                    "rendered_quote": {"type": "string"},
                    "instrument_says": {"type": "string"},
                },
            },
        },
    },
}


def built_core_recipes() -> list[str]:
    data = json.loads(LIST.read_text())
    rows = next(v for v in data.values() if isinstance(v, list))
    out = []
    for e in rows:
        if e["status"] != "Built":
            continue
        r = e.get("recipe") or e["id"]
        if (ROOT / "recipes" / f"{r}.yaml").exists() and (PROCESSED / f"{r}.parquet").exists():
            out.append(r)
    return sorted(out)


def _to_text(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".qsf":
        return _qsf_text(path)
    if suffix == ".pdf":
        res = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True)
        return res.stdout.decode("utf-8", "replace")
    if suffix in {".docx", ".doc", ".rtf"}:
        res = subprocess.run(
            ["textutil", "-convert", "txt", "-stdout", str(path)], capture_output=True
        )
        return res.stdout.decode("utf-8", "replace")
    return path.read_text(errors="replace")


def _qsf_text(path: Path) -> str:
    """Question text, choices and descriptive blocks of a Qualtrics export, in order."""
    qsf = json.loads(path.read_text(errors="replace"))
    parts = []
    for el in qsf.get("SurveyElements", []):
        if el.get("Element") != "SQ":
            continue
        p = el.get("Payload") or {}
        text = re.sub(r"<[^>]+>", " ", str(p.get("QuestionText", "")))
        choices = p.get("Choices") or {}
        opts = [
            re.sub(r"<[^>]+>", " ", str(c.get("Display", "")))
            for c in (choices.values() if isinstance(choices, dict) else choices)
            if isinstance(c, dict)
        ]
        parts.append(
            f"[{p.get('DataExportTag', '')}] {text}"
            + ("\n  - " + "\n  - ".join(opts) if opts else "")
        )
    return "\n".join(parts)


# File names that mark an instrument, and ones that mark something else (a paper, a
# preregistration, data, analysis code). Measured on the 22 Dec pilot: PZB01G was given
# its Readme, osf_k39th cites no file name at all, researchbox1265's survey PDF sits in a
# subfolder under a long name.
INSTRUMENT_HINT = re.compile(
    r"qsf|questionnaire|survey|material|instrument|stimul|wording|vignette|supplement"
    r"|moesm|appendix|\bsi\b|treatment|script",
    re.I,
)
NOT_INSTRUMENT = re.compile(
    r"readme|codebook|prereg|paper|analysis|replication|sankey|figure|data|results|_pmc"
    r"|methodology|completion report",
    re.I,
)


def _instrument_like(p: Path) -> bool:
    return p.suffix.lower() in INSTRUMENT_EXT and not NOT_INSTRUMENT.search(p.name)


def instrument_files(recipe: str, spec: dict[str, Any], text: str | None = None) -> list[Path]:
    """The instrument files for a recipe, best first, as many as fit MAX_INSTRUMENT_CHARS.

    1. Files the recipe's own text cites (full data/raw paths, or bare file names found
       anywhere under data/raw/<study>), kept when they look like an instrument.
    2. Else files under data/raw/<study> whose names mark an instrument, .qsf first.
    Files are taken whole, best first, until the next would pass the limit; the record
    lists which were sent. Text inside a file is never cut."""
    study = str(spec.get("study_id"))
    folder = RAW / study
    if text is None:
        text = (ROOT / "recipes" / f"{recipe}.yaml").read_text()
    cited: list[Path] = []
    for m in re.finditer(r"data/raw/([^\s'\"(),;]+?\.(?:qsf|pdf|docx|doc|txt|rtf|md))", text, re.I):
        p = ROOT / "data" / "raw" / m.group(1)
        if p.exists() and p not in cited:
            cited.append(p)
    if folder.exists():
        names = {
            n.strip().lower()
            for n in re.findall(r"[\w .()&,\-]+?\.(?:qsf|pdf|docx|doc|txt|rtf)", text, re.I)
        }
        for p in sorted(folder.rglob("*")):
            named = any(p.name.lower() == n or n.endswith(p.name.lower()) for n in names)
            if p.is_file() and named and p not in cited:
                cited.append(p)
    chosen = [p for p in cited if _instrument_like(p)]
    if not chosen and folder.exists():
        pool = [p for p in folder.rglob("*") if p.is_file() and _instrument_like(p)]
        hinted = [p for p in pool if INSTRUMENT_HINT.search(p.name)]
        chosen = sorted(hinted, key=lambda p: (p.suffix.lower() != ".qsf", p.name))
    # One copy per document: MOESM1.docx and its MOESM1.txt extraction are the same text.
    rank = {".qsf": 0, ".docx": 1, ".doc": 2, ".pdf": 3, ".rtf": 4, ".txt": 5, ".md": 6}
    best: dict[tuple[Path, str], Path] = {}
    for p in chosen:
        key = (p.parent, p.stem.lower())
        if key not in best or rank[p.suffix.lower()] < rank[best[key].suffix.lower()]:
            best[key] = p
    chosen = [p for p in chosen if best[(p.parent, p.stem.lower())] == p]
    picked: list[Path] = []
    size = 0
    for p in chosen:
        n = len(_to_text(p))
        if picked and size + n > MAX_INSTRUMENT_CHARS:
            break
        picked.append(p)
        size += n
    return picked


def rendered_texts(recipe: str) -> tuple[list[str], list[str], int]:
    """Distinct condition texts (sampled to MAX_TEXTS, fixed seed) and outcome texts."""
    frame = pd.read_parquet(PROCESSED / f"{recipe}.parquet", columns=["condition", "outcome"])
    conds = sorted(set(frame["condition"]))
    outs = sorted(set(frame["outcome"]))
    total = len(conds)
    if len(conds) > MAX_TEXTS:
        conds = random.Random(3407).sample(conds, MAX_TEXTS)
    return conds, outs, total


def arm_labels(recipe: str) -> dict[str, str]:
    """Condition text -> "arm: k: v; ..." from the rows' factors, where one text has exactly
    one non-empty factor set. Lets the reviewer see why two arms' texts differ (a group that
    skipped a step), which the texts alone cannot show."""
    frame = pd.read_parquet(PROCESSED / f"{recipe}.parquet", columns=["condition", "factors"])
    # Parquet stores a missing factor as None under the shared key set: drop those.
    keys = frame["factors"].map(
        lambda f: json.dumps(
            {k: v for k, v in (f or {}).items() if v is not None}, sort_keys=True, default=str
        )
    )
    sets = pd.DataFrame({"condition": frame["condition"], "f": keys}).drop_duplicates()
    out = {}
    for text, g in sets.groupby("condition"):
        if len(g) == 1 and g["f"].iloc[0] != "{}":
            f = json.loads(g["f"].iloc[0])
            out[str(text)] = "arm: " + "; ".join(f"{k}: {v}" for k, v in f.items())
    return out


def build_request(recipe: str) -> dict[str, Any] | None:
    spec = yaml.safe_load((ROOT / "recipes" / f"{recipe}.yaml").read_text())
    files = instrument_files(recipe, spec)
    if not files:
        return {"recipe": recipe, "skip": "no instrument located"}
    instrument = "\n\n".join(f"=== {f.relative_to(RAW)} ===\n{_to_text(f)}" for f in files)
    if len(instrument) > MAX_INSTRUMENT_CHARS:
        return {"recipe": recipe, "skip": f"instrument too long ({len(instrument):,} chars)"}
    conds, outs, total = rendered_texts(recipe)
    labels = arm_labels(recipe)
    rendered = (
        f"Distinct condition texts: {total} (shown: {len(conds)})\n\n"
        + "\n\n".join(
            f"--- CONDITION {i + 1} ---\n" + (f"{labels[c]}\n" if c in labels else "") + c
            for i, c in enumerate(conds)
        )
        + f"\n\nDistinct outcome texts: {len(outs)}\n\n"
        + "\n\n".join(f"--- OUTCOME {i + 1} ---\n{o}" for i, o in enumerate(outs[:MAX_TEXTS]))
    )
    return {
        "recipe": recipe,
        "files": [str(f.relative_to(ROOT)) for f in files],
        "texts": {"conditions_total": total, "conditions_sent": len(conds), "outcomes": len(outs)},
        "messages": [
            {
                "role": "user",
                "content": f"INSTRUMENT\n\n{instrument}\n\nRENDERED TEXTS (recipe {recipe})\n\n{rendered}",
            }
        ],
    }


def run_one(client: Any, req: dict[str, Any], model: str) -> dict[str, Any]:
    with client.messages.stream(
        model=model,
        max_tokens=32000,
        system=SYSTEM,
        output_config={"effort": "medium", "format": {"type": "json_schema", "schema": SCHEMA}},
        messages=req["messages"],
    ) as stream:
        msg = stream.get_final_message()
    if msg.stop_reason == "refusal":
        return {"error": "refusal"}
    text = next((b.text for b in msg.content if b.type == "text"), "{}")
    pin, pout = PRICE[model]
    cost = msg.usage.input_tokens * pin / 1e6 + msg.usage.output_tokens * pout / 1e6
    return {
        "result": json.loads(text),
        "usage": {"input": msg.usage.input_tokens, "output": msg.usage.output_tokens},
        "cost_usd": round(cost, 4),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pilot", type=int, help="audit N recipes, a fixed-seed spread")
    ap.add_argument("--recipes", nargs="+")
    ap.add_argument("--estimate", action="store_true", help="locate instruments, count, no calls")
    ap.add_argument("--model", default=MODEL, choices=list(PRICE))
    ap.add_argument(
        "--batch-fraction",
        type=float,
        help="Batch API (half price): this share of the not-yet-audited auditable recipes, "
        "drawn per source with a fixed seed so the stats represent the whole set",
    )
    args = ap.parse_args()

    recipes = built_core_recipes()
    if args.recipes:
        recipes = args.recipes
    elif args.pilot:
        recipes = random.Random(3407).sample(recipes, args.pilot)

    if args.batch_fraction:
        run_batch(recipes, args.batch_fraction, args.model)
        return

    reqs = [build_request(r) for r in recipes]
    if args.estimate:
        chars = [len(r["messages"][0]["content"]) for r in reqs if r and "messages" in r]
        skips = [r for r in reqs if r and "skip" in r]
        print(
            f"{len(chars)} auditable, {len(skips)} skipped; ~{sum(chars) / 4 / 1e6:.2f}M input tokens"
        )
        for s in skips:
            print("  skip", s["recipe"], "-", s["skip"])
        return

    import anthropic

    client = anthropic.Anthropic()
    OUT.mkdir(parents=True, exist_ok=True)
    total = 0.0
    for req in reqs:
        if req is None or "skip" in req:
            print(f"{req['recipe']}: SKIP {req['skip']}")
            (OUT / f"{req['recipe']}.json").write_text(json.dumps(req, indent=1) + "\n")
            continue
        got = run_one(client, req, args.model)
        total += got.get("cost_usd", 0.0)
        record = {k: v for k, v in req.items() if k != "messages"} | {"model": args.model} | got
        (OUT / f"{req['recipe']}.json").write_text(
            json.dumps(record, indent=1, ensure_ascii=False) + "\n"
        )
        n = len(got.get("result", {}).get("findings", []))
        print(f"{req['recipe']}: {n} findings, ${got.get('cost_usd', 0):.3f}, {got.get('usage')}")
    print(f"TOTAL ${total:.2f} for {len(reqs)} recipes")


def run_batch(recipes: list[str], fraction: float, model: str) -> None:
    """Submit a stratified share of the auditable, not-yet-audited recipes as one batch,
    wait for it, and write each result like run_one does (cost at half the list price)."""
    import time
    from collections import defaultdict

    import anthropic

    done = {p.stem for p in OUT.glob("*.json") if "result" in json.loads(p.read_text())}
    by_source: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in recipes:
        if r in done:
            continue
        req = build_request(r)
        if req is None or "skip" in req:
            continue
        spec = yaml.safe_load((ROOT / "recipes" / f"{r}.yaml").read_text())
        by_source[str(spec.get("source"))].append(req)
    rng = random.Random(3407)
    chosen: list[dict[str, Any]] = []
    for source in sorted(by_source):
        pool = by_source[source]
        k = max(1, round(len(pool) * fraction))
        chosen += rng.sample(pool, k)
    est = sum(len(r["messages"][0]["content"]) for r in chosen) / 4 / 1e6
    print(f"submitting {len(chosen)} recipes, ~{est:.2f}M input tokens", flush=True)

    client = anthropic.Anthropic()
    batch = client.messages.batches.create(
        requests=[
            {
                "custom_id": r["recipe"][:64],
                "params": {
                    "model": model,
                    "max_tokens": 16000,
                    "system": SYSTEM,
                    "output_config": {
                        "effort": "medium",
                        "format": {"type": "json_schema", "schema": SCHEMA},
                    },
                    "messages": r["messages"],
                },
            }
            for r in chosen
        ]
    )
    print("batch", batch.id, flush=True)
    while client.messages.batches.retrieve(batch.id).processing_status != "ended":
        time.sleep(60)
    by_id = {r["recipe"][:64]: r for r in chosen}
    pin, pout = PRICE[model]
    total = 0.0
    OUT.mkdir(parents=True, exist_ok=True)
    for res in client.messages.batches.results(batch.id):
        req = by_id[res.custom_id]
        record: dict[str, Any] = {k: v for k, v in req.items() if k != "messages"}
        record |= {"model": model, "batch": batch.id}
        if res.result.type != "succeeded":
            record["error"] = res.result.type
        else:
            msg = res.result.message
            text = next((b.text for b in msg.content if b.type == "text"), "{}")
            cost = (msg.usage.input_tokens * pin + msg.usage.output_tokens * pout) / 2e6
            total += cost
            record |= {
                "result": json.loads(text) if msg.stop_reason != "refusal" else {},
                "stop_reason": msg.stop_reason,
                "usage": {"input": msg.usage.input_tokens, "output": msg.usage.output_tokens},
                "cost_usd": round(cost, 4),
            }
        (OUT / f"{req['recipe']}.json").write_text(
            json.dumps(record, indent=1, ensure_ascii=False) + "\n"
        )
    print(f"TOTAL ${total:.2f} for {len(chosen)} recipes (batch {batch.id})")


if __name__ == "__main__":
    sys.exit(main())
