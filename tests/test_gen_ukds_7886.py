"""The ukds_7886 recipes (managing minor ailments: which pharmacy, or none; the payment card).

The generator reads the 48 choice tables from the questionnaire PDF by word position
(`pdftotext -bbox`), each person's block and answers from the .sav, and writes two recipes.
These tests stop a hand edit drifting from it and check the facts the rows rest on:

- the recipes and the coded file are what the generator writes;
- every choice set's two pharmacy columns, re-read here from the PDF's LAYOUT text by character
  column (no level list, no word positions), are the generator's cells in the same order, block
  by block and set by set; the Do nothing column too;
- from the BUILT rows, each row's choice set (condition_num), its A and B factors and text, and
  its answer are what the .sav records for that person's block and that set, read here without
  the generator; the payment-card rows carry iq14a;
- the paper's Table 4 (sex, age bands, health, income, region) from the coded file and the
  .sav, and from the BUILT rows its Table 5 error components logit: every attribute
  coefficient to about three decimals, the constant, its SD, the cost coefficient its own WTP
  column implies, the WTPs and the log-likelihood its AIC implies.

The logit cannot see the condition TEXT; the layout test is what looks at that.
Tests needing the gitignored deposit or build skip on a fresh clone. Assertion messages carry
counts only: this is End User Licence data.
"""

from __future__ import annotations

import functools
import importlib.util
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_ukds_7886.py"
RAW = REPO / "data" / "raw" / "ukds_7886"
SAV = RAW / "UKDA-7886-spss" / "spss" / "spss19" / "mma_dataarchive.sav"
PDF = RAW / "UKDA-7886-spss" / "mrdoc" / "pdf" / "7886_questionnaire.pdf"
BUILT = {e: REPO / "data" / "processed" / f"ukds_7886_{e}.parquet" for e in ("dce", "wtp")}


