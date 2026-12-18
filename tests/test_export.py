"""export.sample_respondents: the small test export keeps every study and whole respondents."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pandas as pd
import pytest

spec = importlib.util.spec_from_file_location(
    "export", Path(__file__).resolve().parents[1] / "scripts" / "export.py"
)
assert spec and spec.loader
export = importlib.util.module_from_spec(spec)
spec.loader.exec_module(export)


def _rows() -> pd.DataFrame:
    """Three studies of 100, 20 and 3 respondents, each answering four outcomes."""
    people = {"a": 100, "b": 20, "c": 3}
    rows = [(s, f"{s}{p}", o) for s, n in people.items() for p in range(n) for o in range(4)]
    frame = pd.DataFrame(rows, columns=["study", "participant_id", "outcome"])
    frame["i"] = range(len(frame))
    return frame


def test_keeps_each_studys_share_of_respondents_and_every_study() -> None:
    out = export.sample_respondents(_rows(), 0.1)
    assert out.groupby("study")["participant_id"].nunique().to_dict() == {"a": 10, "b": 2, "c": 1}


def test_keeps_every_row_of_a_chosen_respondent() -> None:
    out = export.sample_respondents(_rows(), 0.1)
    assert (out.groupby("participant_id").size() == 4).all()
    assert len(out) == 4 * 13


def test_same_rows_every_time_in_original_order() -> None:
    a = export.sample_respondents(_rows(), 0.1)
    b = export.sample_respondents(_rows(), 0.1)
    assert a.equals(b)
    assert a["i"].is_monotonic_increasing


def test_fraction_one_keeps_everything() -> None:
    rows = _rows()
    assert export.sample_respondents(rows, 1.0).equals(rows)


@pytest.mark.parametrize("bad", [0, -0.1, 1.5])
def test_refuses_a_fraction_outside_zero_to_one(bad: float) -> None:
    with pytest.raises(ValueError):
        export.sample_respondents(_rows(), bad)


def test_a_left_out_source_is_dropped_whole_and_nothing_else() -> None:
    """--without-researchbox and --without-ukds leave out exactly their own source."""
    rows = pd.DataFrame({"source": ["tess", "researchbox", "innovation_panel", "researchbox"]})
    kept = export.without_sources(rows, {"researchbox"})
    assert list(kept["source"]) == ["tess", "innovation_panel"]
    kept = export.without_sources(rows, {"researchbox", "innovation_panel"})
    assert list(kept["source"]) == ["tess"]
    assert len(export.without_sources(rows, set())) == 4


def test_without_studies_drops_exactly_the_named_held_out_studies() -> None:
    """--without-socsci210-eval removes the named studies from eval and nothing else."""
    held = pd.DataFrame({"study": ["3muqx", "ukds_6849:9.10", "3muqx", "ysqex"]})
    kept = export.without_studies(held, {"3muqx"})
    assert list(kept["study"]) == ["ukds_6849:9.10", "ysqex"]
    assert len(export.without_studies(held, set())) == 4


def test_socsci210_eval_studies_are_the_forty_held_out() -> None:
    """The set read from the catalogue is SocSci210's 40 held-out studies, and every one
    of them is on the unseen side of the split (so leaving them out of eval never moves
    one into training)."""
    import json

    studies = export.socsci210_eval_studies()
    assert len(studies) == 40
    unseen = set(json.loads((export.SPLITS / "studies_mapping.json").read_text())["unseen"])
    built = studies & set(json.loads((export.SPLITS / "study_of_recipe.json").read_text()).values())
    assert built <= unseen


def test_only_studies_keeps_exactly_the_named_studies() -> None:
    """--socsci210-only keeps the named studies and nothing else."""
    frame = pd.DataFrame({"study": ["3muqx", "ukds_6849:9.10", "dehmv", "ysqex"]})
    assert list(export.only_studies(frame, {"3muqx", "dehmv"})["study"]) == ["3muqx", "dehmv"]
    assert len(export.only_studies(frame, set())) == 0


def test_socsci210_base_and_eval_sets_do_not_overlap() -> None:
    """Stage 1 trains on Base and scores Eval: a study in both would leak into its own eval."""
    base, held = export.socsci210_base_studies(), export.socsci210_eval_studies()
    assert base and len(held) == 40
    assert not base & held


def test_rows_with_no_persona_are_left_out():
    """A blank, whitespace-only or missing persona_text is no persona; any text is one."""
    import pandas as pd

    rows = pd.DataFrame({"persona_text": ["Age: 34", "", "  \n", None, "Gender: Female"]})
    assert list(export.has_persona(rows)) == [True, False, False, False, True]


def test_dates_come_from_the_catalog_and_unknown_stays_empty(tmp_path: Path) -> None:
    """rich, 9 Dec 2026: `date` and `date_source` per recipe; a recipe without a sourced
    date gets None, never a guess, and the manifest names it."""
    import json

    cat = tmp_path / "dates.json"
    cat.write_text(
        json.dumps(
            {
                "recipes": {
                    "a": {"date": "2015-06-12/2015-08-08", "date_source": "fielded", "source": "x"},
                    "b": {"date": "2024", "date_source": "published", "source": "y"},
                }
            }
        )
    )
    rows = pd.DataFrame({"recipe": ["a", "a", "b", "c"], "prompt": ["p"] * 4})
    out, report = export.add_dates(rows, cat)
    assert out["date"].tolist()[:3] == ["2015-06-12/2015-08-08"] * 2 + ["2024"]
    assert out["date_source"].tolist()[:3] == ["fielded", "fielded", "published"]
    assert out["date"].isna().tolist() == [False, False, False, True]
    assert report["recipes_without_date"] == ["c"] and report["rows_with_date"] == 3
    assert out["prompt"].tolist() == rows["prompt"].tolist()  # nothing else changes


def test_every_catalogued_date_is_iso_at_the_stated_precision() -> None:
    import json
    import re

    dates = json.loads(export.STUDY_DATES.read_text())["recipes"]
    one = r"\d{4}(-\d{2}(-\d{2})?)?"
    for recipe, v in dates.items():
        assert re.fullmatch(f"{one}(/{one})?", v["date"]), recipe
        assert v["date_source"] in ("fielded", "published"), recipe
        assert v["source"], recipe
        if "/" in v["date"]:
            a, b = v["date"].split("/")
            assert a <= b, recipe


def _membership(tmp_path: Path) -> Path:
    import json

    m = tmp_path / "m.json"
    m.write_text(
        json.dumps(
            {
                "recipes": {
                    "uk1": {"dataset": "core", "side": "train"},
                    "uk2": {"dataset": "core", "side": "eval"},
                    "us1": {"dataset": "socsci210", "side": "train"},
                }
            }
        )
    )
    return m


def test_core_export_never_takes_socsci210_rows(tmp_path: Path) -> None:
    """rich, 9 Dec 2026: the SocSci210 base set is never in the UK (core) dataset."""
    rows = pd.DataFrame({"recipe": ["uk1", "us1", "uk2", "us1"]})
    m = _membership(tmp_path)
    assert set(export.only_dataset(rows, "core", m)["recipe"]) == {"uk1", "uk2"}
    assert set(export.only_dataset(rows, "socsci210", m)["recipe"]) == {"us1"}


def test_a_recipe_without_membership_stops_the_export(tmp_path: Path) -> None:
    rows = pd.DataFrame({"recipe": ["uk1", "new"]})
    with pytest.raises(SystemExit):
        export.only_dataset(rows, "core", _membership(tmp_path))


def test_wrong_side_or_dataset_stops_the_export(tmp_path: Path) -> None:
    m = _membership(tmp_path)
    ok = pd.DataFrame({"recipe": ["uk1"]}), pd.DataFrame({"recipe": ["uk2"]})
    export.check_sides(*ok, "core", m)
    with pytest.raises(SystemExit):
        export.check_sides(pd.DataFrame({"recipe": ["uk2"]}), ok[1], "core", m)
    with pytest.raises(SystemExit):
        export.check_sides(pd.DataFrame({"recipe": ["us1"]}), ok[1], "core", m)


def _held() -> pd.DataFrame:
    rows = [(s, f"{s}{p}") for s, n in {"a": 40, "b": 10, "c": 8}.items() for p in range(n)]
    return pd.DataFrame(rows, columns=["study", "participant_id"])


def test_eval_small_uses_each_studys_share_and_drops_never_scored(tmp_path: Path) -> None:
    import json

    spec = tmp_path / "s.json"
    spec.write_text(
        json.dumps(
            {"default": 0.25, "core": {"shares": {"a": 0.25, "b": 1.0}, "never_scored": ["c"]}}
        )
    )
    small = export.eval_small_sample(_held(), "core", spec)
    assert small.groupby("study")["participant_id"].nunique().to_dict() == {"a": 10, "b": 10}
    other = export.eval_small_sample(_held(), "socsci210", spec)  # no entry: the default
    assert other.groupby("study")["participant_id"].nunique().to_dict() == {"a": 10, "b": 2, "c": 2}


def test_eval_study_without_a_share_stops_the_export(tmp_path: Path) -> None:
    import json

    spec = tmp_path / "s.json"
    spec.write_text(json.dumps({"default": 0.25, "core": {"shares": {"a": 0.25, "b": 1.0}}}))
    with pytest.raises(SystemExit):
        export.eval_small_sample(_held(), "core", spec)


def test_every_built_recipe_has_an_area_and_kind() -> None:
    """The confidence model needs area and kind on every exported row (rich, 16 Dec 2026)."""
    recipes = pd.Series([p.stem for p in (export.ROOT / "recipes").glob("*.yaml")])
    labels = export.experiment_labels(recipes)
    assert labels.notna().all().all()
    assert set(labels["area"]) <= {"social", "consumer", "pricing"}


def test_a_recipe_without_an_area_stops_the_export() -> None:
    with pytest.raises(SystemExit, match="no area, kind or domain recorded for"):
        export.experiment_labels(pd.Series(["not_a_real_recipe"]))


def test_every_built_recipe_has_a_domain_from_the_list() -> None:
    """domain = the experiment's category, merged to six values (rich, 17 Dec 2026)."""
    recipes = pd.Series([p.stem for p in (export.ROOT / "recipes").glob("*.yaml")])
    labels = export.experiment_labels(recipes)
    listed = json.loads(export.DOMAINS_FILE.read_text())["domains"]
    assert set(labels["domain"]) == set(listed)


