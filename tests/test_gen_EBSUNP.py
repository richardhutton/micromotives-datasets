"""`recipes/EBSUNP_conjoint.yaml` must stay exactly what `scripts/gen_EBSUNP.py` derives,
render the two published example screens word for word, and reproduce the authors' own
estimates from the BUILT rows.

The answer key is the authors' replication code run on their own deposit
(`1-regression_analysis.R`, Figure 1 and Figure A9: OLS AMCEs; `2-marginal_means.R`,
Figure 2: cregg marginal means), executed once in R 4.x on data_analysis.dta and pinned
below to 15 decimals, together with the rounded figures the article prints. The test
rebuilds the authors' profile-level data from the parquet alone: each choice row gives
two profiles (its factors) and which was chosen, each rating row one profile's rating.
Agreement to 1e-9 therefore checks the level recovery, the A/B (left/right) reading, the
choice coding and the rating recode at once. It cannot see the condition TEXT (ledger
114); the two example-screen tests and the level-label test are what look at that.

The data tests need the deposit and the build (gitignored), so they skip without them.
"""

from __future__ import annotations

import functools
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_EBSUNP.py"
RECIPE = REPO / "recipes" / "EBSUNP_conjoint.yaml"
RAW = REPO / "data" / "raw" / "EBSUNP"
DEPOSIT = RAW / "data_analysis.dta"
BUILT = REPO / "data" / "processed" / "EBSUNP_conjoint.parquet"

needs_deposit = pytest.mark.skipif(not DEPOSIT.exists(), reason="EBSUNP deposit not fetched")
needs_build = pytest.mark.skipif(not BUILT.exists(), reason="EBSUNP not built")


@functools.cache
def _gen():
    spec = importlib.util.spec_from_file_location("gen_EBSUNP", GEN)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules["gen_EBSUNP"] = module
    spec.loader.exec_module(module)
    return module


@functools.cache
def _derived():
    return _gen().derive()


def _codes(gen, a: dict[str, str], b: dict[str, str]) -> dict[str, dict[str, int]]:
    return {
        s: {dim: gen.code(dim, key) for dim, key in side.items()}
        for s, side in (("A", a), ("B", b))
    }


# ESM Table A6 ("Conjoint Experiment: Example"), transcribed by eye, hyphenation at line
# ends undone, curly apostrophes straightened.
ESM_A6 = (
    "| Candidate A | Candidate B\n"
    "Gender | Female | Male\n"
    "Party | Conservative | Labour\n"
    "Experience as Minister | Yes | No\n"
    "Controversy | Had an extramarital affair with a parliamentary assistant | Argued that "
    "the government should exclude certain journalists from press briefings\n"
    "Reaction | Multiple MPs from another party criticised the candidate's behaviour for "
    "damaging democracy | Multiple MPs from another party called for the candidate to be "
    "expelled from the parliamentary party on the grounds that the candidate's behaviour was "
    "damaging to democracy"
)
# Preregistration (OSF zc7b2, manipulated_variables.pdf) Table 2, transcribed the same way.
PREREG_T2 = (
    "| Candidate A | Candidate B\n"
    "Gender | Female | Male\n"
    "Party | Conservative | Labour\n"
    "Experience as Minister | Yes | No\n"
    "Controversy | Had an extramarital affair with a parliamentary assistant | Argued that "
    "the government should exclude certain journalists from press briefings\n"
    "Reaction | Multiple MPs from the candidate's own party did not react to the candidate's "
    "behaviour | Multiple MPs from another party criticised the candidate's behaviour for "
    "damaging democracy"
)
_A = {"gender": "female", "party": "conservative", "minister": "yes", "controversy": "affair"}
_B = {"gender": "male", "party": "labour", "minister": "no", "controversy": "exclude_journalists"}


def test_table_reproduces_the_appendix_example_screen() -> None:
    gen = _gen()
    codes = _codes(
        gen,
        {**_A, "actor": "another", "action": "criticized"},
        {**_B, "actor": "another", "action": "expelled"},
    )
    assert gen.table(codes) == ESM_A6


