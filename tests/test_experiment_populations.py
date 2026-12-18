"""experiment_populations.json: where respondents lived, read from the source (rich, 18 Dec)."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location(
    "experiment_populations", ROOT / "scripts" / "experiment_populations.py"
)
assert _spec and _spec.loader
pops = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pops)

BASES = ("rule:", "read:", "background:", "unknown:")


def _exps() -> dict[str, dict]:
    return json.loads(pops.OUT.read_text())["experiments"]


def _evidence() -> dict:
    return json.loads(pops.EVIDENCE.read_text())


def _write(tmp_path: Path, ev: dict) -> Path:
    path = tmp_path / "population_evidence.json"
    path.write_text(json.dumps(ev))
    return path


def test_file_is_what_the_script_makes() -> None:
    assert pops.OUT.read_text() == pops.render()


def test_every_recipe_and_built_image_has_one_entry() -> None:
    exps = _exps()
    recipes = {p.stem for p in (ROOT / "recipes").glob("*.yaml")}
    assert {k.removeprefix("text:") for k in exps if k.startswith("text:")} == recipes
    images = {r["id"] for r in pops.built_images()}
    assert {k.removeprefix("image:") for k in exps if k.startswith("image:")} == images


def test_values_are_listed_and_every_one_names_its_basis() -> None:
    data = json.loads(pops.OUT.read_text())
    exps = data["experiments"]
    assert {v["population"] for v in exps.values()} - {None} == set(pops.POPULATIONS)
    for key, v in exps.items():
        assert v["basis"].startswith(BASES), key
        # null exactly when the basis says the source was read and does not say
        assert (v["population"] is None) == v["basis"].startswith("unknown:"), key
    assert data["unknown"] == sorted(k for k, v in exps.items() if v["population"] is None)


def test_blanket_rules_hold_for_every_recipe_they_cover() -> None:
    """TESS is US, the Innovation Panel and DEL are UK, with no exception recorded."""
    exps = _exps()
    for path in (ROOT / "recipes").glob("*.yaml"):
        h = pops.make_splits.recipe_header(path)
        pop = exps[f"text:{path.stem}"]["population"]
        if h["source"] == "tess":
            assert pop == "US", path.stem
        if h["source"] == "innovation_panel" or h["study_id"] == "del":
            assert pop == "UK", path.stem


def test_a_background_naming_another_country_stops_the_script(tmp_path: Path) -> None:
    ev = _evidence()
    ev["recipes"]["35M5CV_bbc"] = {"population": "US", "basis": "read: a wrong entry"}
    with pytest.raises(SystemExit, match=r"backgrounds\.json says"):
        pops.populations(_write(tmp_path, ev))


def test_an_agreeing_entry_over_a_background_is_accepted(tmp_path: Path) -> None:
    ev = _evidence()
    ev["recipes"]["35M5CV_bbc"] = {"population": "UK", "basis": "read: YouGov UK"}
    assert pops.populations(_write(tmp_path, ev))["text:35M5CV_bbc"] == {
        "population": "UK",
        "basis": "read: YouGov UK",
    }


def test_unknown_where_a_background_states_the_country_stops_the_script(
    tmp_path: Path,
) -> None:
    ev = _evidence()
    ev["recipes"]["35M5CV_bbc"] = {"population": None, "basis": "unknown: not read"}
    with pytest.raises(SystemExit, match=r"backgrounds\.json says"):
        pops.populations(_write(tmp_path, ev))


def test_a_rule_contradicted_by_a_background_stops_the_script(tmp_path: Path) -> None:
    ev = _evidence()
    ev["rules"]["source:tess"]["population"] = "UK"
    with pytest.raises(SystemExit, match=r"backgrounds\.json says"):
        pops.populations(_write(tmp_path, ev))


def test_a_value_outside_the_list_stops_the_script(tmp_path: Path) -> None:
    ev = _evidence()
    ev["studies"]["manylabs1"]["population"] = "Canada"
    with pytest.raises(SystemExit, match="is not one of"):
        pops.populations(_write(tmp_path, ev))


def test_an_entry_with_no_basis_stops_the_script(tmp_path: Path) -> None:
    ev = _evidence()
    ev["studies"]["manylabs1"]["basis"] = ""
    with pytest.raises(SystemExit, match="no basis"):
        pops.populations(_write(tmp_path, ev))


def test_an_entry_matching_nothing_stops_the_script(tmp_path: Path) -> None:
    ev = _evidence()
    ev["studies"]["no_such_study"] = {"population": "UK", "basis": "read: misspelt"}
    with pytest.raises(SystemExit, match="match no built experiment"):
        pops.populations(_write(tmp_path, ev))


def test_a_recipe_with_no_evidence_at_all_stops_the_script(tmp_path: Path) -> None:
    ev = _evidence()
    del ev["studies"]["manylabs1"]  # no background, no rule: nothing states it
    with pytest.raises(SystemExit, match="no evidence entry"):
        pops.populations(_write(tmp_path, ev))
