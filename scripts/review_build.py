"""The team of reviewers: two specialist checks run on a new build before it is committed.

Agreed with rich (22 Dec 2026), two reviewers because money is tight; UK fit stays with the
Jev screen, design/persona/provenance with the verifier agent and QC:

  1. INSTRUMENT FIDELITY: do the rendered condition and outcome texts match the fielded
     instrument word for word? (The same prompt as scripts/audit_conditions.py.)
  2. RESPONSE CODING: is every answer mapped to the instrument's real scale, for ORDERED
     outcomes (code order, end and midpoint labels, bands kept as bands, non-answers
     dropped by the rule) and UNORDERED ones (the `options` labels word-for-word in code
     order, each code the option chosen, the ordered/unordered type right, since the eval
     scores them with Wasserstein or TVD)?

Both run in parallel as API calls (Claude Sonnet 5.6), so nothing loads the Mac. A build
PASSES when neither reports a high or medium finding other than "not checkable"; otherwise
the findings go back to the builder, who fixes and reruns this script (fix-and-recheck).

What goes on the wire: instrument text, rendered condition/outcome texts, the recipe's own
outcome/scale/recode text, and per-outcome COUNTS of each response code (aggregates). Never
persona values or any respondent's row.

    uv run python scripts/review_build.py <recipe>           # text recipe
    uv run python scripts/review_build.py <recipe> --image   # recipes/images/<recipe>.yaml

Writes data/catalog/build_reviews/<recipe>.json and exits 1 on FAIL.
"""

from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit_conditions as audit

ROOT = audit.ROOT
OUT = ROOT / "data" / "catalog" / "build_reviews"

CODING_SYSTEM = """You review how a research dataset codes survey ANSWERS. Each row is one \
respondent's answer to one outcome question, stored as an integer code (response_num) on a \
scale from scale_min to scale_max. Builders read the codes from the survey's data file and \
may recode them (response_recode) and drop non-answers (missing_codes: don't know, refused, \
not asked are dropped by rule, never kept inside a scale).

You get the fielded instrument, the recipe's outcome and scale definitions, and for each \
outcome the rendered question (ending in the builders' answer instruction, e.g. "Only return \
an integer from 1 to 7 where 1 means ... nothing else."), its type, its scale, its option \
labels where unordered, and how many rows hold each code. Each outcome also comes with the \
CONDITIONS shown alongside it (what the respondent read first) and any per-arm item overrides \
(an arm may read a different column or recode it). Context, partner details and option \
details given in a condition are part of the row: do not report them as missing from the \
outcome. Find every place where:
ORDERED outcomes (ordinal_scale, binary_ordered, wide_numeric):
- the code order runs opposite to the instrument's (1 should be the instrument's first/lowest);
- an end or midpoint label in the instruction is not the instrument's label for that point;
- banded answers (e.g. "$1-$20", "40-49 hours") are rendered as amounts or as a numeric \
range the instrument did not offer, or bands are merged or split;
- a non-answer (don't know, refused) is kept inside the scale, or a real answer is dropped;
- the count of codes or the code distribution is impossible for the instrument's scale.
UNORDERED outcomes (nominal_choice, binary_unordered):
- the options list differs from the instrument's labels, or is not in code order;
- a code points to a different option than the instrument's coding;
- an outcome is typed ordered when its options have no order, or unordered when they do.
Quote exactly; say what the instrument says. If the instrument does not show the coding, \
say "not checkable" rather than guess. Report nothing when it is right; do not pad."""


CONDITION_CHARS = 2500  # per condition shown to the coding reviewer
MAX_CONDITIONS = 6  # distinct conditions shown per outcome wording
_OVERRIDE_KEYS = ("outcome_var", "response_recode", "missing_codes", "scale")


def arm_item_overrides(spec: dict[str, Any]) -> list[dict[str, Any]]:
    """Each arm's per-item coding overrides, which change how its answers are read.

    The coding reviewer was shown only top-level outcomes and recodes, so an arm that reads
    a mirrored column (osf_euw9d's Maintenance frame) looked miscoded (28 Dec 2026).
    """
    out = []
    arms = (spec.get("condition") or {}).get("arms") or []
    for arm in arms if isinstance(arms, list) else []:
        raw = arm.get("items") or {}
        pairs = raw.items() if isinstance(raw, dict) else enumerate(raw)
        items = [
            {k: it[k] for k in _OVERRIDE_KEYS if k in it} | {"task_num": task}
            for task, it in pairs
            if isinstance(it, dict) and any(k in it for k in _OVERRIDE_KEYS)
        ]
        if items:
            out.append(
                {
                    "condition_num": arm.get("condition_num"),
                    "factors": arm.get("factors"),
                    "items": items,
                }
            )
    return out