def _load() -> Any:
    spec = importlib.util.spec_from_file_location("gen_ukds_7886", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_ukds_7886"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _load()
needs_raw = pytest.mark.skipif(not SAV.exists(), reason="ukds_7886 not downloaded")
needs_built = pytest.mark.skipif(
    not all(p.exists() for p in BUILT.values()), reason="ukds_7886 not built"
)


@functools.cache
def _sav() -> pd.DataFrame:
    import pyreadstat

    df, _ = pyreadstat.read_sav(str(SAV))
    return df


@functools.cache
def _built(e: str) -> pd.DataFrame:
    return pd.read_parquet(BUILT[e])


def _squash(s: str) -> str:
    return re.sub(r"[\s-]+", "", s)


@needs_raw
@pytest.mark.parametrize("experiment", ["dce", "wtp"])
def test_recipe_is_what_the_generator_writes(experiment: str) -> None:
    assert gen.RECIPE[experiment].read_text() == gen.dump(experiment)


@needs_raw
def test_coded_file_is_what_prep_writes() -> None:
    on_disk = pd.read_csv(RAW / gen.DATA_FILE)
    fresh = pd.read_csv(pd.io.common.StringIO(gen.prep().to_csv(index=False)))
    pd.testing.assert_frame_equal(on_disk, fresh)


@functools.cache
def _layout_sets() -> dict[tuple[int, int], dict[str, str]]:
    """(block, set) -> column -> squashed text, from `pdftotext -layout` by character column.

    Independent of the generator: no word positions and no level list. Each table's header
    line fixes the B and Do nothing columns; the label column is the first 29 characters.
    """
    txt = subprocess.run(
        ["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True, check=True
    ).stdout
    lines = txt.split("\n")
    out: dict[tuple[int, int], dict[str, str]] = {}
    block = None
    i = 0
    while i < len(lines):
        if m := re.match(r"\s*BLOCK (\d)\s*$", lines[i]):
            block = int(m.group(1))
        if (m := re.match(r"\s*Choice (\d): Please compare", lines[i])) and block:
            k = int(m.group(1))
            j = i + 1
            while "Pharmacy A" not in lines[j]:
                j += 1
            head = lines[j]
            xb, xn = head.index("Pharmacy B"), head.index("Do nothing")
            cols = {"A": "", "B": "", "N": ""}
            while True:
                j += 1
                ln = lines[j]
                cols["A"] += " " + ln[29 : xb - 8]
                cols["B"] += " " + ln[xb - 8 : xn - 3]
                cols["N"] += " " + ln[xn - 3 :]
                if ln.lstrip().startswith("Cost"):
                    break
            assert (block, k) not in out
            out[(block, k)] = {c: _squash(v) for c, v in cols.items()}
            i = j
        i += 1
    return out


@needs_raw
def test_choice_sets_match_the_layout_text() -> None:
    layout = _layout_sets()
    sets = gen.choice_sets()
    assert sorted(layout) == sorted(sets) == [(b, k) for b in range(1, 7) for k in range(1, 9)]
    bad = [
        (key, c)
        for key, s in sets.items()
        for c in "AB"
        if layout[key][c] != _squash(" ".join(s[c]))
    ]
    assert not bad, f"{len(bad)} pharmacy columns differ from the layout text: {bad[:5]}"
    nothing = _squash(" ".join(cell for _, cell in gen.DO_NOTHING))
    assert all(v["N"] == nothing for v in layout.values())


@needs_raw
def test_arm_text_is_the_set_in_column_order() -> None:
    sets = gen.choice_sets()
    arms = {a["condition_num"]: a for a in gen.arms_dce()}
    assert sorted(arms) == list(range(48))
    for (b, k), s in sets.items():
        text = arms[8 * (b - 1) + k - 1]["text"]
        a_part, b_part, n_part = text.split("\n\n")
        assert a_part.startswith("Pharmacy A\n") and b_part.startswith("Pharmacy B\n")
        assert n_part.startswith("Do nothing\n")
        for part, side in ((a_part, "A"), (b_part, "B")):
            cells = [ln.split(": ", 1)[1] for ln in part.split("\n")[1:]]
            assert tuple(cells) == s[side], (b, k, side)


@needs_raw
@needs_built
def test_rows_carry_the_savs_block_set_and_answer() -> None:
    df = _sav().set_index("serial_number")
    rows = _built("dce")
    assert len(rows) == 1049 * 8 and rows["participant_id"].nunique() == 1049
    serial = rows["participant_id"].str.extract(r"ukds7886_(\d+)$")[0].astype(float)
    block = df.loc[serial, "block"].to_numpy().astype(int)
    task = rows["task_num"].to_numpy().astype(int)
    assert (rows["condition_num"].to_numpy() == 8 * (block - 1) + task).all()
    answer = np.array(
        [df.at[s, f"choice{t + 1}_block{b}"] for s, t, b in zip(serial, task, block, strict=True)]
    )
    wrong = int((rows["response_num"].to_numpy() != answer).sum())
    assert wrong == 0, f"{wrong} answers differ from the .sav"
    assert rows.groupby("participant_id")["task_num"].apply(sorted).map(tuple).nunique() == 1


@needs_raw
@needs_built
def test_rows_factors_and_text_are_their_sets() -> None:
    rows = _built("dce").drop_duplicates("condition_num")
    sets = gen.choice_sets()
    assert len(rows) == 48
    for _, r in rows.iterrows():
        b, k = divmod(int(r["condition_num"]), 8)
        s = sets[(b + 1, k + 1)]
        for side in "AB":
            want = [gen.FACTOR_NAME.get(c, c) for c in s[side]]
            got = [r["factors"][f"{side.lower()}_{a}"] for a in gen.ATTRS]
            assert got == want, (b + 1, k + 1, side)
        block_a = "Pharmacy A\n" + "\n".join(
            f"{gen.ROW_LABEL[a]}: {c}" for a, c in zip(gen.ATTRS, s["A"], strict=True)
        )
        assert block_a in r["condition"]


@needs_raw
@needs_built
def test_payment_card_rows_carry_iq14a() -> None:
    df = _sav().set_index("serial_number")
    rows = _built("wtp")
    serial = rows["participant_id"].str.extract(r"ukds7886_(\d+)$")[0].astype(float)
    assert len(rows) == 1049 - 6
    assert (rows["response_num"].to_numpy() == df.loc[serial, "iq14a"].to_numpy()).all()
    assert set(rows["outcome_type"]) == {"decimal_amount"}
    counts = rows["response_num"].value_counts().to_dict()
    assert counts == {0: 77, 1.75: 40, 3: 99, 5: 310, 8.5: 319, 14: 126, 25: 56, 40: 13, 50: 3}


# --- the paper's Table 4 (sample) ----------------------------------------------------------
@needs_raw
def test_answer_key_table4() -> None:
    coded = pd.read_csv(RAW / gen.DATA_FILE)
    assert coded["sex"].value_counts().to_dict() == {"Female": 534, "Male": 515}
    age = 2013 - coded["year_of_birth"]
    bands = pd.cut(age, [17, 29, 44, 59, 74, 200]).value_counts().sort_index().tolist()
    assert bands == [195, 266, 242, 229, 109] and int(age.isna().sum()) == 8
    assert round(age.mean()) == 49 and round(age.std(), 1) == 18.7
    health = coded["general_health"].value_counts().to_dict()
    assert health == {"Very good": 320, "Good": 434, "Fair": 220, "Bad": 61, "Very bad": 14}
    # Table 4's own band and region names, in its order (the questionnaire says "and up to").
    income = coded["income"].value_counts().to_dict()
    assert income == {
        "Up to £5,199 per year": 52,
        "£5,200 and up to £10,399 per year": 111,
        "£10,400 and up to £15,599 per year": 108,
        "£15,600 and up to £20,799 per year": 82,
        "£20,800 and up to £25,999 per year": 103,
        "£26,000 and up to £31,199 per year": 54,
        "£31,200 and up to £36,399 per year": 54,
        "£36,400 and up to £51,999 per year": 71,
        "£52,000 and above per year": 100,
    }
    assert int(coded["income"].isna().sum()) == 314
    region = coded["region"].value_counts().to_dict()
    assert region == {
        "North East": 52,
        "North West": 121,
        "Yorkshire and Humberside": 75,
        "West Midlands": 77,
        "East Midlands": 72,
        "East of England": 108,
        "South West": 103,
        "South East": 123,
        "London": 137,
        "Wales": 48,
        "Scotland": 98,
        "Northern Ireland": 35,
    }
    # "Sixty-one percent of respondents reported always considering all attributes."
    assert round(100 * (_sav()["q16a"] == 1).mean()) == 61


@needs_raw
def test_tick_all_persona_fields_rederived() -> None:
    """Education and employment from the tick-all questions, read here from the .sav."""
    df = _sav()
    coded = pd.read_csv(RAW / gen.DATA_FILE)
    q19 = df[[f"q19_{i}" for i in range(1, 13)]].to_numpy() == 1
    degree = q19[:, 6] & ~q19[:, 10] & ~q19[:, 11]
    none_only = q19[:, 10] & (q19.sum(1) == 1)
    school_only = q19[:, :6].any(1) & ~q19[:, 6:].any(1)
    got = coded["education"].fillna("")
    assert ((got == gen.DEGREE) == degree).all()
    assert ((got == "No qualifications") == none_only).all()
    assert ((got == "Below degree level (not further distinguished)") == school_only).all()
    assert ((got == "") == ~(degree | none_only | school_only)).all()
    q23 = df[[f"q23_{i}" for i in range(1, 16)]].to_numpy() == 1
    single = q23.sum(1) == 1
    other_only = q23[:, 12:].any(1) & ~q23[:, :12].any(1)  # coded write-ins, all "Other"
    lone_unemployed = single & q23[:, 7]
    has = coded["employment"].notna().to_numpy()
    assert (has == ((single | other_only) & ~lone_unemployed)).all()
    assert int(has.sum()) == 983 and int(lone_unemployed.sum()) == 30


# --- the paper's Table 5 (error components logit) ------------------------------------------
def _effects(col: pd.Series, base: str, levels: list[str]) -> list[np.ndarray]:
    return [np.where(col == lv, 1.0, np.where(col == base, -1.0, 0.0)) for lv in levels]


def _design(f: pd.DataFrame, side: str) -> np.ndarray:
    cols = _effects(
        f[f"{side}_location"],
        "At the local shops",
        ["In a shopping centre", "In a supermarket", "Beside a Dr’s surgery"],
    )
    cols += _effects(f[f"{side}_parking"], "Definitely", ["Probably", "Unlikely", "No"])
    cols += _effects(
        f[f"{side}_staff"],
        "A pharmacist",
        ["A trained medicine counter assistant", "An untrained medicine counter assistant"],
    )
    cols.append(np.where(f[f"{side}_attitude"] == "Friendly & approachable", 1.0, -1.0))
    cols.append(np.where(f[f"{side}_questions"] == "Yes", 1.0, -1.0))
    cols.append(np.where(f[f"{side}_understanding"] == "better understanding", 1.0, -1.0))
    hours = {"5 hours": 5, "12 hours": 12, "1 day": 24, "2 days": 48}
    cols.append(f[f"{side}_wait"].map(hours).to_numpy(float))
    cols.append(f[f"{side}_cost"].str.replace("£", "").astype(float).to_numpy())
    return np.column_stack(cols)


NAMES = (
    "shopping_centre",
    "supermarket",
    "dr_surgery",
    "probably",
    "unlikely",
    "no_parking",
    "trained",
    "untrained",
    "friendly",
    "questions",
    "understanding",
    "wait",
    "cost",
)


@functools.cache
def _ecl() -> tuple[dict[str, float], float]:
    """Error components logit on the built rows: a normal constant on both pharmacies, shared
    by a person's eight choices; Gauss-Hermite quadrature (40 nodes)."""
    from numpy.polynomial.hermite_e import hermegauss
    from scipy.optimize import minimize

    rows = _built("dce")
    f = pd.DataFrame(list(rows["factors"]))
    xa, xb = _design(f, "a"), _design(f, "b")
    y = rows["response_num"].astype(int).to_numpy()
    pid = pd.factorize(rows["participant_id"])[0]
    n = pid.max() + 1
    nodes, w = hermegauss(40)
    w = w / w.sum()

    def negll(theta: np.ndarray) -> float:
        b = theta[2:]
        asc = theta[0] + np.exp(theta[1]) * nodes[None, :]
        ua, ub = (xa @ b)[:, None] + asc, (xb @ b)[:, None] + asc
        m = np.maximum(np.maximum(ua, ub), 0)
        ea, eb, en = np.exp(ua - m), np.exp(ub - m), np.exp(-m)
        chosen = np.where((y == 1)[:, None], ea, np.where((y == 2)[:, None], eb, en))
        lp = np.zeros((n, len(nodes)))
        np.add.at(lp, pid, np.log(chosen / (ea + eb + en)))
        top = lp.max(1, keepdims=True)
        return float(-(np.log((np.exp(lp - top) * w).sum(1)) + top[:, 0]).sum())

    start = np.r_[1.0, 0.5, np.zeros(xa.shape[1])]
    fit = minimize(negll, start, method="BFGS", options={"maxiter": 2000, "gtol": 1e-6})
    est = dict(zip(NAMES, fit.x[2:], strict=True))
    est |= {"asc": fit.x[0], "asc_sd": float(np.exp(fit.x[1]))}
    return est, -fit.fun


# Table 5, as printed. Base levels are minus the sum of the others.
TABLE5 = {
    "shopping_centre": -0.171,
    "supermarket": -0.080,
    "dr_surgery": 0.131,
    "probably": 0.020,
    "unlikely": -0.078,
    "no_parking": -0.089,
    "trained": 0.192,
    "untrained": -0.349,
    "friendly": 0.202,
    "questions": 0.090,
    "understanding": 0.375,
    "wait": -0.014,
}
TABLE5_WTP = {
    "asc": 38.31,
    "shopping_centre": -2.86,
    "supermarket": -1.34,
    "dr_surgery": 2.20,
    "trained": 3.22,
    "untrained": -5.84,
    "friendly": 3.38,
    "questions": 1.52,
    "understanding": 6.28,
}


@needs_built
def test_answer_key_table5_coefficients() -> None:
    est, _ = _ecl()
    off = {k: round(est[k] - v, 4) for k, v in TABLE5.items() if abs(est[k] - v) > 0.0015}
    assert not off, off
    assert abs(est["asc"] - 2.288) < 0.02
    assert abs(est["asc_sd"] - 3.892) < 0.15  # the paper simulated; quadrature here
    local = -(est["shopping_centre"] + est["supermarket"] + est["dr_surgery"])
    assert abs(local - 0.119) < 0.0015
    assert abs(-(est["trained"] + est["untrained"]) - 0.157) < 0.0015


@needs_built
def test_answer_key_table5_cost_and_wtp() -> None:
    """Table 5 prints cost as -0.081, but its own WTP column divides by 0.0597: 2.288 / 38.31
    and 0.375 / 6.28 both give 0.0597. The WTPs are what reproduce; so does the AIC's
    log-likelihood (13114.96 = 2 x 15 - 2 LL gives -6542.48; the printed -3542.479 drops a
    digit)."""
    est, ll = _ecl()
    assert abs(2.288 / 38.31 - 0.375 / 6.28) < 0.0002
    assert abs(est["cost"] - (-2.288 / 38.31)) < 0.002
    wtp = {k: est[k] / -est["cost"] for k in TABLE5_WTP}
    tol = {k: 0.1 * max(1, abs(v) / 10) for k, v in TABLE5_WTP.items()}
    off = {k: round(wtp[k] - v, 3) for k, v in TABLE5_WTP.items() if abs(wtp[k] - v) > tol[k]}
    assert not off, off
    assert abs(ll - (-(13114.96 - 2 * 15) / 2)) < 1.5


def test_ukds_source_is_kept_with_the_other_licensed_ukds_data() -> None:
    """`ukds` (the UKDS main catalogue, End User Licence) is new with this study. It must sit in
    the UK Data Service layer, leave any export made --without-ukds, count towards
    includes_ukds, and be drawn for the held-out split with the safeguarded ReShare records."""
    scripts = REPO / "scripts"
    table = (scripts / "experiments_table.py").read_text()
    assert '"ukds": "UK Data Service"' in table
    assert 'or self.source == "ukds"' in table
    export = (scripts / "export.py").read_text()
    assert '| ({"ukds"} if args.without_ukds else set())' in export
    assert '.isin(["innovation_panel", "ukds_reshare", "ukds"])' in export
    assert '"ukds": "reshare",' in (scripts / "make_splits.py").read_text()
    for e in ("dce", "wtp"):
        assert gen.recipe.__module__ and "source: ukds\n" in gen.RECIPE[e].read_text()
