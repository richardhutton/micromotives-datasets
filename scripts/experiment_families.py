#!/usr/bin/env python3
"""Record each tracked experiment's mechanism family: data/catalog/experiment_families.json.

rich (28 Dec 2026): the corpus is to cover seven mechanism families (risk and time,
prosociality, social influence, beliefs and information, rules and incentives, habit and
self-control, human-system interaction), and the coverage page should show how built
experiments and candidates spread across them, as it already does for kinds. The seven,
word for word, are in data/catalog/mechanism_families.json.

One `Choice` per experiment over the seven plus `other` (`jev.mechanism_family`). The
state is the title, the list's description, the manifest's description and design notes
and, for a built experiment, a few of its distinct condition and outcome texts, read from
the built parquet's `condition` and `outcome` columns only. Those columns are produced
from the recipe alone (the melt is deterministic), and reading them avoids parsing
recipes of up to 60 MB; they are instrument text, never persona or response values.

Never auto-accepted: the run prints a REVIEW list (confidence below 0.6, or the runner-up
within 0.15), and each of those is read by a person and recorded with basis "read". A
re-run keeps every "read" entry as it is and asks Jev again only where the text it was
shown has changed (`digest`), so the record does not move between askings.

Tracked means what the coverage page shows: every Built or open row on the text list
(ResearchBox included) and the image list. Keys follow experiment_kinds.json.

    source ~/.bash_profile && uv run python scripts/experiment_families.py
    uv run python scripts/experiment_families.py --review   # print the REVIEW list only
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from micromotives_datasets import jev  # noqa: E402

CATALOG = ROOT / "data" / "catalog"
TEXT = CATALOG / "experiment_list.json"
IMAGE = CATALOG / "image_experiment_list.json"
MANIFEST = CATALOG / "experiment_manifest.json"
FAMILIES = CATALOG / "mechanism_families.json"
OUT = CATALOG / "experiment_families.json"

BUILT = {"Built", "Built (risky)"}
TRACKED = BUILT | {"Buildable", "Needs checking", "Waiting for images"}
REVIEW_CONFIDENCE = 0.6
REVIEW_MARGIN = 0.15
# Who the text belongs to, as jev.client requires it be named. Innovation Panel titles
# are UKDS's public documentation; descriptions and image-list text are our own words.
JEV_SOURCE = {
    "TESS": "tess",
    "Harvard Dataverse": "dataverse",
    "DEL": "dataverse",
    "Zenodo": "zenodo",
    "Innovation Panel": "ukds-public-documentation",
    "UK Data Service ReShare": "reshare",
    "ResearchBox": "researchbox",
    "Other open archives": "osf+figshare+eidc",
}

ABOUT = (
    "The mechanism family of each tracked experiment, one of the seven in "
    "data/catalog/mechanism_families.json (rich, 28 Dec 2026). This file is the record: the "
    "coverage page reads it, so the answer does not change between askings. Written by "
    "scripts/experiment_families.py. basis: 'jev' = Jev's Choice over the seven plus 'other' "
    "was confident (confidence >= 0.6 and the runner-up more than 0.15 behind) and was "
    "accepted as a first pass; 'read' = a person read the title, description and design notes "
    "and decided, with Jev's answer kept in jev_family as a check (every REVIEW case, and a "
    "sample of confident ones). confidence, runner_up and runner_up_p are always Jev's. "
    "Change a family here, as basis 'read' with a note, never on the page."
)


def vocabulary() -> list[dict[str, str]]:
    fams: list[dict[str, str]] = json.loads(FAMILIES.read_text())["families"]
    return fams


def _shown_text(recipe: str | None, image: bool) -> str:
    """A few distinct condition and outcome texts from a built experiment, or ''."""
    if not recipe:
        return ""
    name = recipe.split(",")[0].strip()
    path = CATALOG.parent / "processed" / ("images" if image else "") / f"{name}.parquet"
    if not path.exists():
        return ""
    df = pd.read_parquet(path, columns=["condition", "outcome"])
    conds = [c for c in df["condition"].drop_duplicates().head(2) if isinstance(c, str)]
    outs = [o for o in df["outcome"].drop_duplicates().head(3) if isinstance(o, str)]
    parts = [f"Condition shown (example):\n{c[:700]}" for c in conds]
    parts += [f"Question asked (example):\n{o[:300]}" for o in outs]
    return "\n\n".join(parts)


def items() -> list[dict[str, Any]]:
    manifest = json.loads(MANIFEST.read_text())["experiments"]
    out = []
    for r in json.loads(TEXT.read_text())["rows"]:
        if r["status"] not in TRACKED:
            continue
        key = r.get("recipe") or r["id"]
        m = manifest.get(key, {})
        out.append(
            {
                "key": f"text:{key}",
                "title": r["title"],
                "source": JEV_SOURCE.get(r["source"], "osf+tess+dataverse"),
                "text": "\n\n".join(
                    dict.fromkeys(  # the list and the manifest often share a description
                        x
                        for x in (
                            r.get("description") or "",
                            m.get("description") or "",
                            f"Design: {m['design']}" if m.get("design") else "",
                            _shown_text(r.get("recipe"), image=False)
                            if r["status"] in BUILT
                            else "",
                        )
                        if x
                    )
                ),
            }
        )
    for r in json.loads(IMAGE.read_text())["rows"]:
        if r["status"] not in TRACKED:
            continue
        out.append(
            {
                "key": f"image:{r['id']}",
                "title": r["title"],
                "source": "own-wording",
                "text": "\n\n".join(
                    x
                    for x in (
                        r.get("description") or "",
                        _shown_text(r.get("recipe"), image=True) if r["status"] in BUILT else "",
                    )
                    if x
                ),
            }
        )
    return out


def _digest(it: dict[str, Any]) -> str:
    return hashlib.sha256(f"{it['title']}\n{it['text']}".encode()).hexdigest()[:16]


def needs_review(e: dict[str, Any]) -> bool:
    return (
        e["confidence"] < REVIEW_CONFIDENCE
        or e["confidence"] - (e.get("runner_up_p") or 0.0) < REVIEW_MARGIN
        or e.get("jev_family", e["family"]) == jev.MECHANISM_OTHER
    )


def ask(todo: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    fams = vocabulary()
    ids = tuple(f["id"] for f in fams)
    meanings = tuple(f"{f['name']}: {f['definition']}" for f in fams)

    def one(it: dict[str, Any]) -> tuple[str, dict[str, Any]]:
        cli = jev.client(it["source"])
        v = jev.mechanism_family(cli, it["title"], it["text"], ids, meanings)
        runner = v.runners_up[0] if v.runners_up else (None, 0.0)
        return it["key"], {
            "family": v.value,
            "basis": "jev",
            "confidence": round(v.confidence, 3),
            "runner_up": runner[0],
            "runner_up_p": round(runner[1], 3),
            "digest": it["digest"],
        }

    got: dict[str, dict[str, Any]] = {}
    # Four at a time: polite to the API and quick enough for ~600 questions.
    with ThreadPoolExecutor(max_workers=4) as pool:
        for n, (key, entry) in enumerate(pool.map(one, todo), 1):
            got[key] = entry
            if n % 50 == 0:
                print(f"  jev: {n}/{len(todo)}", flush=True)
    return got


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--review", action="store_true", help="print the REVIEW list only")
    args = ap.parse_args()
    previous: dict[str, dict[str, Any]] = (
        json.loads(OUT.read_text())["families"] if OUT.exists() else {}
    )
    if not args.review:
        rows = items()
        for it in rows:
            it["digest"] = _digest(it)
        todo = [
            it
            for it in rows
            if not (
                (old := previous.get(it["key"]))
                and (old["basis"] == "read" or old.get("digest") == it["digest"])
            )
        ]
        print(f"{len(rows)} tracked experiments; asking Jev about {len(todo)}")
        fresh = ask(todo)
        tracked = {it["key"] for it in rows}
        record = {k: v for k, v in previous.items() if k in tracked}
        record.update(fresh)
        OUT.write_text(
            json.dumps(
                {"_about": ABOUT, "families": dict(sorted(record.items()))},
                indent=1,
                ensure_ascii=False,
            )
            + "\n"
        )
        previous = record
        print(f"wrote {OUT.relative_to(ROOT)}: {len(record)} experiments")
    flagged = sorted(
        (k for k, e in previous.items() if e["basis"] == "jev" and needs_review(e)),
        key=lambda k: previous[k]["confidence"],
    )
    print(f"\nREVIEW ({len(flagged)}): read each and record it with basis 'read'")
    for k in flagged:
        e = previous[k]
        print(
            f"  {k:45s} {e['family']:16s} {e['confidence']:.2f}  "
            f"next {e['runner_up']} {e['runner_up_p']:.2f}"
        )


if __name__ == "__main__":
    main()
