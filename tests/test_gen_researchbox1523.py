"""The researchbox1523 recipes (Gąsiorowska et al., gratitude and money, Studies 2 and 3).

The generator reads the prompts and questions from the printed Qualtrics surveys and codes
the deposit's .sav files. These tests stop a hand edit drifting from it, and check the facts
the rows rest on, each from the raw deposit and not through the generator's own coding:

- the recipes and coded files are what the generator writes;
- every built row's arm and answer equal the .sav's, re-derived here with the authors'
  exclusions applied independently (VALID = 1; ach1 = 1);
- which arm saw which prompt is confirmed by what people wrote (aggregated, never printed):
  gratitude lists say "grateful"/"thankful", social-gratitude lists name people; swapping the
  arms' codes fails the check;
- Study 3's unlabelled gender codes follow Study 2's labels (1 Man, 2 Woman), from the
  same lists;
- the box's own results reproduce from the BUILT rows: Study 2's per-arm N, mean and SD of
  four scale scores to four decimals (S2.omv); Study 3's arm Ns (S3.omv) and the keep-amount's
  mean, variance and shares at 0 and 0.5 (S3.out, the Mplus run); S3.omv's own keep-amount
  mean is a different version of the column, asserted as a mismatch;
- each Study 2 column's .sav label must be one of its matrix's printed statements, and the
  check fails if two labels are swapped onto the wrong columns' answers.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_researchbox1523.py"
PROCESSED = REPO / "data" / "processed"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_researchbox1523", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_researchbox1523"] = mod  # dataclasses look their module up here
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.S2.sav.exists(), reason="researchbox1523 not fetched")
LISTS = ["gr1", "gr2", "gr3", "gr4", "gr5"]


def built(name: str) -> pd.DataFrame:
    path = PROCESSED / f"researchbox1523_{name}.parquet"
    if not path.exists():
        pytest.skip(f"researchbox1523_{name} not built")
    return pd.read_parquet(path)


def raw(name: str) -> pd.DataFrame:
    """The .sav as deposited, rows numbered, the authors' exclusion applied here."""
    df, _ = pyreadstat.read_sav(str(gen.STUDIES[name].sav))
    df.insert(0, "row", range(1, len(df) + 1))
    keep = df["VALID"] == 1 if name == "study2" else df["ach1"] == 1
    return df[keep].reset_index(drop=True)


def test_only_studies_2_and_3_have_recipes() -> None:
    got = sorted(p.stem for p in (REPO / "recipes").glob("researchbox1523_*.yaml"))
    assert got == ["researchbox1523_study2", "researchbox1523_study3"]


@needs_raw
@pytest.mark.parametrize("name", ["study2", "study3"])
def test_recipe_and_coded_file_are_what_the_generator_writes(name: str) -> None:
    study = gen.STUDIES[name]
    assert gen.recipe_path(study).read_text() == gen.render(study)
    load(gen.recipe_path(study))
    assert (gen.RAW / gen.data_file(study)).read_text() == gen.prep(study).to_csv(index=False)


# ---------------------------------------------------------------------------
# Arm and answers, re-derived from the .sav
# ---------------------------------------------------------------------------

S2_CONDITION = {"control": 0, "gratitude": 1}  # recipe order: control, gratitude
S3_CONDITION = {0: 0, 1: 1, 2: 2}  # group 0 control, 1 social, 2 abstract


def _pid(name: str, rows: pd.Series) -> pd.Series:
    return name.replace("study", "s") + "_" + rows.astype(str)


def _expected(name: str) -> pd.DataFrame:
    df = raw(name)
    if name == "study2":
        cond = df["manipulation"].map(S2_CONDITION)
        cols = gen.S2_MONEY + gen.S2_MOOD
        long = df.assign(condition_num=cond).melt(
            id_vars=["row", "condition_num"], value_vars=cols, var_name="var", value_name="ans"
        )
        long["task_num"] = long["var"].map({c: i for i, c in enumerate(cols)})
    else:
        long = df.assign(condition_num=df["group"].map(S3_CONDITION), task_num=0)
        long["ans"] = (long["DV_1"] * 100).round().astype(int)  # GBP on the slider, in pence
    long["participant"] = _pid(name, long["row"])
    return long[["participant", "condition_num", "task_num", "ans"]]


