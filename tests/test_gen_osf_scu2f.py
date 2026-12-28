"""The osf_scu2f recipe (RRR of Rand, Greene & Nowak 2012: public goods game, time pressure).

The generator reads the game and decision screens from the deposited .qsf and codes the five
US labs' CSVs. These tests stop a hand edit drifting from it, and check the facts the rows rest
on from the raw deposit, without going through the generator's own coding:

- the recipe and coded file are what the generator writes;
- every built row's arm and contribution equal the lab CSV's, re-read here with pandas and the
  authors' primary-analysis rules (rm.missing, rm.age) applied independently;
- which column is which arm, and the words of each arm, are confirmed by the fielded question
  text two labs' CSVs keep in their second header row (Neal, Salomon): the Q70_1 column's
  screen opens "Please make your decision as quickly as possible", the FDD_1 column's "Please
  carefully consider you decision", and both labs' game screen opens as the shared context;
- the authors' own R analysis (Scripts/Rand_Analysis.R, main, exclude=0), run on the deposit,
  is reproduced from the BUILT rows: each lab's N and mean percentage contributed per arm, to
  four decimals;
- each check is shown to fail on a broken input (swapped arms, a changed answer, swapped arm
  texts, a lab's mean off by a hundredth).

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_scu2f.py"
BUILT = REPO / "data" / "processed" / "osf_scu2f.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_scu2f", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_scu2f"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.QSF.exists(), reason="osf_scu2f not fetched")
LABS = ["Hauser", "Neal", "Salomon", "Trueblood", "Wills"]

# Rand_Analysis.R (the authors' deposited script), Rand.Analysis(type='main', exclude=0), run
# in R 28 Dec 2026 on data/raw/osf_scu2f/data/Data/<lab>_PAEX_Rand_Data.csv:
# lab -> (N time pressure, N forced delay, mean % time pressure, mean % forced delay).
AUTHORS_R = {
    "Hauser": (84, 82, 52.0774, 54.0945),
    "Neal": (81, 75, 74.2099, 69.2900),
    "Salomon": (98, 100, 62.9158, 63.1650),
    "Trueblood": (75, 68, 66.7367, 66.6029),
    "Wills": (75, 72, 48.3367, 49.7500),
}


def built() -> pd.DataFrame:
    if not BUILT.exists():
        pytest.skip("osf_scu2f not built")
    rows = pd.read_parquet(BUILT)
    pid = rows["participant_id"].str.split(":", n=1).str[1]
    return rows.assign(pid=pid, lab=pid.str.split(":").str[0])


def raw_lab(lab: str) -> pd.DataFrame:
    """A lab's CSV read with pandas, Qualtrics's second header row skipped."""
    path = gen.DATA / f"{lab}_PAEX_Rand_Data.csv"
    for enc in ("utf-8", "cp1252"):
        try:
            return pd.read_csv(path, skiprows=[1], dtype=str, encoding=enc)
        except UnicodeDecodeError:
            continue
    raise AssertionError(lab)


def second_header(lab: str) -> dict[str, str]:
    path = gen.DATA / f"{lab}_PAEX_Rand_Data.csv"
    for enc in ("utf-8", "cp1252"):
        try:
            head = pd.read_csv(path, nrows=1, dtype=str, encoding=enc, keep_default_na=False)
            return {str(k): str(v) for k, v in head.iloc[0].items()}
        except UnicodeDecodeError:
            continue
    raise AssertionError(lab)


def expected() -> pd.DataFrame:
    """Every kept person's arm (0 time pressure, 1 forced delay) and contribution."""
    out = []
    for lab in LABS:
        df = raw_lab(lab)
        n = {c: pd.to_numeric(df[c], errors="coerce") for c in ("Q70_1", "Q48", "FDD_1", "Q49")}
        bad = (n["Q70_1"].isna() != n["Q48"].isna()) | (n["FDD_1"].isna() != n["Q49"].isna())
        df, n = df[~bad], {k: v[~bad] for k, v in n.items()}
        age = 2015 - (pd.to_numeric(df["yearborn"], errors="coerce") + 1919)
        keep = age.between(18, 34)
        df, n = df[keep], {k: v[keep] for k, v in n.items()}
        tp = n["Q70_1"].notna()
        out.append(
            pd.DataFrame(
                {
                    "pid": lab + ":" + df["V1"],
                    "lab": lab,
                    "condition_num": (~tp).astype(int).values,
                    "ans": n["Q70_1"].fillna(n["FDD_1"]).values,
                }
            )
        )
    return pd.concat(out, ignore_index=True)


