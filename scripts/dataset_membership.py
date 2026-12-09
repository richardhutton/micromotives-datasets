"""Which dataset, and which side of it, every built experiment belongs to (rich, 9 Dec 2026).

    uv run scripts/dataset_membership.py

Writes data/catalog/dataset_membership.json: one entry per recipe, with `dataset` and `side`.

- `core`: the UK and general experiments, the dataset this project exists to build.
- `socsci210`: our rebuild of SocSci210 (US studies), a separate dataset. It must never be in a
  core export (rich, 9 Dec 2026).
- `side`: `train` or `eval`. A recipe with no place yet has `dataset` null and a `reason`.

Built from records that already exist, never by judgement:
1. SocSci210 studies: data/catalog/base_set.json `set`. Base -> socsci210 train; Eval ->
   socsci210 eval; UK -> core; Review -> unassigned (not decided).
2. Every other experiment -> core.
3. Side within core: data/catalog/splits/studies_mapping.json (seen -> train, unseen -> eval);
   an excluded study (make_splits.EXCLUDED) is unassigned.

Then checked against the exports already trained on: every v12 experiment must come out core on
the same side, every v13 experiment socsci210 on the same side. Mismatches are printed for rich,
never fixed silently.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_splits

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "catalog"
OUT = CATALOG / "dataset_membership.json"
EXPORTS = ROOT / "data" / "processed" / "exports"
CHECKS = {
    "v12/studies_20pct_ukeval": "core",
    "v13/studies_10pct_socsci210": "socsci210",
}


def membership() -> dict[str, dict[str, str | None]]:
    study_of = json.loads((CATALOG / "splits" / "study_of_recipe.json").read_text())
    base_set = {
        r["id"]: r["set"] for r in json.loads((CATALOG / "base_set.json").read_text())["rows"]
    }
    mapping = json.loads((CATALOG / "splits" / "studies_mapping.json").read_text())
    side_of = dict.fromkeys(mapping["seen"], "train") | dict.fromkeys(mapping["unseen"], "eval")
    out: dict[str, dict[str, str | None]] = {}
    for recipe, study in sorted(study_of.items()):
        entry: dict[str, str | None] = {"study": study, "dataset": None, "side": None}
        sset = base_set.get(study)
        if study in make_splits.EXCLUDED:
            entry["reason"] = "excluded study (make_splits.EXCLUDED)"
        elif sset == "Base":
            entry |= {"dataset": "socsci210", "side": "train"}
        elif sset == "Eval":
            entry |= {"dataset": "socsci210", "side": "eval"}
        elif sset == "Review":
            entry["reason"] = "SocSci210 study under UK review (base_set.json: Review)"
        elif sset in (None, "UK"):
            side = side_of.get(study)
            if side:
                entry |= {"dataset": "core", "side": side}
            else:
                entry["reason"] = "core study on neither side of studies_mapping.json"
        else:
            entry["reason"] = f"unknown base_set set {sset!r}"
        out[recipe] = entry
    return out


def check(members: dict[str, dict[str, str | None]]) -> list[str]:
    problems = []
    for folder, dataset in CHECKS.items():
        for side in ("train", "eval"):
            path = EXPORTS / folder / f"{side}.parquet"
            if not path.exists():
                problems.append(f"{folder}/{side}: export not found locally")
                continue
            for recipe in sorted(set(pd.read_parquet(path, columns=["recipe"])["recipe"])):
                m = members.get(recipe)
                if not m or m["dataset"] != dataset or m["side"] != side:
                    got = (m["dataset"], m["side"]) if m else "missing"
                    problems.append(f"{folder} {side}: {recipe} is here, membership says {got}")
    return problems


def main() -> None:
    members = membership()
    OUT.write_text(
        json.dumps({"_about": __doc__.split("\n\n")[1].strip(), "recipes": members}, indent=1)
        + "\n"
    )
    print(f"{len(members)} recipes")
    print(Counter((m["dataset"], m["side"]) for m in members.values()))
    for r, m in members.items():
        if m["dataset"] is None:
            print(f"  unassigned: {r} ({m['reason']})")
    problems = check(members)
    print(f"checked against {', '.join(CHECKS)}: {len(problems)} mismatches")
    for p in problems:
        print("  " + p)


if __name__ == "__main__":
    main()
