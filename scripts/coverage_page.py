#!/usr/bin/env python3
"""Render the category coverage tracker: text and image experiments on one page.

rich (13 Nov 2026), after reading the SocSci210 paper: one page that shows how the
built corpus spreads across categories, for both training sets, and where the
remaining candidates would add to it. It sits beside the two experiment trackers
rather than inside either, because its whole point is to set the two sets side by
side.

    data/catalog/experiment_list.json        text rows (category, status, rows)
    data/catalog/image_experiment_list.json  image rows (category, status, rows)
    docs/trackers/coverage.html              generated page

Both inputs already carry a category from the one vocabulary in
`experiment_manifest.json`; this script refuses to render if either uses a word
outside it, so a typo cannot open a ninth category on the page.

    uv run python scripts/coverage_page.py
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
TEXT = ROOT / "data" / "catalog" / "experiment_list.json"
IMAGE = ROOT / "data" / "catalog" / "image_experiment_list.json"
MANIFEST = ROOT / "data" / "catalog" / "experiment_manifest.json"
KINDS = ROOT / "data" / "catalog" / "design_kinds.json"
RECORDED_KINDS = ROOT / "data" / "catalog" / "experiment_kinds.json"
FAMILIES = ROOT / "data" / "catalog" / "mechanism_families.json"
RECORDED_FAMILIES = ROOT / "data" / "catalog" / "experiment_families.json"
POPULATIONS = ROOT / "data" / "catalog" / "experiment_populations.json"
HTML = ROOT / "docs" / "trackers" / "coverage.html"
TEMPLATE = ROOT / "scripts" / "coverage_template.html"

BUILT = {"Built", "Built (risky)"}
CANDIDATE = {"Buildable", "Needs checking", "Waiting for images"}


def _text_rows() -> list[dict]:
    """The text list with each Built row's count, as the text tracker computes it."""
    spec = importlib.util.spec_from_file_location(
        "experiment_list", ROOT / "scripts" / "experiment_list.py"
    )
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["experiment_list"] = mod
    spec.loader.exec_module(mod)
    data = json.loads(TEXT.read_text())
    mod.attach_row_counts(data)
    return data["rows"]


