"""IP 9.40 — a petition with or without a Brexit cue, wave 16.

No published number is checked here: Butler and Fowler (2024) is not on this
machine. The answer key is the deposit itself, read independently of the
generator: the household allocation `ff_polreasoningw16` and the raw PETITION
answer, joined here from the Stata files.

Respondent values never reach a failure message: every assertion compares COUNTS
of disagreeing rows, so a failure says how many, never whose or what.

These need the UKDS deposit, which is licensed and gitignored, so they skip when
it is absent rather than failing on a fresh clone.
"""

from __future__ import annotations

import functools
import importlib.util
import sys
from collections import Counter
from pathlib import Path

import pytest

from micromotives_datasets import recipe
from micromotives_datasets.pipeline.build import build_rows
from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_ip_polreasoning.py"
RECIPE = REPO / "recipes" / "ukds_6849_polreasoning_w16.yaml"
DERIVED = REPO / "data" / "raw" / "ukds_6849" / "polreasoning_w16-derived.sav"
STATA = REPO / "data" / "raw" / "ukds_6849" / "stata" / "stata13_se"

# From the questionnaire (PETITION, wave 16), deliberately not from the recipe.
PETITION = (
    "Over 170,000 people have signed a petition to make verified ID a requirement for "
    "opening a social media account. The creators of the petition argue that removing "
    "the option of anonymous accounts would reduce cyber-bullying and online abuse."
)
CUE = (
    "This petition was popular in areas that voted {side} in the Brexit referendum, "
    "which may be due to {side} voters believing that they suffer more abuse online."
)
# ff_polreasoningw16's own labels: 1 Control, 2 Remain version, 3 Leave version.
EXPECTED = {
    1: PETITION,
    2: f"{PETITION} {CUE.format(side='Remain')}",
    3: f"{PETITION} {CUE.format(side='Leave')}",
}
QUESTION = "To what extent would you support or oppose this proposal?"

needs_deposit = pytest.mark.skipif(
    not (STATA / "p_indresp_ip.dta").exists(),
    reason="UKDS SN 6849 not present (licensed, data/raw is gitignored)",
)
needs_derived = pytest.mark.skipif(
    not DERIVED.exists(),
    reason="derived file not built — run scripts/gen_ip_polreasoning.py --write",
)


@functools.cache
def _generator():
    spec = importlib.util.spec_from_file_location("gen_ip_polreasoning", GEN)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules["gen_ip_polreasoning"] = module
    spec.loader.exec_module(module)
    return module


@functools.cache
def _rows() -> tuple:
    return tuple(build_rows(spss.read(DERIVED), recipe.load(RECIPE)))


@functools.cache
def _raw() -> dict[str, tuple[int, int]]:
    """participant_id -> (household allocation, raw PETITION code), joined here."""
    gen = _generator()
    ind = spss.read(STATA / "p_indresp_ip.dta").df[["pidp", "p_hidp", "p_petition"]]
    hh = spss.read(STATA / "p_hhsamp_ip.dta").df[["p_hidp", "p_ff_polreasoningw16"]]
    df = ind.merge(hh, on="p_hidp", how="left")
    return {
        f"ukds_6849:{gen.person_hash(int(p))}": (int(a), int(v))
        for p, a, v in zip(
            df["pidp"], df["p_ff_polreasoningw16"].fillna(-99), df["p_petition"], strict=True
        )
    }


@needs_deposit
def test_the_wording_agrees_with_the_questionnaire() -> None:
    assert _generator().wording_problems() == []


@needs_deposit
def test_the_allocation_labels_are_the_ones_the_arms_assume() -> None:
    labels = spss.read(STATA / "p_hhsamp_ip.dta").value_labels["p_ff_polreasoningw16"]
    assert (labels[1], labels[2], labels[3]) == ("Control", "Remain version", "Leave version")


@needs_deposit
def test_pidp_is_never_written_to_the_derived_file() -> None:
    frame, _ = _generator().derive()
    assert "pidp" not in frame.columns
    assert frame["person"].str.startswith("ip_").all()


@needs_derived
def test_every_rows_condition_is_its_households_allocation() -> None:
    raw = _raw()
    wrong = sum(EXPECTED.get(raw[r.participant_id][0]) != r.condition for r in _rows())
    assert wrong == 0, f"{wrong} rows carry a condition other than their allocation's"


@needs_derived
def test_every_response_is_the_raw_answer() -> None:
    raw = _raw()
    wrong = sum(raw[r.participant_id][1] != int(r.response) for r in _rows())
    assert wrong == 0, f"{wrong} rows disagree with the raw PETITION code"


@needs_derived
def test_every_allocated_answer_is_a_row_and_nothing_else_is() -> None:
    """The answer key: per-arm counts from the raw join, against the build."""
    want = Counter(a for a, v in _raw().values() if a in EXPECTED and 1 <= v <= 5)
    got = Counter(r.condition_num + 1 for r in _rows())
    assert got == want
    assert dict(want) == {1: 907, 2: 902, 3: 934}


@needs_derived
def test_the_outcome_and_scale() -> None:
    rows = _rows()
    assert {r.task_num for r in rows} == {0}
    assert all(r.outcome.startswith(QUESTION + " ") for r in rows)
    assert {(r.outcome_type, r.n_options) for r in rows} == {("ordinal_scale", 5)}
    assert {int(r.response) for r in rows} <= {1, 2, 3, 4, 5}


@needs_derived
def test_the_persona_cannot_be_matched_against_the_cue() -> None:
    """The cue says what Remain or Leave voters believe; no persona field may
    carry a side, party or ideology (CONVENTIONS, X08IVC)."""
    political = ("party_id", "ideology")
    carrying = sum(any(getattr(r.persona, f, None) for f in political) for r in _rows())
    assert carrying == 0, f"{carrying} rows carry a political persona field"
    extra = {k for r in _rows() for k in (r.persona.extra or {})}
    assert not {k for k in extra if "brexit" in k.lower() or "eu" in k.lower().split("_")}


def test_no_crt_item_is_an_outcome() -> None:
    """Needs no data: the CRT is asked before the varying sentence, in every arm."""
    rec = recipe.load(RECIPE)
    assert [o.var for o in rec.outcomes] == ["petition"]
    assert rec.condition.arms[0].text == ""
