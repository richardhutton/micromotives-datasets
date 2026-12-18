#!/usr/bin/env python3
"""Write data/catalog/experiment_populations.json: where each experiment's respondents lived.

`population` is read from the source, never judged from the topic (rich, 18 Dec 2026). Three
values: UK (a sample in the United Kingdom; GB-only counts), US (a sample in the United
States), General (anywhere else, or one experiment whose sample spans several countries,
such as the Many Labs sites). A recipe that holds one country's subset of a multi-country
study takes that country. See docs/CONVENTIONS.md, "Population".

The evidence is hand-kept in data/catalog/population_evidence.json, because no catalogue
field already holds it (unlike `domain`, which IS the category). This script applies it, in
this order of authority:

1. a recipe entry ("recipes", or "images" for an image experiment);
2. a study entry ("studies", keyed by the recipe's study_id);
3. a rule ("rules": "source:<source>" or "study:<study_id>"), for a source that guarantees
   the country (TESS, the Innovation Panel, DEL);
4. the recipe's data/catalog/backgrounds.json `where`, through the evidence file's "where"
   map.

Whichever decides, a backgrounds.json `where` naming a different country stops the script,
and so does a null (unknown) where a background states the country: two sources disagreeing
is a defect to resolve, not a tie to break. A null population is kept and listed under
"unknown": the source was read and does not say, which is a finding, not a gap to fill.

Keys follow experiment_kinds.json: "text:<recipe>" for every recipe in recipes/, and
"image:<IMG id>" for every image experiment whose list status is Built.

    uv run python scripts/experiment_populations.py           # write the file
    uv run python scripts/experiment_populations.py --check   # exit 1 if it is stale
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "catalog"
OUT = CATALOG / "experiment_populations.json"
EVIDENCE = CATALOG / "population_evidence.json"
BACKGROUNDS = CATALOG / "backgrounds.json"
IMAGE_LIST = CATALOG / "image_experiment_list.json"

_spec = importlib.util.spec_from_file_location("make_splits", ROOT / "scripts" / "make_splits.py")
assert _spec and _spec.loader
make_splits = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(make_splits)

POPULATIONS = ("UK", "US", "General")


def _decide(
    entry: dict[str, Any] | None, wheres: list[str], where_map: dict[str, str], label: str
) -> dict[str, Any]:
    """One experiment's {population, basis}, checked against its backgrounds' `where`."""
    stated = set()
    for w in wheres:
        if w not in where_map:
            sys.exit(f"{label}: backgrounds.json where {w!r} is not in the evidence 'where' map")
        stated.add(where_map[w])
    if len(stated) > 1:
        sys.exit(f"{label}: its recipes' backgrounds name different countries: {sorted(stated)}")
    if entry is None:
        if not stated:
            sys.exit(f"{label}: no evidence entry, rule or background states a population")
        (pop,) = stated
        return {"population": pop, "basis": f"background: backgrounds.json where = {wheres[0]!r}"}
    pop = entry["population"]
    if not entry.get("basis"):
        sys.exit(f"{label}: an evidence entry with no basis")
    if pop is not None and pop not in POPULATIONS:
        sys.exit(f"{label}: population {pop!r} is not one of {POPULATIONS}")
    if stated and pop not in stated:
        sys.exit(f"{label}: evidence says {pop!r} but backgrounds.json says {sorted(stated)}")
    return {"population": pop, "basis": entry["basis"]}


def built_images() -> list[dict[str, Any]]:
    rows = json.loads(IMAGE_LIST.read_text())["rows"]
    return [r for r in rows if str(r.get("status", "")).startswith("Built")]


def populations(evidence_path: Path = EVIDENCE) -> dict[str, dict[str, Any]]:
    ev = json.loads(evidence_path.read_text())
    bg = json.loads(BACKGROUNDS.read_text())["recipes"]
    where_map = ev["where"]
    out: dict[str, dict[str, Any]] = {}
    used_studies, used_recipes = set(), set()
    for path in sorted(make_splits.RECIPES.glob("*.yaml")):
        recipe = path.stem
        h = make_splits.recipe_header(path)
        study_id, source = h.get("study_id"), h.get("source")
        entry = ev["recipes"].get(recipe)
        if entry is not None:
            used_recipes.add(recipe)
        elif study_id in ev["studies"]:
            entry = ev["studies"][study_id]
            used_studies.add(study_id)
        else:
            entry = ev["rules"].get(f"study:{study_id}") or ev["rules"].get(f"source:{source}")
        wheres = [bg[recipe]["where"]] if bg.get(recipe, {}).get("where") else []
        out[f"text:{recipe}"] = _decide(entry, wheres, where_map, f"text:{recipe}")
    seen_images = set()
    for r in built_images():
        img = r["id"]
        seen_images.add(img)
        recipes = [x.strip() for x in str(r.get("recipe", "")).split(",") if x.strip()]
        wheres = [bg[x]["where"] for x in recipes if bg.get(x, {}).get("where")]
        out[f"image:{img}"] = _decide(ev["images"].get(img), wheres, where_map, f"image:{img}")
    # An entry that decides nothing is either stale or misspelt; both hide a wrong value.
    stale = (
        sorted(set(ev["recipes"]) - used_recipes)
        + sorted(f"study:{s}" for s in set(ev["studies"]) - used_studies)
        + sorted(f"image:{i}" for i in set(ev["images"]) - seen_images)
    )
    if stale:
        sys.exit(f"evidence entries that match no built experiment: {stale}")
    return dict(sorted(out.items()))


def render(evidence_path: Path = EVIDENCE) -> str:
    exps = populations(evidence_path)
    data = {
        "_about": (__doc__ or "").split("\n\n")[0].strip()
        + " Generated by scripts/experiment_populations.py from"
        " data/catalog/population_evidence.json and backgrounds.json; do not edit by hand.",
        "populations": list(POPULATIONS),
        "unknown": [k for k, v in exps.items() if v["population"] is None],
        "experiments": exps,
    }
    return json.dumps(data, indent=1, ensure_ascii=False) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    text = render()
    if args.check:
        if not OUT.exists() or OUT.read_text() != text:
            print("experiment_populations.json is stale; run scripts/experiment_populations.py")
            return 1
        print("experiment_populations.json matches")
        return 0
    OUT.write_text(text)
    unknown = json.loads(text)["unknown"]
    print(f"wrote {OUT.relative_to(ROOT)}; {len(unknown)} unknown")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