def test_a_domain_outside_the_list_stops_the_export(tmp_path: Path) -> None:
    dom = json.loads(export.DOMAINS_FILE.read_text())
    recipe = next(k for k in dom["experiments"] if k.startswith("text:"))
    dom["experiments"][recipe]["domain"] = "political identity/polarisation"  # merged away
    bad = tmp_path / "experiment_domains.json"
    bad.write_text(json.dumps(dom))
    with pytest.raises(SystemExit, match="domain outside the list"):
        export.experiment_labels(pd.Series([recipe.removeprefix("text:")]), bad)


def test_domain_counts_refuse_a_recipe_with_two_domains() -> None:
    frame = pd.DataFrame(
        {"recipe": ["a", "a", "b"], "study": ["s", "s", "t"], "domain": ["x", "y", "x"]}
    )
    with pytest.raises(SystemExit, match="more than one domain"):
        export.domain_counts(frame)
    ok = frame.assign(domain=["x", "x", "y"])
    assert export.domain_counts(ok) == {
        "x": {"studies": 1, "rows": 2},
        "y": {"studies": 1, "rows": 1},
    }


def test_every_known_population_is_from_the_list() -> None:
    """population = where respondents lived, read from the source (rich, 18 Dec 2026)."""
    pop = json.loads(export.POPULATIONS_FILE.read_text())
    known = [
        k.removeprefix("text:")
        for k, v in pop["experiments"].items()
        if k.startswith("text:") and v["population"] is not None
    ]
    out = export.experiment_populations(pd.Series(known))
    assert set(out) == set(pop["populations"]) == {"UK", "US", "General"}