def test_table_reproduces_the_preregistration_example_screen() -> None:
    gen = _gen()
    codes = _codes(
        gen,
        {**_A, "actor": "own", "action": "none"},
        {**_B, "actor": "another", "action": "criticized"},
    )
    assert gen.table(codes) == PREREG_T2


def test_table_rejects_swapped_candidates() -> None:
    gen = _gen()
    codes = _codes(
        gen,
        {**_B, "actor": "another", "action": "expelled"},
        {**_A, "actor": "another", "action": "criticized"},
    )
    assert gen.table(codes) != ESM_A6


def test_every_level_carries_the_deposit_label_and_a_swapped_text_fails() -> None:
    gen = _gen()
    gen.check_levels()  # all 21 levels
    # Two reaction texts exchanged: each label no longer fits its text.
    action = list(gen.ACTION)
    (k1, t1, l1), (k2, t2, l2) = action[1], action[2]
    action[1], action[2] = (k1, t2, l1), (k2, t1, l2)
    with pytest.raises(ValueError):
        gen.check_levels({**gen.DIMENSIONS, "action": action})
    # Two controversies exchanged.
    ctrv = list(gen.CONTROVERSY)
    (k1, t1, l1), (k2, t2, l2) = ctrv[0], ctrv[4]
    ctrv[0], ctrv[4] = (k1, t2, l1), (k2, t1, l2)
    with pytest.raises(ValueError):
        gen.check_levels({**gen.DIMENSIONS, "controversy": ctrv})


def test_label_fit_is_on_words_in_order() -> None:
    gen = _gen()
    assert gen.label_fits_text("criticized the behavior", "criticised the candidate's behaviour")
    assert gen.label_fits_text(
        "Claimed GBP 20,000 as parliamentary expenses", gen.CONTROVERSY[5][1]
    )
    # Out of order, or a word that is absent, must not fit.
    assert not gen.label_fits_text(
        "the behavior criticized", "criticised the candidate's behaviour"
    )
    assert not gen.label_fits_text(
        "defended the behavior", "did not react to the candidate's behaviour"
    )


def test_every_row_says_its_order_was_not_recorded_and_cites_no_position() -> None:
    gen = _gen()
    codes = _codes(
        gen, {**_A, "actor": "own", "action": "none"}, {**_B, "actor": "own", "action": "none"}
    )
    for lead in (1, 2, 3):
        text = gen.render(lead, codes)
        assert text.endswith(gen.ORDER_CLAUSE)
        for word in ("first two", "series of candidates", "Finally"):
            assert word not in text


def test_two_dummies_on_one_profile_stop_the_generator() -> None:
    gen = _gen()
    row = pd.Series(dict.fromkeys(gen.CONTROVERSY_DUMMIES + gen.ACTION_DUMMIES, 0))
    assert gen._key_of(row, "controversy") == "affair"
    row["expenses"] = 1
    assert gen._key_of(row, "controversy") == "expenses"
    row["court_crisis"] = 1
    with pytest.raises(ValueError):
        gen._key_of(row, "controversy")


@needs_deposit
def test_the_recipe_is_byte_identical_to_what_the_generator_derives() -> None:
    gen = _gen()
    wide, arms, repeats = _derived()
    assert RECIPE.read_text() == gen.dump(gen.build_recipe(arms, repeats)), (
        "recipe and generator have diverged: `uv run python scripts/gen_EBSUNP.py --write`, "
        "then read the diff"
    )
    with tempfile.TemporaryDirectory() as tmp:
        fresh = Path(tmp) / "wide.dta"
        gen.write_wide(wide, fresh)
        assert gen.spss.read(fresh).df.equals(gen.spss.read(gen.WIDE).df)
    assert len(arms) == 19_866 and repeats == 0


@needs_deposit
def test_the_deposit_records_no_attribute_order() -> None:
    """The rendering clause says the order was not recorded; pin the columns that say so."""
    df, _ = _gen().read_deposit()
    assert len(df.columns) == 44
    assert not [
        c for c in df.columns if any(w in c.lower() for w in ("order", "pos", "row", "rank"))
    ]


# --- the answer key ----------------------------------------------------------------