def main() -> None:
    vocab = [
        k for k in json.loads(MANIFEST.read_text())["_category_vocabulary"] if not k.startswith("_")
    ]
    items = []
    for r in _text_rows():
        if r["source"] == "ResearchBox":
            continue  # shown below as its own set, read from the recipes
        items.append(
            {
                "set": "Text",
                "id": r.get("recipe") or r["id"],
                "title": r["title"],
                "source": r["source"],
                "category": r["category"],
                "status": r["status"],
                "rows": r.get("rows") if r["status"] in BUILT else None,
            }
        )
    # ResearchBox builds (rich, 19 Nov 2026): consumer and pricing studies with their own
    # tracker, shown here as a third set so they can be seen apart from the text list.
    # Read from the committed recipes and their built rows; category from the manifest.
    manifest = json.loads(MANIFEST.read_text())["experiments"]
    for path in sorted((ROOT / "recipes").glob("researchbox*.yaml")):
        name = path.stem
        title = next(
            (
                ln.split(":", 1)[1].strip().strip("'\"")
                for ln in path.read_text().splitlines()
                if ln.startswith("title:")
            ),
            name,
        )
        built = ROOT / "data" / "processed" / f"{name}.parquet"
        items.append(
            {
                "set": "ResearchBox",
                "id": name,
                "title": title,
                "source": "ResearchBox " + name.removeprefix("researchbox").split("_")[0],
                "category": manifest[name]["category"],
                "status": "Built",
                "rows": len(pd.read_parquet(built, columns=["participant_id"]))
                if built.exists()
                else None,
            }
        )
    for r in json.loads(IMAGE.read_text())["rows"]:
        items.append(
            {
                "set": "Image",
                "id": r["id"],
                "title": r["title"],
                "source": r.get("sample") or "",
                "category": r.get("category"),
                "status": r["status"],
                "rows": r.get("rows") if r["status"] in BUILT else None,
            }
        )
    # Jev's category check and the title map (scripts/coverage_points.py), joined by
    # key. An experiment added since the last run simply has neither yet.
    points_file = ROOT / "data" / "catalog" / "coverage_points.json"
    points = {}
    if points_file.exists():
        points = {p["key"]: p for p in json.loads(points_file.read_text())["points"]}
    for i in items:
        p = points.get(f"{i['set'].lower()}:{i['id']}")
        if p and p.get("title") == i["title"]:
            i["jev"], i["x"], i["y"] = p.get("jev"), p.get("x"), p.get("y")
            i["jev_held"] = p.get("jev") is None
    # Kind of experiment: the recorded kind (experiment_kinds.json) is the answer; Jev's
    # reading (coverage_points.py) is shown beside it only where it disagrees.
    recorded = json.loads(RECORDED_KINDS.read_text())["kinds"]
    for i in items:
        key = f"{'text' if i['set'] == 'ResearchBox' else i['set'].lower()}:{i['id']}"
        if key in recorded:
            i["etype"] = recorded[key]["kind"]
            i["etype_basis"] = recorded[key]["basis"]
        jk = (points.get(key) or {}).get("jev_kind")
        if jk and i.get("etype") and jk["choice"] != i["etype"]:
            choice = "unclear" if jk["choice"] == "NONE_OF_THESE" else jk["choice"]
            i["etype_jev"] = {"choice": choice, "confidence": jk["confidence"]}
    # Mechanism family (rich, 28 Dec 2026): an additional classification beside category
    # and kind, recorded once in experiment_families.json. Population (UK, US, General)
    # comes from experiment_populations.json, for the family table's UK share.
    families = json.loads(RECORDED_FAMILIES.read_text())["families"]
    populations = json.loads(POPULATIONS.read_text())["experiments"]
    for i in items:
        key = f"{'text' if i['set'] == 'ResearchBox' else i['set'].lower()}:{i['id']}"
        if key in families:
            i["family"] = families[key]["family"]
            i["family_basis"] = families[key]["basis"]
        i["population"] = (populations.get(key) or {}).get("population")
    stray = sorted({str(i["category"]) for i in items} - set(vocab))
    if stray:
        raise SystemExit(f"categories outside the manifest vocabulary: {stray}")
    for i in items:
        i["kind"] = (
            "built" if i["status"] in BUILT else "candidate" if i["status"] in CANDIDATE else "out"
        )
        if i["kind"] == "built" and not i["rows"]:
            raise SystemExit(f"{i['set']} {i['id']}: built but no row count")
        if i["kind"] == "built" and not i.get("etype"):
            raise SystemExit(f"{i['set']} {i['id']}: built but no kind in {RECORDED_KINDS.name}")
        if i["kind"] == "built" and not i.get("family"):
            raise SystemExit(
                f"{i['set']} {i['id']}: built but no family in {RECORDED_FAMILIES.name}"
            )
    kinds = [
        {"id": k["id"], "label": f"{k['type']} · {k['name']} ({k['also_called']})"}
        for k in json.loads(KINDS.read_text())["kinds"]
    ] + [{"id": "unclear", "label": "None of the eleven"}]
    family_list = [
        {"id": f["id"], "label": f["name"]} for f in json.loads(FAMILIES.read_text())["families"]
    ] + [{"id": "other", "label": "None of the seven"}]
    payload = json.dumps(
        {"categories": vocab, "kinds": kinds, "families": family_list, "items": items},
        ensure_ascii=False,
    ).replace("</", "<\\/")
    HTML.write_text(TEMPLATE.read_text().replace("__DATA__", payload))
    built = [i for i in items if i["kind"] == "built"]
    print(
        f"wrote {HTML.relative_to(ROOT)}: {len(built)} built experiments, "
        f"{sum(i['rows'] for i in built):,} rows, {sum(i['kind'] == 'candidate' for i in items)} candidates"
    )


if __name__ == "__main__":
    main()