def test_a_recipe_recorded_unknown_exports_as_unknown() -> None:
    """Sources read and silent on the country: exported as "Unknown", never guessed; a recipe
    absent from the file still stops the export (rich, 18 Dec 2026)."""
    pop = json.loads(export.POPULATIONS_FILE.read_text())
    unknown = next(k for k in pop["unknown"] if k.startswith("text:"))
    out = export.experiment_populations(pd.Series([unknown.removeprefix("text:")]))
    assert list(out) == ["Unknown"]
    with pytest.raises(SystemExit, match="no population recorded for"):
        export.experiment_populations(pd.Series(["not_a_real_recipe"]))


def test_a_population_outside_the_list_stops_the_export(tmp_path: Path) -> None:
    pop = json.loads(export.POPULATIONS_FILE.read_text())
    recipe = next(
        k for k, v in pop["experiments"].items() if k.startswith("text:") and v["population"]
    )
    pop["experiments"][recipe]["population"] = "Wales"
    bad = tmp_path / "experiment_populations.json"
    bad.write_text(json.dumps(pop))
    with pytest.raises(SystemExit, match="population outside the list"):
        export.experiment_populations(pd.Series([recipe.removeprefix("text:")]), bad)


def test_population_counts_refuse_a_recipe_with_two_populations() -> None:
    frame = pd.DataFrame(
        {"recipe": ["a", "a", "b"], "study": ["s", "s", "t"], "population": ["UK", "US", "UK"]}
    )
    with pytest.raises(SystemExit, match="more than one population"):
        export.label_counts(frame, "population")
    ok = frame.assign(population=["UK", "UK", "US"])
    assert export.label_counts(ok, "population") == {
        "UK": {"studies": 1, "rows": 2},
        "US": {"studies": 1, "rows": 1},
    }