def compare(rows: pd.DataFrame, exp: pd.DataFrame) -> None:
    m = rows.merge(exp, on="pid", how="outer", indicator=True)
    assert (m["_merge"] == "both").all(), m["_merge"].value_counts()
    assert (m["condition_num_x"] == m["condition_num_y"]).all(), "arm differs"
    assert (m["response_num"] == m["ans"]).all(), "answer differs"


def test_only_one_recipe() -> None:
    assert sorted(p.stem for p in (REPO / "recipes").glob("osf_scu2f*.yaml")) == ["osf_scu2f"]


@needs_raw
def test_recipe_and_coded_file_are_what_the_generator_writes() -> None:
    assert gen.RECIPE.read_text() == gen.render()
    load(gen.RECIPE)
    assert (gen.RAW / gen.DATA_FILE).read_text() == gen.prep().to_csv(index=False)


@needs_raw
def test_built_rows_equal_the_lab_csvs() -> None:
    rows = built()
    exp = expected()
    assert len(rows) == len(exp) == 810
    assert rows.groupby("lab").size().to_dict() == gen.KEPT
    compare(rows, exp)


@needs_raw
def test_the_answer_check_catches_a_swapped_arm_and_a_changed_answer() -> None:
    rows, exp = built(), expected()
    with pytest.raises(AssertionError, match="arm differs"):
        compare(rows, exp.assign(condition_num=1 - exp["condition_num"]))
    changed = exp.copy()
    changed.loc[0, "ans"] = changed.loc[0, "ans"] + 1
    with pytest.raises(AssertionError, match="answer differs"):
        compare(rows, changed)


def arm_text_check(rows: pd.DataFrame) -> None:
    """Each arm's condition opens its screen as the lab's own fielded header gives it."""
    for lab in ("Neal", "Salomon"):
        h = second_header(lab)
        game = h["Intro2"].split("...")[0]
        tp = h["Q70_1"].split("...")[0]
        fd = h["FDD_1"].split("...")[0]
        assert h["Q70_1"].endswith("-Your contribution: &nbsp;"), lab
        mine = rows[rows["lab"] == lab]
        for cond, opening in ((0, tp), (1, fd)):
            text = mine.loc[mine["condition_num"] == cond, "condition"]
            assert len(text) and text.str.startswith(game).all(), f"{lab} game screen differs"
            body = text.str.split("in this interaction. ", n=1, regex=False).str[1]
            flat = body.str.replace("\n", " ", regex=False)
            assert flat.str.startswith(opening).all(), f"{lab} arm {cond} text differs"


@needs_raw
def test_each_arm_is_the_screen_its_column_was_answered_on() -> None:
    rows = built()
    arm_text_check(rows)
    texts = {a.condition_num: a.text for a in load(gen.RECIPE).condition.arms}
    assert "less than 10 seconds" in texts[0] and "at least 10 seconds" in texts[1]


@needs_raw
def test_the_arm_text_check_catches_swapped_arm_texts() -> None:
    rows = built()
    with pytest.raises(AssertionError, match="text differs"):
        arm_text_check(rows.assign(condition_num=1 - rows["condition_num"]))


def lab_results(rows: pd.DataFrame) -> dict[str, tuple[int, int, float, float]]:
    out = {}
    for lab, g in rows.groupby("lab"):
        pct = g["response_num"] / 400 * 100
        tp, fd = pct[g["condition_num"] == 0], pct[g["condition_num"] == 1]
        out[str(lab)] = (len(tp), len(fd), round(tp.mean(), 4), round(fd.mean(), 4))
    return out


def reference_check(got: dict[str, tuple[int, int, float, float]]) -> None:
    for lab, (n_tp, n_fd, m_tp, m_fd) in AUTHORS_R.items():
        g = got[lab]
        assert g[:2] == (n_tp, n_fd), f"{lab} N differs: {g[:2]}"
        assert abs(g[2] - m_tp) < 1e-4 and abs(g[3] - m_fd) < 1e-4, f"{lab} mean differs: {g}"


@needs_raw
def test_the_authors_r_analysis_reproduces_from_the_built_rows() -> None:
    reference_check(lab_results(built()))


@needs_raw
def test_the_reference_check_catches_a_mean_off_by_a_hundredth() -> None:
    got = lab_results(built())
    n_tp, n_fd, m_tp, m_fd = got["Wills"]
    got["Wills"] = (n_tp, n_fd, m_tp + 0.01, m_fd)
    with pytest.raises(AssertionError, match="Wills mean differs"):
        reference_check(got)


@needs_raw
def test_uk_labs_are_not_built_and_their_reason_is_recorded() -> None:
    rows = built()
    assert not rows["lab"].isin(["Espin", "Hernan"]).any()
    notes = load(gen.RECIPE).notes or ""
    assert "Espin" in notes and "Hernan" in notes and "pounds" in notes
