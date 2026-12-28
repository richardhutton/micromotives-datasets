"""The osf_4bxg6 recipes (Levine & Schweitzer 2015, prosocial lies and trust; Studies 1a-4).

The generator writes each study's screens from its Qualtrics printout and codes the deposit's
spreadsheet. These tests stop a hand edit drifting from it, and check the facts the rows rest on
from the raw deposit, without going through the generator's coding:

- the six recipes and coded files are what the generator writes;
- every built row's arm is read back from its CONDITION TEXT (which message the partner sent,
  which payoffs they faced) and must equal that person's condition columns in the spreadsheet,
  read here with pandas; every answer must equal the spreadsheet's column for the statement the
  row's outcome names (the pass decision as 1 PASS / 2 KEEP), for every person kept;
- the article's per-arm pass rates and Ns reproduce from the built rows, and Table 2's overall
  rates from the spreadsheet;
- each check is shown to fail on a broken input.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_4bxg6.py"
PROCESSED = REPO / "data" / "processed"
STUDIES = ["1a", "1b", "2", "3a", "3b", "4"]


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_4bxg6", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_4bxg6"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.XLSX.exists(), reason="osf_4bxg6 not fetched")

# Each rated statement as the outcome quotes it -> the spreadsheet column (the codebook sheets).
STATEMENT_COL = {
    "1a": {
        "I am confident that my partner will RETURN the money.": "IamconfidentthatmypartnerwillRETURNthemoney",  # noqa: E501
        "I trust my partner to RETURN the money.": "ItrustmypartnertoRETURNthemoney",
        "Benevolent": "Benevolent",
        "Kind": "Kind",
        "Selfish": "Selfish",
    },
    "1b": {
        "I am confident that Player 2 will RETURN money.": "IamconfidentthatPlayer2willRETURNmoney",
        "I trust Player 2 to RETURN money.": "ItrustPlayer2toRETURNmoney",
        "Selfish": "Selfish",
        "Kind": "Kind",
        "Benevolent": "Benevolent",
    },
    "2": {
        "I am confident that my partner will RETURN half of the tickets.": "confidentReturn",
        "I trust my partner to RETURN half of the tickets.": "trustReturn",
        "This person has good intentions.": "GoodIntent",
        "This person is benevolent.": "Benevolent",
        "This person would not purposefully hurt others.": "NotHurtOthers",
    },
    "3a": {
        "I trust my partner to RETURN money.": "ItrustmypartnertoRETURNmoney",
        "I am confident that my partner Player will RETURN money.": "IamconfidentthatmypartnerPlayerwillRETURNmoney",  # noqa: E501
        "This person has good intentions.": "Thispersonhasgoodintentions",
        "This person would not purposefully hurt others.": "Thispersonwouldnotpurposefullyhurtothers",  # noqa: E501
        "This person is benevolent.": "Thispersonisbenevolent",
    },
    "3b": {
        "I trust my partner to RETURN HALF of money to me.": "TrustReturn",
        "I am confident that my partner will RETURN HALF of the money to me.": "ConfidentReturn",
        "This person has good intentions.": "GoodInent",
        "This person would not purposefully hurt others.": "NotHurt",
        "This person is benevolent.": "Benevolent",
    },
    "4": {
        "I am confident that my partner will return half the money.": "Confident",
        "I am willing to make myself vulnerable to my partner.": "Vulnerable",
        "I trust my partner.": "Trust",
        "This person would not purposefully hurt others.": "NotHurtOthers",
        "This person is benevolent.": "Benevolent",
    },
}
PASS = {"1a": "Pass_1", "1b": "Pass_1", "2": "Pass1", "3a": "PASS_1", "3b": "Pass1", "4": "Trust1"}


@pytest.fixture(scope="module")
def xlsx() -> dict[str, pd.DataFrame]:
    return pd.read_excel(gen.XLSX, sheet_name=None)


def built(study: str) -> pd.DataFrame:
    path = PROCESSED / f"osf_4bxg6_study{study}.parquet"
    if not path.exists():
        pytest.skip("osf_4bxg6 not built")
    rows = pd.read_parquet(path)
    return rows.assign(pid=rows["participant_id"].str.split(":", n=1).str[1])


def arm_of(study: str, condition: str) -> tuple[str, ...]:
    """What the row's condition text says the partner did, read from the words alone."""
    if study == "1a":
        m = re.search(
            r"sent you the following message:\nThe coin landed on (HEADS|TAILS)\n", condition
        )
        assert m
        return ("lie" if m.group(1) == "TAILS" else "truth",)
    if study == "1b":
        m = re.search(r"as a SENDER in EXERCISE 1:\nThe coin landed on (HEADS|TAILS)\n", condition)
        assert m
        return ("lie" if m.group(1) == "TAILS" else "truth",)
    if study == "2":
        m = re.search(r"in THE COIN FLIP GAME:\nThe coin landed on (HEADS|TAILS)\n", condition)
        assert m
        kind = "MutBen" if "The SENDER earns an amount: $2.25" in condition else "Prosoc"
        return (kind, "lie" if m.group(1) == "TAILS" else "truth")
    if study == "3a":
        m = re.search(r"Option A\n(?:.*\n){4}The SENDER receives: (\$[\d.]+)\n", condition)
        n = re.search(r"Number Game:\nThe number is (\d)\.\n", condition)
        assert m and n
        kind = "Prosocial" if m.group(1) == "$2" else "Selfish"
        return (kind, "lie" if n.group(1) == "2" else "truth")
    if study == "3b":
        lie = "The coin landed on TAILS\nThe RECEIVER chose TAILS." in condition
        truth = "The coin landed on HEADS\nThe RECEIVER chose HEADS." in condition
        assert lie != truth
        return ("lie" if lie else "truth",)
    b = condition.count("Both parties were paid according to OUTCOME B.")
    a = condition.count("Both parties were paid according to OUTCOME A.")
    assert (a, b) in {(0, 4), (4, 0)}
    return ("lie" if b == 4 else "truth",)