def coding_request(recipe: str, image: bool) -> dict[str, Any] | None:
    folder = ROOT / "recipes" / ("images" if image else "")
    spec_text = (folder / f"{recipe}.yaml").read_text()
    spec = yaml.safe_load(spec_text)
    files = audit.instrument_files(recipe, spec, spec_text)
    if not files:
        return None
    instrument = "\n\n".join(f"=== {f.name} ===\n{audit._to_text(f)}" for f in files)
    processed = ROOT / "data" / "processed" / ("images" if image else "")
    cols = ["task_num", "outcome", "outcome_type", "scale_min", "scale_max", "response_num"]
    frame = pd.read_parquet(processed / f"{recipe}.parquet")
    keep = [c for c in [*cols, "options", "condition"] if c in frame.columns]
    frame = frame[keep]
    blocks = []
    for task, rows in frame.groupby("task_num", sort=True):
        # One block per distinct wording of this outcome: arms can word it differently.
        for _, variant in rows.groupby("outcome", sort=False):
            first = variant.iloc[0]
            counts = variant["response_num"].value_counts().sort_index().to_dict()
            opts = first.get("options") if "options" in variant else None
            conds = list(dict.fromkeys(variant["condition"])) if "condition" in variant else []
            shown = "\n".join(
                f"[condition {i + 1} of {len(conds)}]\n{c[:CONDITION_CHARS]}"
                + (" [...]" if len(c) > CONDITION_CHARS else "")
                for i, c in enumerate(conds[:MAX_CONDITIONS])
            )
            blocks.append(
                f"--- OUTCOME task {task} ({first['outcome_type']}, scale "
                f"{first['scale_min']}-{first['scale_max']}) ---\n{first['outcome']}\n"
                + (f"options (code order): {list(opts)}\n" if opts is not None else "")
                + f"rows per code: {counts}\n"
                + (f"CONDITIONS shown with it ({len(conds)} distinct):\n{shown}" if conds else "")
            )
    recipe_part = {k: spec.get(k) for k in ("outcomes", "response_recode", "missing_codes")}
    overrides = arm_item_overrides(spec)
    if overrides:
        recipe_part["per_arm_item_overrides"] = overrides
    content = (
        f"INSTRUMENT\n\n{instrument}\n\nRECIPE OUTCOME DEFINITIONS (recipe {recipe})\n\n"
        f"{yaml.safe_dump(recipe_part, sort_keys=False, allow_unicode=True)}\n\n"
        "RENDERED OUTCOMES AND CODE COUNTS\n\n" + "\n\n".join(blocks)
    )
    return {"messages": [{"role": "user", "content": content}], "files": [str(f) for f in files]}


def _call(client: Any, system: str, req: dict[str, Any], model: str) -> dict[str, Any]:
    with client.messages.stream(
        model=model,
        max_tokens=32000,
        system=system,
        output_config={
            "effort": "medium",
            "format": {"type": "json_schema", "schema": audit.SCHEMA},
        },
        messages=req["messages"],
    ) as stream:
        msg = stream.get_final_message()
    if msg.stop_reason == "refusal":
        return {"error": "refusal"}
    text = next((b.text for b in msg.content if b.type == "text"), "{}")
    pin, pout = audit.PRICE[model]
    return {
        "result": json.loads(text),
        "usage": {"input": msg.usage.input_tokens, "output": msg.usage.output_tokens},
        "cost_usd": round((msg.usage.input_tokens * pin + msg.usage.output_tokens * pout) / 1e6, 4),
    }


def blocking(result: dict[str, Any]) -> list[dict[str, Any]]:
    findings = result.get("result", {}).get("findings", [])
    return [
        f for f in findings if f["kind"] != "not_checkable" and f["severity"] in ("high", "medium")
    ]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("recipe")
    ap.add_argument("--image", action="store_true")
    ap.add_argument("--model", default=audit.MODEL, choices=list(audit.PRICE))
    args = ap.parse_args()

    if args.image:
        # The fidelity request reads data/processed/<recipe>; point it at the image build.
        audit.PROCESSED = ROOT / "data" / "processed" / "images"
    fidelity = audit.build_request(args.recipe) if not args.image else None
    if args.image:
        spec_text = (ROOT / "recipes" / "images" / f"{args.recipe}.yaml").read_text()
        spec = yaml.safe_load(spec_text)
        files = audit.instrument_files(args.recipe, spec, spec_text)
        conds, outs, _total = audit.rendered_texts(args.recipe)
        instrument = "\n\n".join(f"=== {f.name} ===\n{audit._to_text(f)}" for f in files)
        rendered = (
            "\n\n".join(f"--- CONDITION ---\n{c}" for c in conds)
            + "\n\n"
            + "\n\n".join(f"--- OUTCOME ---\n{o}" for o in outs)
        )
        fidelity = {
            "messages": [
                {
                    "role": "user",
                    "content": f"INSTRUMENT\n\n{instrument}\n\nRENDERED TEXTS\n\n{rendered}",
                }
            ]
        }
    coding = coding_request(args.recipe, args.image)
    if not fidelity or "skip" in fidelity or not coding:
        print(f"{args.recipe}: no instrument located; review by hand")
        return 1

    import anthropic

    client = anthropic.Anthropic()
    with ThreadPoolExecutor(max_workers=2) as pool:
        f1 = pool.submit(_call, client, audit.SYSTEM, fidelity, args.model)
        f2 = pool.submit(_call, client, CODING_SYSTEM, coding, args.model)
        reviews = {"instrument_fidelity": f1.result(), "response_coding": f2.result()}

    OUT.mkdir(parents=True, exist_ok=True)
    verdict = "PASS" if not any(blocking(r) for r in reviews.values()) else "FAIL"
    record = {"recipe": args.recipe, "model": args.model, "verdict": verdict} | reviews
    (OUT / f"{args.recipe}.json").write_text(
        json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    )
    cost = sum(r.get("cost_usd", 0) for r in reviews.values())
    print(f"{args.recipe}: {verdict} (${cost:.3f})")
    for name, r in reviews.items():
        for f in blocking(r):
            print(f"  [{name}/{f['severity']}/{f['kind']}] {f.get('where', '')}")
            print(f"    ours: {f['rendered_quote'][:200]}")
            print(f"    instrument: {f['instrument_says'][:200]}")
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
