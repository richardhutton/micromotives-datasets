"""The five reshare_aberdeen_prp recipes (Bender, Allan, Powell & Theodossiou: performance-related
pay and stress, five lab experiments at the University of Aberdeen; UK Data Service ReShare
856870, 856873, 856876, 856877, 856878).

The generator reads every screen from the deposited z-Tree programs and every person's arm,
answers and persona from the deposited CSVs. These tests stop a hand edit drifting from it and
check the facts the rows rest on:

- the recipes and the coded files are what the generator writes;
- from the BUILT rows, each person's arm and every answer equal the deposit's own columns,
  joined here without the generator (z-Tree output on session and desk, the survey, the
  cortisol file's labels where the arm is only there);
- each condition carries its own payment screen, day B says "welcome back", and only threat
  sessions carry the leaderboard sentence;
- the papers: experiment 1.1's Table 1 (the 155 of the first sample) exactly, and its output
  and stress means, and experiment 2.3's Table 2 means, within what the authors' dropped
  cortisol outliers allow.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_reshare_aberdeen_prp.py"
PROCESSED = REPO / "data" / "processed"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_reshare_aberdeen_prp", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_reshare_aberdeen_prp"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
RAW = gen.RAW
needs_raw = pytest.mark.skipif(not (RAW / "856870" / "data").exists(), reason="not fetched")


def built(exp: str) -> pd.DataFrame:
    path = PROCESSED / f"reshare_aberdeen_prp_{exp}.parquet"
    if not path.exists():
        pytest.skip(f"reshare_aberdeen_prp_{exp} not built")
    df = pd.read_parquet(path)
    df["pid"] = df["participant_id"].str.split("-").str[-1].astype(int)
    return df


def answers(df: pd.DataFrame) -> pd.DataFrame:
    return df.pivot(index="pid", columns="task_num", values="response_num")


def arm_of(df: pd.DataFrame) -> pd.Series:
    arm = df.groupby("pid")["condition_num"].agg(set)
    assert arm.map(len).eq(1).all()
    return arm.map(lambda s: next(iter(s)))


def check_column(got: pd.Series, want: pd.Series) -> None:
    """Built answers equal the deposit's, where the deposit has a valid one."""
    want = want.reindex(got.index)
    both = got.notna()
    assert (got[both].to_numpy() == want[both].to_numpy()).all()


# --- generated files -----------------------------------------------------------------------------


@pytest.mark.parametrize("exp", gen.EXPERIMENTS)
def test_recipe_is_generated(exp: str) -> None:
    if not (RAW / "856870" / "doc").exists():
        pytest.skip("z-Tree programs not fetched")
    assert gen.path(exp).read_text() == gen.render(exp)