def expected_arms(study: str, sheet: pd.DataFrame) -> pd.DataFrame:
    """The spreadsheet's own condition columns, as the arm labels arm_of returns."""
    d = sheet.copy()
    if study == "4":
        d["pid"] = [str(i + 1) for i in range(len(d))]
        d = d[d["TG1"] == 1]
        d["arm"] = [("lie" if v == 1 else "truth",) for v in d["Plie1"]]
    else:
        d["pid"] = d["ID"].astype(int).astype(str)
    if study in ("1a", "1b"):
        d["arm"] = [("lie" if v == "Plie" else "truth",) for v in d["Condition"]]
    if study == "2":
        d["arm"] = [
            (c, "lie" if v == 1 else "truth")
            for c, v in zip(d["ChoiceSet"], d["Lie1"], strict=True)
        ]
    if study == "3a":
        # LiePsocial must agree with CONDITION x Lie; a person whose columns disagree is not built.
        agree = {
            ("Prosocial", 1): "Plie",
            ("Prosocial", 0): "Shonesty",
            ("Selfish", 1): "SLie",
            ("Selfish", 0): "Phonesty",
        }
        ok = [
            agree[(c, v)] == p
            for c, v, p in zip(d["CONDITION"], d["Lie"], d["LiePsocial"], strict=True)
        ]
        assert d.loc[[not x for x in ok], "ID"].tolist() == [57]
        d = d[ok]
        d["arm"] = [
            (c, "lie" if v == 1 else "truth") for c, v in zip(d["CONDITION"], d["Lie"], strict=True)
        ]
    if study == "3b":
        d = d[d["Condition"].isin(["ProsocialLie", "SelfishHonesty"])]
        d["arm"] = [("lie" if v == "ProsocialLie" else "truth",) for v in d["Condition"]]
    return d


def compare(study: str, rows: pd.DataFrame, sheet: pd.DataFrame) -> None:
    """Every built row's arm and answer equal the spreadsheet's, and every person is built."""
    exp = expected_arms(study, sheet).set_index("pid")
    got_arm = rows.groupby("pid")["condition"].first().map(lambda c: arm_of(study, c))
    assert set(got_arm.index) == set(exp.index), "people differ"
    assert (got_arm == exp.loc[got_arm.index, "arm"]).all(), "arm differs"
    for _, r in rows.iterrows():
        if r["task_num"] == 0:
            want = 1 if exp.at[r["pid"], PASS[study]] == 1 else 2
        else:
            m = re.search(r'Report only your answer for "(.+?)"', r["outcome"])
            assert m
            want = exp.at[r["pid"], STATEMENT_COL[study][m.group(1)]]
        assert r["response_num"] == want, f"answer differs: {study} {r['pid']} {r['task_num']}"
    # Every non-missing answer in the sheet is a row.
    n_ratings = sum(int(exp[c].notna().sum()) for c in STATEMENT_COL[study].values())
    assert len(rows) == len(exp) + n_ratings, "rows differ"


@needs_raw
def test_recipes_and_coded_files_are_what_the_generator_writes() -> None:
    names = sorted(p.stem for p in (REPO / "recipes").glob("osf_4bxg6*.yaml"))
    assert names == sorted(f"osf_4bxg6_study{s}" for s in STUDIES)
    for s in STUDIES:
        path = gen.recipe_path(s)
        assert path.read_text() == gen.render(s), path.name
        load(path)
        coded = gen.data_file(s)
        assert coded.read_text() == gen.code_study(s).to_csv(index=False), coded.name


@needs_raw
@pytest.mark.parametrize("study", STUDIES)
def test_built_rows_equal_the_spreadsheet(xlsx: dict[str, pd.DataFrame], study: str) -> None:
    compare(study, built(study), xlsx[f"Study {study}"])