DUMMY_OF = {
    "controversy": {
        "Argued that a politician constitutes a threat": "threat_britain",
        "Argued that the government may ignore courts": "court_crisis",
        "Argued that the government may rule without consulting Parliament": "no_parliament",
        "Argued that the government should exclude journalists": "exclude_journalists",
        "Encouraged online harassment": "online_harrasment",
        "Claimed GBP 20,000 as parliamentary expenses": "expenses",
        "Ignored multiple messages": "ignored_messages",
    },
    "actor": {"MPs from the candidate's own party": "actor_same_party"},
    "action": {
        "called for the candidate to be expelled": "expelled",
        "criticized the behavior": "criticized",
        "defended the behavior": "defended",
        "refused to work with the candidate": "refused_work",
    },
    "gender": {"Female": "female"},
    "party": {"Conservative": "conservative"},
    "minister": {"Yes": "minister"},
}
TERMS = [
    "threat_britain", "court_crisis", "no_parliament", "exclude_journalists",
    "online_harrasment", "expenses", "ignored_messages", "actor_same_party", "expelled",
    "criticized", "defended", "refused_work", "female", "conservative", "minister",
]  # fmt: skip

# 1-regression_analysis.R on data_analysis.dta: coef(lm(chosen ~ ...)), coef(lm(rating2 ~ ...)).
AMCE_CHOSEN = {
    "(Intercept)": 0.559047001076684,
    "threat_britain": 0.027364011865567,
    "court_crisis": -0.028562865322431,
    "no_parliament": 0.008252937665003,
    "exclude_journalists": 0.021370246128369,
    "online_harrasment": -0.228611982476962,
    "expenses": -0.216128227402670,
    "ignored_messages": -0.096605419726692,
    "actor_same_party": -0.017618897845476,
    "expelled": -0.073864646414674,
    "criticized": -0.029065026735800,
    "defended": 0.028144799413226,
    "refused_work": -0.057581433996953,
    "female": 0.029450845856907,
    "conservative": 0.019501040143724,
    "minister": 0.031827345274829,
}
AMCE_RATING = {
    "(Intercept)": 0.434402712351277,
    "threat_britain": 0.009921318568639,
    "court_crisis": -0.004054579233516,
    "no_parliament": 0.005950715548216,
    "exclude_journalists": 0.007128309018472,
    "online_harrasment": -0.120853729164207,
    "expenses": -0.115694210425666,
    "ignored_messages": -0.050388720507834,
    "actor_same_party": -0.009007912248939,
    "expelled": -0.030923021218832,
    "criticized": -0.015112411007504,
    "defended": 0.016593980755942,
    "refused_work": -0.024960819618877,
    "female": 0.009576408458103,
    "conservative": 0.020730353627107,
    "minister": 0.008996020678295,
}
# 2-marginal_means.R, Figure 2: cregg::mm(data, chosen ~ ..., id = ~ID), estimates.
MM = {
    ("actor", "MPs from another party"): 0.508751807709570,
    ("actor", "MPs from the candidate's own party"): 0.491254298101360,
    ("action", "called for the candidate to be expelled"): 0.455000625860558,
    ("action", "criticized the behavior"): 0.497602826141812,
    ("action", "defended the behavior"): 0.553947208368896,
    ("action", "did not react"): 0.523359778365445,
    ("action", "refused to work with the candidate"): 0.468854904886337,
    ("controversy", "Had an extramarital affair"): 0.563241504122260,
    ("controversy", "Encouraged online harassment"): 0.335422563687831,
    ("gender", "Female"): 0.513977736362263,
    ("party", "Conservative"): 0.508823383208233,
    ("minister", "Yes"): 0.515719828872749,
}