def _compare(name: str, rows: pd.DataFrame, exp: pd.DataFrame) -> None:
    got = rows.assign(participant=rows["participant_id"].str.split(":").str[-1])
    m = got.merge(exp, on=["participant", "task_num"], how="outer", indicator=True)
    assert (m["_merge"] == "both").all(), m["_merge"].value_counts()
    assert (m["condition_num_x"] == m["condition_num_y"]).all(), "arm differs"
    assert (m["response_num"].astype(int) == m["ans"].astype(int)).all(), "answer differs"


@needs_raw
@pytest.mark.parametrize("name", ["study2", "study3"])
def test_built_rows_equal_the_sav(name: str) -> None:
    rows = built(name)
    exp = _expected(name)
    assert len(rows) == len(exp) == {"study2": 323 * 22, "study3": 868}[name]
    _compare(name, rows, exp)


@needs_raw
def test_the_answer_check_catches_a_swapped_arm() -> None:
    rows = built("study2")
    exp = _expected("study2")
    exp["condition_num"] = 1 - exp["condition_num"]
    with pytest.raises(AssertionError, match="arm differs"):
        _compare("study2", rows, exp)


# ---------------------------------------------------------------------------
# What people wrote: which arm saw which prompt, and Study 3's gender codes
# ---------------------------------------------------------------------------


def _lists(df: pd.DataFrame) -> pd.Series:
    return df[LISTS].fillna("").astype(str).agg(" ".join, axis=1).str.lower()


def _share(text: pd.Series, by: pd.Series, words: str) -> dict[Any, float]:
    hit = text.str.contains(rf"\b(?:{words})\b", regex=True)
    return {k: float(v) for k, v in hit.groupby(by).mean().items()}


GRATEFUL = "grateful|thankful|gratitude|thank"
PEOPLE = "friend|friends|family|wife|husband|mom|mum|mother|dad|father|son|daughter|partner|kids"
NONPEOPLE = "health|healthy|weather|sun|sunny|god|home|food|job|nature"


def arm_text_check(rows: pd.DataFrame, name: str) -> None:
    """The arm a built row carries must be the one whose prompt the person's list answers."""
    df = raw(name)
    who = rows.groupby(rows["participant_id"].str.split(":").str[-1])["condition_num"].first()
    cond = _pid(name, df["row"]).map(who)
    text = _lists(df)
    if name == "study2":
        g = _share(text, cond, GRATEFUL)
        assert g[1] > g[0] + 0.15, f"gratitude arm does not read as grateful: {g}"
    else:
        p = _share(text, cond, PEOPLE)
        n = _share(text, cond, NONPEOPLE)
        assert p[1] > p[2] + 0.2, f"social arm does not name people: {p}"
        assert n[2] > n[1], f"abstract arm does not name things: {n}"


@needs_raw
@pytest.mark.parametrize("name", ["study2", "study3"])
def test_each_arms_prompt_is_the_one_its_lists_answer(name: str) -> None:
    arm_text_check(built(name), name)
    # and the condition text itself says what the lists show
    cond = load(gen.recipe_path(gen.STUDIES[name])).condition
    by_num = {a.condition_num: a.text for a in cond.arms}
    if name == "study2":
        assert "grateful" in by_num[1] and "grateful" not in by_num[0]
    else:
        assert "grateful to other people" in by_num[1]
        assert "does not regard other people" in by_num[2]


@needs_raw
@pytest.mark.parametrize("name", ["study2", "study3"])
def test_the_arm_text_check_catches_swapped_arms(name: str) -> None:
    rows = built(name).copy()
    swap = {0: 1, 1: 0} if name == "study2" else {0: 0, 1: 2, 2: 1}
    rows["condition_num"] = rows["condition_num"].map(swap)
    with pytest.raises(AssertionError, match="does not"):
        arm_text_check(rows, name)