@needs_raw
def test_the_check_catches_a_swapped_message_and_a_changed_answer(
    xlsx: dict[str, pd.DataFrame],
) -> None:
    rows = built("1a")
    swapped = rows["condition"].str.replace(
        "sent you the following message:\nThe coin landed on TAILS",
        "sent you the following message:\nThe coin landed on XX",
        regex=False,
    )
    swapped = swapped.str.replace(
        "sent you the following message:\nThe coin landed on HEADS",
        "sent you the following message:\nThe coin landed on TAILS",
        regex=False,
    ).str.replace("landed on XX", "landed on HEADS", regex=False)
    with pytest.raises(AssertionError, match="arm differs"):
        compare("1a", rows.assign(condition=swapped), xlsx["Study 1a"])
    changed = rows.copy()
    i = changed.index[changed["task_num"] == 3][0]
    changed.loc[i, "response_num"] = (
        8 - changed.loc[i, "response_num"] if changed.loc[i, "response_num"] != 4 else 5
    )
    with pytest.raises(AssertionError, match="answer differs"):
        compare("1a", changed, xlsx["Study 1a"])
    flipped = rows.copy()
    j = flipped.index[flipped["task_num"] == 0][0]
    flipped.loc[j, "response_num"] = 3 - flipped.loc[j, "response_num"]
    with pytest.raises(AssertionError, match="answer differs"):
        compare("1a", flipped, xlsx["Study 1a"])


@needs_raw
def test_the_check_catches_a_swapped_payoff_table(xlsx: dict[str, pd.DataFrame]) -> None:
    rows = built("2")
    bad = rows["condition"].str.replace("$2.25", "$2", regex=False)
    with pytest.raises(AssertionError, match="arm differs"):
        compare("2", rows.assign(condition=bad), xlsx["Study 2"])


# The article's pass rates (%) per arm (text and Figs. 1-6) and Ns.
PAPER_RATES = {
    "1a": ({("lie",): 56, ("truth",): 32}, 121),
    "1b": ({("lie",): 39, ("truth",): 21}, 257),
    "2": (
        {
            ("Prosoc", "lie"): 69,
            ("Prosoc", "truth"): 37,
            ("MutBen", "lie"): 59,
            ("MutBen", "truth"): 36,
        },
        293,
    ),
    # Fig. 3: altruistic intentions 47% honesty / 48% lie; selfish 26% honesty / 24% lie. The
    # built 3a leaves out one person whose condition columns disagree (311 of 312).
    "3a": (
        {
            ("Selfish", "truth"): 47,
            ("Prosocial", "lie"): 48,
            ("Prosocial", "truth"): 26,
            ("Selfish", "lie"): 24,
        },
        311,
    ),
    # Fig. 4: altruistic lie 71%, selfish honesty 28% (the two built arms of six).
    "3b": ({("lie",): 71, ("truth",): 28}, 325),
    # Study 4, trust game: prosocial lie 57%, honesty 40%, N = 262.
    "4": ({("lie",): 57, ("truth",): 40}, 262),
}


def rates_check(study: str, rows: pd.DataFrame) -> None:
    t = rows[rows["task_num"] == 0]
    arms = t["condition"].map(lambda c: arm_of(study, c))
    rates = (t["response_num"] == 1).groupby(arms).mean() * 100
    want, n = PAPER_RATES[study]
    assert len(t) == n, "N differs"
    for arm, pct in want.items():
        assert abs(rates[arm] - pct) <= 0.5 + 1e-9, f"rate differs: {study} {arm} {rates[arm]:.1f}"


@needs_raw
@pytest.mark.parametrize("study", STUDIES)
def test_the_papers_pass_rates_reproduce(study: str) -> None:
    rates_check(study, built(study))


@needs_raw
def test_the_rate_check_catches_reversed_pass_coding() -> None:
    rows = built("1b").copy()
    first = rows["task_num"] == 0
    rows.loc[first, "response_num"] = 3 - rows.loc[first, "response_num"]
    with pytest.raises(AssertionError, match="rate differs"):
        rates_check("1b", rows)


@needs_raw
def test_table_2_overall_rates_reproduce_from_the_sheets(xlsx: dict[str, pd.DataFrame]) -> None:
    table2 = {"1a": 43.8, "1b": 29.6, "2": 50.2, "3a": 36.2, "3b": 47.2}
    for s, pct in table2.items():
        assert round(xlsx[f"Study {s}"][PASS[s]].mean() * 100, 1) == pct, s


@needs_raw
def test_no_row_carries_a_check_or_a_left_out_screen() -> None:
    for s in STUDIES:
        rows = built(s)
        text = rows["condition"] + " " + rows["outcome"]
        for gone in [
            "comprehension check",
            "decision tree",
            "figure below",
            "Please wait",
            "deceived his/her partner",
            "lied about",
            "${e://",
            "randomly selected MTurk participant",
        ]:
            assert not text.str.contains(gone, regex=False).any(), (s, gone)