@functools.cache
def _profiles() -> pd.DataFrame:
    """The authors' profile-level data, rebuilt from the built rows only."""
    built = pd.read_parquet(BUILT, columns=["participant_id", "task_num", "response", "factors"])
    recs: dict[tuple[str, int, str], dict[str, object]] = {}
    for r in built.itertuples(index=False):
        t, k = divmod(int(r.task_num), 3)
        for side in ("A", "B"):
            rec = recs.setdefault((r.participant_id, t, side), {"ID": r.participant_id})
            for dim in _gen().ATTRS:
                level = r.factors[f"{dim}_{side}"]
                assert rec.setdefault(f"level_{dim}", level) == level  # one table per task
        answer = int(r.response)
        if k == 0:
            recs[(r.participant_id, t, "A")]["chosen"] = int(answer == 1)
            recs[(r.participant_id, t, "B")]["chosen"] = int(answer == 2)
        else:
            recs[(r.participant_id, t, "AB"[k - 1])]["rating2"] = (answer - 1) / 6
    p = pd.DataFrame(recs.values())
    for dim, dummies in DUMMY_OF.items():
        for label, col in dummies.items():
            p[col] = (p[f"level_{dim}"] == label).astype(float)
    return p


def _ols(p: pd.DataFrame, y: str) -> dict[str, float]:
    x = np.column_stack([np.ones(len(p)), p[TERMS].to_numpy()])
    beta, *_ = np.linalg.lstsq(x, p[y].to_numpy(), rcond=None)
    return dict(zip(["(Intercept)", *TERMS], beta.tolist(), strict=True))


@needs_build
def test_built_rows_hold_every_profile_once() -> None:
    p = _profiles()
    assert len(p) == 40_120 and p["ID"].nunique() == 4_012
    assert p[["chosen", "rating2"]].notna().all().all()
    assert p.groupby(["ID"]).size().eq(10).all()


@needs_build
def test_built_rows_reproduce_the_authors_amces() -> None:
    p = _profiles()
    for y, key in (("chosen", AMCE_CHOSEN), ("rating2", AMCE_RATING)):
        ours = _ols(p, y)
        for term, ref in key.items():
            assert ours[term] == pytest.approx(ref, abs=1e-9), (y, term)
    # The article's own figures (Results), in percentage points.
    ours = _ols(p, "chosen")
    printed = {
        "online_harrasment": -22.9,
        "expenses": -21.6,
        "court_crisis": -2.9,
        "threat_britain": 2.7,
        "expelled": -7.4,
        "refused_work": -5.8,
        "criticized": -2.9,
        "defended": 2.8,
        "actor_same_party": -1.8,
    }
    assert {k: round(100 * ours[k], 1) for k in printed} == printed


@needs_build
def test_built_rows_reproduce_the_authors_marginal_means() -> None:
    p = _profiles()
    for (dim, level), ref in MM.items():
        ours = p.loc[p[f"level_{dim}"] == level, "chosen"].mean()
        assert ours == pytest.approx(ref, abs=1e-9), level
    # Figure 2 as the article prints it.
    printed = {
        ("actor", "MPs from another party"): 0.51,
        ("actor", "MPs from the candidate's own party"): 0.49,
        ("action", "called for the candidate to be expelled"): 0.46,
        ("action", "refused to work with the candidate"): 0.47,
        ("action", "criticized the behavior"): 0.50,
    }
    for (dim, level), ref in printed.items():
        assert round(p.loc[p[f"level_{dim}"] == level, "chosen"].mean(), 2) == ref


@needs_build
def test_persona_matches_the_appendix_sample_table() -> None:
    """ESM Table A1: the sample's age bands and its 0.51 female share. The share is what
    fixes gender_respondent 1 as Female; the other reading would give 0.49."""
    built = pd.read_parquet(BUILT, columns=["participant_id", "persona"])
    people = built.drop_duplicates("participant_id")
    persona = people["persona"].map(lambda s: s if isinstance(s, dict) else json.loads(s))
    gender = persona.map(lambda d: d.get("gender"))
    assert round((gender == "Female").sum() / len(people), 2) == 0.51
    assert round((gender == "Male").sum() / len(people), 2) == 0.49
    ages = persona.map(lambda d: d.get("age")).astype(int)
    bands = pd.cut(ages, [17, 24, 34, 44, 54, 64, 200]).value_counts(normalize=True).sort_index()
    assert bands.round(2).tolist() == [0.12, 0.17, 0.16, 0.18, 0.15, 0.22]