def gender_check(df: pd.DataFrame, col: str) -> None:
    text = _lists(df)
    wife = _share(text, df[col], "wife|girlfriend")
    husband = _share(text, df[col], "husband|boyfriend")
    assert wife[1] > 5 * wife[2] and husband[2] > 5 * husband[1], "gender codes swapped"


@needs_raw
def test_study3_gender_codes_follow_study2s_labels() -> None:
    _, meta = pyreadstat.read_sav(str(gen.S2.sav), metadataonly=True)
    assert meta.variable_value_labels["gender"] == {
        1.0: "Man",
        2.0: "Woman",
        3.0: "Other / I prefer not to say",
    }
    gender_check(raw("study2"), "gender")
    s3 = raw("study3")
    gender_check(s3, "Gender")
    with pytest.raises(AssertionError, match="swapped"):
        gender_check(s3.assign(Gender=s3["Gender"].map({1: 2, 2: 1, 3: 3})), "Gender")
    rows = built("study3")
    persona = rows.groupby("participant_id")["persona"].first().astype(str)
    assert persona.str.contains("Man").sum() == 425 and persona.str.contains("Woman").sum() == 430


# ---------------------------------------------------------------------------
# The box's own results, from the built rows
# ---------------------------------------------------------------------------

# S2.omv "Statystyki opisowe dla grup": N, mean, SD by arm (gratitude, control).
S2_OMV = {
    "Money_importance": {1: (158, 4.1067, 0.8350), 0: (165, 4.4182, 0.8666)},
    "Economic_value_of_money": {1: (158, 6.1561, 0.9736), 0: (165, 6.0586, 1.1110)},
    "PA": {1: (158, 4.5116, 1.0811), 0: (165, 4.1677, 1.1189)},
    "NA": {1: (158, 2.5274, 1.1910), 0: (165, 2.8111, 1.1722)},
}
# Lasaleta et al. (2014) and Martin et al. (1997) as pre-registered (#103236), by statement
S2_SCORES = {
    "Money_importance": (
        [
            "Money is important to me",
            "Frankly speaking, having money is something that I value",
            "To get the most of life, people need money",
        ],
        [
            "There is more to life than money",
            "People who chase money often chase away happiness",
            "The best things in life are free",
            "Frankly speaking, having money isn't all that important to me",
        ],
    ),
    "Economic_value_of_money": (
        [
            "Things were less expensive than they are now",
            "Items seem more expensive to buy now than in the past",
            "It takes more money now to buy the same amount of goods and services than in the past",
        ],
        [],
    ),
    "PA": (["happy", "active", "ecstatic", "calm", "relaxed", "in a good mood"], []),
    "NA": (["upset", "sad", "disturbed", "tired", "sluggish", "unhappy"], []),
}


# The authors' money importance (the .sav's Money_importance, and so S2.omv) is the
# pre-registered score plus exactly 1/7 for every person: one reversed item scored 9 - x
# rather than 8 - x. Which item cannot be told (the shift is the same for everyone); the SDs
# match without it, the means with it.
AUTHORS_OFFSET = {"Money_importance": 1 / 7}


def s2_scores(rows: pd.DataFrame) -> dict[str, dict[int, tuple[int, float, float]]]:
    stmt = rows["outcome"].str.split("\n\n").str[1].str.split(" Only return ").str[0].str.strip()
    wide = rows.assign(stmt=stmt).pivot_table(
        index=["participant_id", "condition_num"], columns="stmt", values="response_num"
    )
    out = {}
    for score, (fwd, rev) in S2_SCORES.items():
        parts = [wide[s] for s in fwd] + [8 - wide[s] for s in rev]
        val = pd.concat(parts, axis=1).mean(axis=1) + AUTHORS_OFFSET.get(score, 0.0)
        by = val.groupby(level="condition_num")
        out[score] = {
            int(k): (len(v), round(float(v.mean()), 4), round(float(v.std()), 4)) for k, v in by
        }
    return out


def test_study2_reproduces_the_jamovi_table() -> None:
    assert s2_scores(built("study2")) == S2_OMV


