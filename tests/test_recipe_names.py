"""A recipe's file name must be the name its rows carry, so every consumer finds it.

py9q3's recipes were `py9q3_vignette1.yaml` while their `experiment` field read
`vignette1_married_mother`: the catalogue keys kinds by file name, the rows and the
build's output by study + experiment, and the training side, joining on the latter,
labelled 3,674 rows of story tests "unknown" (26 Nov 2026). The rule is CLAUDE.md's:
`<study_id>[_<experiment>]`. One study may keep a single recipe named after the study
alone while naming its sub-experiment (8ctbk builds only part (b), `desirability`, and
says so); with more than one recipe per study every file must spell out its experiment.
"""

from __future__ import annotations

import collections
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
spec = importlib.util.spec_from_file_location("make_splits", ROOT / "scripts" / "make_splits.py")
assert spec and spec.loader
make_splits = importlib.util.module_from_spec(spec)
spec.loader.exec_module(make_splits)


def name_problems(headers: dict[str, dict]) -> list[str]:
    """Recipes whose file name is neither study_experiment nor (sole recipe) the study."""
    per_study = collections.Counter(h["study_id"] for h in headers.values())
    bad = []
    for stem, h in sorted(headers.items()):
        study, exp = h["study_id"], h.get("experiment") or None
        if stem == (f"{study}_{exp}" if exp else study):
            continue
        if stem == study and per_study[study] == 1:
            continue
        bad.append(f"{stem}: study {study!r}, experiment {exp!r}")
    return bad


def test_every_recipe_file_is_named_for_its_study_and_experiment() -> None:
    headers = {p.stem: make_splits.recipe_header(p) for p in make_splits.RECIPES.glob("*.yaml")}
    assert not name_problems(headers)


def test_the_rule_catches_the_py9q3_shape_and_allows_the_8ctbk_one() -> None:
    assert name_problems(
        {
            "py9q3_vignette1": {"study_id": "py9q3", "experiment": "vignette1_married_mother"},
            "py9q3_vignette2": {"study_id": "py9q3", "experiment": "vignette2"},
        }
    ) == ["py9q3_vignette1: study 'py9q3', experiment 'vignette1_married_mother'"]
    assert name_problems({"8ctbk": {"study_id": "8ctbk", "experiment": "desirability"}}) == []
    assert name_problems(
        {"x": {"study_id": "x", "experiment": "a"}, "x_b": {"study_id": "x", "experiment": "b"}}
    ) == ["x: study 'x', experiment 'a'"]
