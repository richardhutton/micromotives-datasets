#!/usr/bin/env python3
"""Render the SocSci210 rebuild tracker: our Eval set and our Base (training) set, study by
study, beside Kolluri et al.'s SocSci210.

rich (26 Nov 2026): a tracker for our version of SocSci210, the held-out Eval set and the
training set, with Kolluri's version alongside; and (rich, same day) which SocSci210 studies
were taken out for our UK dataset, and which wait on a UK decision. This page adds per
study our rows
against Kolluri's, the experiments and their kinds, and what the build found wrong in
Kolluri's version (each recipe's ANSWER KEY note, word-for-word).

    data/catalog/base_set.json              set, status, title, link per study
    data/catalog/socsci210_uk_rescan.json   Kolluri's rows per study (186 of 210 counted)
    data/catalog/splits/study_of_recipe.json  which recipes build each study
    data/catalog/experiment_kinds.json      the kind of each experiment
    data/processed/<recipe>.parquet         our rows (counted, never copied)
    recipes/<recipe>.yaml                   the ANSWER KEY note
    docs/trackers/socsci210.html            generated page

    uv run python scripts/socsci210_page.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
CAT = ROOT / "data" / "catalog"
HTML = ROOT / "docs" / "trackers" / "socsci210.html"
TEMPLATE = ROOT / "scripts" / "socsci210_template.html"
SETS = ("Eval", "Base", "UK", "Review")

# The comparison, reviewed row by row against the catalogue and the ledger by an
# independent checker on 26 Nov 2026 (six corrections applied). Figures that change
# as builds land are filled in by `comparison()` below, never typed here.
COMPARISON: list[tuple[str, str, str]] = [
    (
        "Studies",
        "210",
        "{base_n} in the training set, all from SocSci210's 170 training-side "
        "studies; the same 40 held out for testing",
    ),
    (
        "Held out for testing",
        "40 whole studies; also held-out conditions in 129 studies and "
        "held-out questions in 73 (some of these are among the 40)",
        "The same 40 (our Eval set); our own condition and question holdouts, drawn per experiment",
    ),
    (
        "Moved elsewhere",
        "Nothing",
        "30 UK-fit studies moved to our UK dataset (stage 2); 5 under review",
    ),
    (
        "Rows",
        "2,901,390 in all; about 2.4 million on the training side (estimate: 6 of the "
        "40 held-out counts are missing)",
        "Training set: Kolluri has {base_their:,} rows for {base_counted} of these {base_n} "
        "studies; we have built {base_built} so far. Eval set: {eval_rows:,} rows from "
        "{eval_built} built studies",
    ),
    ("Unit", "One study", "One study, split into experiments where it holds separate experiments"),
    (
        "Picture studies",
        "No pictures: someone's written sentence, or nothing",
        "The real pictures, in the image model",
    ),
    ("Video studies", "In the data as text only", "Left out until the videos are found"),
    (
        "Stimulus text",
        "Sometimes from the proposal rather than the fielded questionnaire",
        "Always the fielded questionnaire",
    ),
    (
        "Conditions",
        "Sometimes a broad group (a round, a survey version)",
        "Exactly what each person saw",
    ),
    ("Non-answers", "“Not sure” sometimes kept as an answer; some skip codes kept", "Dropped"),
    ("Research kind", "Not labelled", "Labelled on every experiment"),
    (
        "Checking",
        "Built by an automated agent; no per-study check described",
        "Every study checked by a second agent; every condition rebuilt from the questionnaire",
    ),
]


def answer_key(recipe: Path) -> str:
    """The recipe's ANSWER KEY note, word-for-word, without its heading."""
    text = recipe.read_text()
    m = re.search(r"\n(\s*)ANSWER KEY\s*\n(.*?)(?:\n\s*\n\s*\n|\n\S|\Z)", text, re.S)
    if not m:
        return ""
    body = m.group(2)
    lines = [ln.strip() for ln in body.splitlines()]
    return re.sub(r"\s+", " ", " ".join(ln for ln in lines if ln)).strip()


def rows_in(recipe: str) -> int | None:
    p = ROOT / "data" / "processed" / f"{recipe}.parquet"
    return pq.ParquetFile(p).metadata.num_rows if p.exists() else None


def build() -> dict[str, Any]:
    studies = json.loads((CAT / "base_set.json").read_text())["rows"]
    theirs = json.loads((CAT / "socsci210_uk_rescan.json").read_text())["studies"]
    kinds = json.loads((CAT / "experiment_kinds.json").read_text())["kinds"]
    labels = {
        k["id"]: k["name"] for k in json.loads((CAT / "design_kinds.json").read_text())["kinds"]
    }
    recipes_of: dict[str, list[str]] = {}
    for rec, sid in json.loads((CAT / "splits" / "study_of_recipe.json").read_text()).items():
        recipes_of.setdefault(sid, []).append(rec)

    out = []
    for s in studies:
        if s["set"] not in SETS or s["origin"] != "SocSci210":
            continue
        recs = sorted(recipes_of.get(s["id"], []))
        image = (ROOT / "recipes" / "images" / f"{s['id']}.yaml").exists()
        exps = []
        for r in recs:
            k = kinds.get(f"text:{r}", {}).get("kind")
            exps.append({"recipe": r, "rows": rows_in(r), "kind": labels.get(k, k or "")})
        ours = sum(e["rows"] or 0 for e in exps) or None
        keys = [answer_key(ROOT / "recipes" / f"{r}.yaml") for r in recs]
        their = (theirs.get(s["id"]) or {}).get("socsci210_rows")
        out.append(
            {
                "id": s["id"],
                "title": s["title"],
                "set": s["set"],
                "status": s["status"],
                "link": s["link"],
                "notes": s["notes"],
                "image": image,
                "experiments": exps,
                "ours": ours,
                "theirs": their,
                "answer_key": " ".join(dict.fromkeys(k for k in keys if k)),
            }
        )

    base = [r for r in out if r["set"] == "Base"]
    evals = [r for r in out if r["set"] == "Eval" and r["ours"]]
    fill = {
        "base_n": len(base),
        "base_counted": sum(1 for r in base if r["theirs"]),
        "base_their": sum(r["theirs"] or 0 for r in base),
        "base_built": sum(1 for r in base if r["status"] == "Built"),
        "eval_rows": sum(r["ours"] for r in evals),
        "eval_built": len(evals),
    }
    comparison = [(a, b, c.format(**fill)) for a, b, c in COMPARISON]
    return {"rows": out, "comparison": comparison}


def main() -> None:
    payload = json.dumps(build(), ensure_ascii=False).replace("</", "<\\/")
    HTML.write_text(TEMPLATE.read_text().replace("__DATA__", payload))
    print(f"wrote {HTML.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