@needs_raw
@pytest.mark.parametrize("exp", gen.EXPERIMENTS)
def test_coded_file_is_generated(exp: str) -> None:
    on_disk = pd.read_csv(RAW / f"reshare_aberdeen_prp_{exp}.csv")
    fresh = gen.prep(exp)
    tmp = RAW / f".fresh_{exp}.csv"
    fresh.to_csv(tmp, index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


# --- the screens ----------------------------------------------------------------------------------


def test_rtf_and_plain_text() -> None:
    rtf = (
        "{\\rtf {\\colortbl;\\red0\\green0\\blue0;} \\fs28 \\b One. \\line \\par "
        "\\cf2 Two\r\nthree.\\cf1 }"
    )
    assert gen.rtf_text(rtf) == "One.\n\nTwo three."
    # A lone \line is a break too (the practice round's bullets).
    assert (
        gen.rtf_text("{\\rtf \\b Rules: \\line - one \\line - two\\b0}")
        == "Rules:\n\n- one\n\n- two"
    )
    assert gen.plain_text("A wrapped\r\nline.\r\n\r\nNext  one. ") == "A wrapped line.\n\nNext one."


@needs_raw
def test_screens_read_from_the_programs() -> None:
    x11 = gen.x11_texts()
    assert x11[("A", 0)].startswith("Hello and welcome to the Scottish Experimental")
    assert x11[("B", 0)].startswith("Hello and welcome back to the Scottish Experimental")
    assert x11[("A", 0)].endswith("any extra for more than 10 correct answers.")
    assert "£0.20 (20 pence)." in x11[("A", 1)] and "£5 if you" not in x11[("A", 1)]
    _, stakes = gen.x2x_texts("stakes")
    assert "£0.60 (60 pence)." in stakes[2] and "£0.20" not in stakes[2]
    _, penalty = gen.x2x_texts("penalty")
    assert "£0.10 (10 pence) will be deducted" in penalty[2]
    x23 = gen.x23_texts()
    for (contract, threat), text in x23.items():
        assert (gen.LEADERBOARD in text) == bool(threat)
        assert ("£0.20 (20 pence)." in text) == bool(contract)
    x12 = gen.x12_texts()
    assert x12[0].index("hypothetically paid by a minimum") < x12[0].index("by the number")
    assert x12[1].index("hypothetically paid by the number") < x12[1].index("a minimum")
    assert x12[0].endswith("40 | £5 | £8")
    # Nothing that depends on the person's own answers reaches a condition.
    for text in [*x11.values(), *stakes.values(), *penalty.values(), *x23.values()]:
        assert "You have hit" not in text and "Your rank" not in text and "<" not in text


@needs_raw
def test_each_row_carries_its_session_screens() -> None:
    df = built("crossover")
    texts = gen.x11_texts()
    for (cond, task), cell in df.groupby(["condition_num", "task_num"])["condition"]:
        day, contract = ("A", cond) if task < 5 else ("B", 1 - cond)
        assert set(cell) == {texts[(day, contract)]}, (cond, task)
    df = built("set")
    x23 = gen.x23_texts()
    arms = dict(enumerate(sorted(gen.SET_SEQ_N)))
    for (cond, task), cell in df.groupby(["condition_num", "task_num"])["condition"]:
        contract, first_threat = arms[cond] // 10, arms[cond] % 10
        threat = first_threat if task < 8 else 1 - first_threat
        assert set(cell) == {x23[(contract, threat)]}, (cond, task)


# --- arms and answers from the deposit, joined here ----------------------------------------------


@needs_raw
def test_crossover_from_the_deposit() -> None:
    df = built("crossover")
    d = RAW / "856870" / "data"
    perf = pd.concat(
        [
            pd.read_csv(d / "exp1.1_performance_data1A-4A.csv")[
                ["session", "player_id", "prp_group", "total"]
            ],
            pd.read_csv(d / "exp1.1_performance_data1B-17B.csv")[
                ["session", "player_id", "prp_group", "total"]
            ],
        ]
    )
    s = pd.read_csv(d / "exp1.1_survey.csv").merge(
        perf, left_on=["Session", "Desk"], right_on=["session", "player_id"]
    )
    s["day"] = s["Session"].str[-1]
    a = s[s["day"].eq("A")].set_index("Subject")
    b = s[s["day"].eq("B")].set_index("Subject")
    arm = arm_of(df)
    assert (arm == a["prp_group"].reindex(arm.index)).all()
    wide = answers(df)
    for i in range(4):
        check_column(wide[i].dropna(), a[f"q2_{i + 1}"])
        check_column(wide[5 + i].dropna(), b[f"q2_{i + 1}"])
    check_column(wide[4].dropna(), a["total"])
    check_column(wide[9].dropna(), b["total"])
    # Day A of sessions 1A-4A is not built (program not deposited); their day B is.
    early = a.index[a["Session"].isin(["1A", "2A", "3A", "4A"])]
    assert len(early) == 44 and wide.reindex(early)[[0, 1, 2, 3, 4]].isna().all().all()
    assert wide[4].notna().sum() == 155 - 44
    assert wide[9].notna().sum() == 144


@needs_raw
@pytest.mark.parametrize("exp,tag,dep", [("stakes", "2.1", "856876"), ("penalty", "2.2", "856877")])
def test_between_subjects_from_the_deposit(exp: str, tag: str, dep: str) -> None:
    df = built(exp)
    d = RAW / dep / "data"
    s = (
        pd.read_csv(d / f"exp{tag}_survey.csv")
        .merge(
            pd.read_csv(d / f"exp{tag}_performance.csv")[
                ["session", "player_id", "prp_group", "total"]
            ],
            left_on=["Session", "Desk"],
            right_on=["session", "player_id"],
        )
        .set_index("Subject")
    )
    arm = arm_of(df)
    assert (arm == s["prp_group"].reindex(arm.index)).all()
    assert arm.value_counts().to_dict() == s["prp_group"].value_counts().to_dict()
    wide = answers(df)
    for i in range(4):
        check_column(wide[i].dropna(), s[f"q2_{i + 1}"])
        assert not wide[i].eq(5).any()  # "Care not to answer" is never an answer
    check_column(wide[4].dropna(), s["total"])
    assert wide[4].notna().sum() == len(s)


@needs_raw
def test_set_from_the_deposit() -> None:
    df = built("set")
    d = RAW / "856878" / "data"
    s = pd.read_csv(d / "exp2.3_survey.csv").merge(
        pd.read_csv(d / "exp2.3_performance.csv")[["Session", "Desk", "prp_group", "total"]],
        on=["Session", "Desk"],
    )
    cort = pd.read_csv(d / "exp2.3_cortisol.csv").drop_duplicates(["Subject", "Session"])
    s = s.merge(cort[["Subject", "Session", "PRP"]], on=["Subject", "Session"])
    s["threat"] = s["PRP"].str.endswith("_Exp").astype(int)
    first = s[s["Order"].eq("First")].set_index("Subject")
    second = s[s["Order"].eq("Second")].set_index("Subject")
    seqs = sorted(gen.SET_SEQ_N)
    arm = arm_of(df).map(lambda n: seqs[n])
    want = 10 * first["prp_group"] + first["threat"]
    assert (arm == want.reindex(arm.index)).all()
    wide = answers(df)
    for i in range(7):
        check_column(wide[i].dropna(), first[f"q2_{i + 1}"])
        check_column(wide[8 + i].dropna(), second[f"q2_{i + 1}"])
    check_column(wide[7].dropna(), first["total"])
    check_column(wide[15].dropna(), second["total"])
    # The two whose contract changed at the return have no second session here.
    moved = second.index[second["prp_group"] != first["prp_group"].reindex(second.index)]
    assert len(moved) == 2 and wide.reindex(moved)[list(range(8, 16))].isna().all().all()


@needs_raw
def test_selection_from_the_deposit() -> None:
    df = built("selection")
    d = RAW / "856873" / "data"
    s2 = pd.read_csv(d / "exp1.2_survey2.csv", encoding="cp1252")
    s2["session"] = s2["Session"].str.extract(r"(\d+)")[0].astype(int)
    pm = pd.read_csv(d / "exp1.2_performance_main.csv")
    m = s2.merge(
        pm[["session", "player_id", "prp_group"]],
        left_on=["session", "Desk"],
        right_on=["session", "player_id"],
    ).set_index("Subject")
    s1 = pd.read_csv(d / "exp1.2_survey1.csv", encoding="cp1252").set_index("Subject")
    arm = arm_of(df)
    assert (
        arm == s1["Practice_PRP"].map({"PRP_first": 1, "nonPRP_first": 0}).reindex(arm.index)
    ).all()
    got = answers(df)[0]
    assert (got == (m["prp_group"] + 1).reindex(got.index)).all()
    assert len(got) == 152  # 155 choices less the 3 the lab's own record contradicts


# --- the papers -----------------------------------------------------------------------------------


def persona(df: pd.DataFrame) -> pd.DataFrame:
    p = df.drop_duplicates("pid").set_index("pid")["persona"].map(json.loads)
    return pd.DataFrame(
        {
            "gender": p.map(lambda x: x["gender"] or x["sex"]),
            **{
                k: p.map(lambda x, k=k: x["extra"].get(k))
                for k in ("year_of_study", "age_band", "area_of_study")
            },
        }
    )


@needs_raw
def test_crossover_table_1_first_sample() -> None:
    """Allan et al. (2021) Table 1, 'First Sample' (155), to its printed decimal place. The
    built rows hold 154 people (one has no row: day A unbuildable, no day B arm), so the
    shares are taken over the coded file's 155, whose persona and arm the rows carry."""
    coded = pd.read_csv(RAW / "reshare_aberdeen_prp_crossover.csv")
    assert len(coded) == 155

    def share(col: str, value: str) -> float:
        return round(100 * coded[col].eq(value).sum() / 155, 1)

    assert share("gender", "Female") == 52.3  # printed 52.2: 81/155 = 52.26
    assert share("gender", "Male") == 47.7
    assert [share("year_of_study", y) for y in ("1st", "2nd", "3rd", "4th", "Other")] == [
        25.2,
        21.3,
        18.1,
        23.9,
        11.6,
    ]
    assert [share("age_band", a) for a in ("18-20", "21-23", "24-26", "27-29", "30 or older")] == [
        42.6,
        41.3,
        6.5,
        2.6,
        7.1,
    ]
    assert [
        share("area_of_study", a)
        for a in (
            "Business school",
            "Arts and Social Sciences",
            "Life Sciences",
            "Physical Sciences",
        )
    ] == [16.1, 45.2, 14.2, 23.9]
    assert round(100 * coded["first_prp"].mean(), 1) == 45.8
    # and the built rows carry the same persona and arm
    df = built("crossover")
    p = persona(df)
    ids = coded.set_index(coded["id"].str.split("-").str[-1].astype(int))
    assert (p["gender"] == ids["gender"].reindex(p.index)).all()
    assert (arm_of(df) == ids["first_prp"].reindex(p.index)).all()


@needs_raw
def test_crossover_paper_means() -> None:
    """Output 18.89 (PRP) v 16.33 (fixed), and Table 2's stress means 3.24 v 2.73 on 1-5,
    on the authors' 137 after seven cortisol outliers; here every built row, so within 0.6."""
    df = built("crossover")
    contract = df["condition_num"].where(df["task_num"] < 5, 1 - df["condition_num"])
    out = df[df["task_num"].isin([4, 9])].groupby(contract)["response_num"].mean()
    assert abs(out[1] - 18.89) < 0.6 and abs(out[0] - 16.33) < 0.6 and out[1] > out[0]
    stress = df[df["task_num"].isin([0, 5])].groupby(contract)["response_num"].mean()
    assert abs(stress[1] - 3.24) < 0.3 and abs(stress[0] - 2.73) < 0.3 and stress[1] > stress[0]


@needs_raw
def test_set_table_2() -> None:
    """Andelic et al. (2023) Table 2, 206 people after nine
    cortisol outliers; here all 218, so each mean within 0.12."""
    df = built("set")
    seqs = sorted(gen.SET_SEQ_N)
    seq = df["condition_num"].map(lambda n: seqs[n])
    contract = seq // 10
    threat = (seq % 10).where(df["task_num"] < 8, 1 - seq % 10)
    item = df["task_num"] % 8
    # Items 0-5 are scored 0-3 in the paper (our code less one); arithmetic skill (6) keeps
    # its 1-5 coding ("1 ('very good') to 5 ('very poor')", section 2.3).
    score = df["response_num"] - item.lt(6).astype(int)
    means = score.groupby([item, contract, threat]).mean()
    table = {  # item: (PRP low, PRP high, fixed low, fixed high)
        0: (1.26, 1.52, 1.13, 1.55),
        1: (1.02, 1.07, 0.82, 1.12),
        2: (2.19, 2.35, 2.04, 2.14),
        3: (1.71, 1.87, 1.56, 1.82),
        4: (0.87, 1.12, 0.86, 1.18),
        5: (1.52, 1.61, 1.60, 1.74),
        6: (2.56, 2.72, 2.64, 2.74),
    }
    for i, (pl, ph, fl, fh) in table.items():
        for c, t, want in ((1, 0, pl), (1, 1, ph), (0, 0, fl), (0, 1, fh)):
            assert abs(means[(i, c, t)] - want) < 0.12, (i, c, t, means[(i, c, t)], want)
