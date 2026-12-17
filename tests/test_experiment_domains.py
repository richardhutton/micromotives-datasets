"""experiment_domains.json: domain = category, derived and complete (rich, 17 Dec 2026)."""

from __future__ import annotations

import importlib.util
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location(
    "experiment_domains", ROOT / "scripts" / "experiment_domains.py"
)
assert _spec and _spec.loader
domains = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(domains)

SPLITS = ROOT / "data" / "catalog" / "splits"


def test_file_is_what_the_script_makes() -> None:
    assert domains.OUT.read_text() == domains.render()


def test_every_recipe_has_one_listed_domain() -> None:
    exps = json.loads(domains.OUT.read_text())["experiments"]
    recipes = {p.stem for p in (ROOT / "recipes").glob("*.yaml")}
    assert {k.removeprefix("text:") for k in exps if k.startswith("text:")} == recipes
    assert {v["domain"] for v in exps.values()} <= set(domains.DOMAINS)
    assert {v["basis"] for v in exps.values()} <= {"read", "tess"}


def test_merged_categories_are_gone() -> None:
    exps = json.loads(domains.OUT.read_text())["experiments"]
    assert not {v["domain"] for v in exps.values()} & set(domains.MERGE)


def test_each_domain_covers_at_least_five_studies() -> None:
    """Holding out a domain must test something (rich, 17 Dec 2026)."""
    exps = json.loads(domains.OUT.read_text())["experiments"]
    study_of = json.loads((SPLITS / "study_of_recipe.json").read_text())
    studies: dict[str, set[str]] = defaultdict(set)
    for key, v in exps.items():
        if key.startswith("text:"):
            recipe = key.removeprefix("text:")
            studies[v["domain"]].add(study_of.get(recipe, recipe))
    assert set(studies) == set(domains.DOMAINS)
    assert all(len(s) >= 5 for s in studies.values()), {d: len(s) for d, s in studies.items()}