def test_the_jamovi_check_catches_a_swapped_statement() -> None:
    rows = built("study2").copy()
    a, b = "Money is important to me", "There is more to life than money"
    swapped = rows["outcome"].str.replace(a, "@@", regex=False)
    swapped = swapped.str.replace(b, a, regex=False).str.replace("@@", b, regex=False)
    assert s2_scores(rows.assign(outcome=swapped)) != S2_OMV


# S3.out, UNIVARIATE SAMPLE STATISTICS for DV_1 (GBP): mean, variance, % at min, % at max,
# on the Mplus data file the authors' model read (Other/S3 mplus.csv, the same values as
# the .sav). Arm Ns from S3.omv; SC and AC are the Mplus dummies for social and abstract.
S3_OUT = {"mean": 0.249, "variance": 0.046, "pct_min": 33.06, "pct_max": 34.33}
S3_ARMS = {0: 293, 1: 288, 2: 287}
S3_OUT_DUMMIES = {"SC": 0.332, "AC": 0.331}


def s3_stats(pence: pd.Series) -> dict[str, float]:
    gbp = pence.astype(float) / 100
    return {
        "mean": round(float(gbp.mean()), 3),
        "variance": round(float(gbp.var(ddof=0)), 3),
        "pct_min": round(100 * float((gbp == 0).mean()), 2),
        "pct_max": round(100 * float((gbp == 0.5).mean()), 2),
    }


def test_study3_reproduces_the_mplus_keep_amount_and_arm_ns() -> None:
    rows = built("study3")
    ns = rows.groupby("condition_num")["participant_id"].nunique().to_dict()
    assert ns == S3_ARMS
    share = {"SC": round(ns[1] / 868, 3), "AC": round(ns[2] / 868, 3)}
    assert share == S3_OUT_DUMMIES
    assert s3_stats(rows["response_num"]) == S3_OUT


def test_the_mplus_check_catches_answers_in_the_wrong_unit() -> None:
    pence = built("study3")["response_num"]
    assert s3_stats(pence * 2) != S3_OUT  # a 0-1 GBP reading, the pre-registration's draft
    assert s3_stats(pence.where(pence != 50, 49)) != S3_OUT


def test_the_jamovi_file_holds_a_different_keep_amount() -> None:
    """S3.omv prints 24.8710 (SD 21.4878) at the same N; the .sav, the Mplus file and the
    rows give 24.8594 (21.4770). Asserted so the mismatch the docstring reports stays seen."""
    keep = built("study3")["response_num"].astype(float)
    got = (round(float(keep.mean()), 4), round(float(keep.std()), 4))
    assert got == (24.8594, 21.4770) and got != (24.8710, 21.4878)


# ---------------------------------------------------------------------------
# Study 2 columns are tied to statements by label, never position
# ---------------------------------------------------------------------------


@needs_raw
def test_every_study2_column_label_is_a_printed_statement() -> None:
    got = gen.s2_statements()
    assert [c for c, _, _ in got] == gen.S2_MONEY + gen.S2_MOOD
    by_col = {c: s for c, _, s in got}
    assert by_col["Q14_4"] == "The best things in life are free"  # printed first, column 4
    assert by_col["Q15_4"] == "calm" and by_col["Q15_8"] == "sad"  # labels had stray dots


@needs_raw
def test_the_label_check_fails_on_a_label_not_printed(monkeypatch: pytest.MonkeyPatch) -> None:
    real = gen.s2_label
    monkeypatch.setattr(
        gen, "s2_label", lambda meta, col: "Money is vital" if col == "Q14_1" else real(meta, col)
    )
    with pytest.raises(AssertionError):
        gen.s2_statements()


@needs_raw
def test_study3_slider_marks_and_question() -> None:
    q = gen.s3_question()
    assert q.endswith(gen.S3_QUESTION + " " + gen.S3_FORMAT)
    assert "0.50 GBP to UNICEF" in q and "UNICEF - an" in q
    assert re.search(r"\b1 GBP\b", q) is None  # the pre-registration's draft, not fielded
