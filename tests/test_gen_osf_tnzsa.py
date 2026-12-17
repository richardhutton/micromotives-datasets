"""The osf_tnzsa recipes (Prike, Reason, Ecker, Swire-Thompson & Lewandowsky, RSOS 2023).

The generator reads the words from the two fielded .qsf files and each person's answers from
the two anonymised exports, and writes eight recipes (per experiment: first and second belief
ratings of each statement, and the six-politician ratings after and before). These tests stop a
hand edit drifting from it and check the facts the rows rest on, reading the instrument and
the exports here without the generator:

- the recipes and the coded files are what the generator writes;
- from the BUILT rows, every answer is the export's cell for that person and item, and each
  person's conditions are their Ratio's politicians in their Ratio's order;
- from the BUILT rows, the conditions carry the .qsf's words, never a person's own rating, and
  a second block's rows carry the whole first block;
- from the BUILT rows, on the authors' 248 and 222, the paper's sample counts and its
  follow-up paired t-tests (section 3; printed to three significant figures).

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import functools
import html
import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest
import yaml

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_tnzsa.py"
RAW = REPO / "data" / "raw" / "osf_tnzsa"
PROCESSED = REPO / "data" / "processed"


def _load() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_tnzsa", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_tnzsa"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _load()
RECIPES = gen.RECIPES
needs_raw = pytest.mark.skipif(
    not (RAW / "Experiment 1 Anonymised Raw Data.csv").exists(), reason="osf_tnzsa not fetched"
)
needs_built = pytest.mark.skipif(
    not all((PROCESSED / f"osf_tnzsa_{r}.parquet").exists() for r in RECIPES),
    reason="osf_tnzsa not built",
)
PARTY = {"boles": "Con", "grayling": "Con", "phillips": "Lab", "hoey": "Lab"}
BREXIT = {"boles": "Remain", "phillips": "Remain", "grayling": "Leave", "hoey": "Leave"}


# --- independent readers -----------------------------------------------------------------------
@functools.cache
def _export(exp: str) -> pd.DataFrame:
    return pd.read_csv(RAW / f"Experiment {exp[1]} Anonymised Raw Data.csv").set_index("ID")


@functools.cache
def _qsf_text(exp: str) -> str:
    """Every question's text in the .qsf, as plain words, joined."""
    survey = json.loads(
        (RAW / f"Dissertation_Experiment_{exp[1]}_Would_I_Lie_To_You.qsf").read_text()
    )
    out = []
    for e in survey["SurveyElements"]:
        if e["Element"] == "SQ":
            h = re.sub(r"<(?:br|/?div|/?p)\b[^>]*>", " ", e["Payload"]["QuestionText"])
            h = html.unescape(re.sub(r"<[^>]+>", "", h)).replace("\xa0", " ")
            for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"'}.items():
                h = h.replace(a, b)
            out.append(re.sub(r"\s+", " ", h))
    return " ".join(out)


@functools.cache
def _built(name: str) -> pd.DataFrame:
    d = pd.read_parquet(PROCESSED / f"osf_tnzsa_{name}.parquet")
    parts = d["participant_id"].str.split(":", expand=True)
    assert (parts[0] == "osf_tnzsa").all() and (parts[1] == name[:2]).all(), name
    d["pid"] = parts[2].astype(int)
    var = {o["task_num"]: o["var"] for o in _recipe(name)["outcomes"]}
    d["var"] = d["task_num"].map(var)
    return d


@functools.cache
def _recipe(name: str) -> dict[str, Any]:
    out: dict[str, Any] = yaml.safe_load(gen.recipe_path(name).read_text())
    return out


def _authors_sample(exp: str) -> pd.Index:
    """The cleaning scripts' filters: PM and election checks, attention, Lab/Con, Remain/Leave."""
    x = _export(exp)
    pm, election = ("Q24", "Q25") if exp == "e1" else ("Q18", "Q19")
    party, brexit = ("Q11", "Q236") if exp == "e1" else ("Q230", "Q11")
    keep = (
        x[pm].eq(3)
        & x[election].eq(5)
        & x["Q239"].isin([1, 2])
        & x[party].isin([1, 2])
        & x[brexit].isin([1, 2])
    )
    return x.index[keep]


def _paired_t(a: pd.Series, b: pd.Series) -> tuple[float, int]:
    diff = (b - a).to_numpy(dtype=float)
    t = diff.mean() / (diff.std(ddof=1) / np.sqrt(len(diff)))
    return float(abs(t)), len(diff) - 1


def _sig3(x: float) -> float:
    return float(f"{x:.3g}")


# --- the recipes are what the generator writes ---------------------------------------------------
@needs_raw
def test_coded_files_are_generated() -> None:
    fresh = gen.prep()
    for exp in gen.EXPS:
        on_disk = pd.read_csv(RAW / gen.data_file(exp))
        fresh[exp].to_csv(tmp := RAW / ".fresh.csv", index=False)
        try:
            assert on_disk.equals(pd.read_csv(tmp)), exp
        finally:
            tmp.unlink()


@needs_raw
def test_recipes_are_generated() -> None:
    for name in RECIPES:
        assert gen.recipe_path(name).read_text() == gen.dump(name), name


# --- who saw what, and what they answered ------------------------------------------------------
@needs_raw
@needs_built
def test_every_answer_is_the_export_cell() -> None:
    # The outcome var names its export column through the generator's own item table; here the
    # column is re-derived from the authors' R renames (Q27_1 .. = Boles balanced True1 .. for
    # E1), so the check does not lean on the generator's matching of quoted words.
    for exp in gen.EXPS:
        x = _export(exp)
        bl = gen.politician_blocks(exp)
        for stage, attr in (("before", "rating_col"), ("after", "rerate_col")):
            b = _built(f"{exp}_belief_{stage}")
            assert len(b) == b.groupby(["pid", "task_num"]).ngroups
            col = {}
            for (pol, st), blk in bl.items():
                for k, it in blk.items.items():
                    pre = "pre" if stage == "before" else "post"
                    col[f"{pre}_{pol}_{gen.SET_CODE[st]}_{k}"] = getattr(it, attr)
            cells = [x.at[p, col[v]] for p, v in zip(b["pid"], b["var"], strict=True)]
            assert (b["response_num"].to_numpy() == np.array(cells, dtype=float)).all(), exp
            # Every answered rating cell of the export is a row.
            answered = sum(int(x[c].notna().sum()) for c in set(col.values()))
            assert answered == len(b), (exp, stage)
        for when in ("before", "after"):
            b = _built(f"{exp}_politicians_{when}")
            assert len(b) == 18 * len(x)
            assert b.groupby("pid").size().eq(18).all()


def test_r_script_column_names_agree() -> None:
    """The authors' E1 renames: Q27_1..Q34_1 are Boles balanced True1-4, Myth1-4 (pre)."""
    if not (RAW / "Experiment 1 Anonymised Raw Data.csv").exists():
        pytest.skip("osf_tnzsa not fetched")
    r = (RAW / "Data Tidying and Cleaning Script Experiment 1.R").read_text()
    m = re.search(r"BolesEvenOldNamesPre <- c\(([^)]*)\)", r)
    assert m
    old = re.findall(r'"(Q\d+_1)"', m.group(1))
    blk = gen.politician_blocks("e1")[("boles", "4/4")]
    assert old == [blk.items[k].rating_col for k in gen.STMTS]


@needs_raw
@needs_built
def test_conditions_follow_the_ratio() -> None:
    for exp in gen.EXPS:
        x = _export(exp)
        b = _built(f"{exp}_belief_after")
        f = b.assign(fac=b["factors"])
        for pid, grp in f.groupby("pid"):
            st, first, second = gen.DESIGN[exp][int(x.at[pid, "Ratio"])]
            blocks = {(r["block"], r["preceding_block"]) for r in grp["fac"]}
            assert len(blocks) == 2, pid
            (a,) = [v for v in blocks if v[1] == "none"]
            (c,) = [v for v in blocks if v[1] != "none"]
            assert a[0].startswith(first + "_" + gen.SET_NAME[st]) and c[1] == a[0], (pid, blocks)
            assert c[0].startswith(second + "_" + gen.SET_NAME[st])


# --- the words ---------------------------------------------------------------------------------
@needs_raw
@needs_built
def test_conditions_carry_the_instrument_and_no_own_rating() -> None:
    for exp in gen.EXPS:
        words = _qsf_text(exp)
        for kind in ("belief_after", "politicians_after"):
            conds = _built(f"{exp}_{kind}")["condition"].unique()
            for c in conds:
                # The fill never survives, and no digit follows "rated this question a".
                assert "${" not in c and "TotalSum" not in c
                assert not re.search(r"rated this question a ?\d", c)
                assert c.count(gen.OWN_RATING) == c.count("This is true") + c.count("This is false")
                # Every non-narration line is in the .qsf (typography aside).
                for line in c.split("\n"):
                    line = line.strip()
                    if not line or line in gen.NARRATION:
                        continue
                    if gen.OWN_RATING in line:
                        # The piped line, the fill replaced; a brace only where the .qsf has one.
                        want = f"You previously rated this question a {gen.OWN_RATING}"
                        assert re.fullmatch(re.escape(want) + r"\}? out of 5", line), line
                        continue
                    probe = line
                    for piece in re.split(r'["\']', probe):
                        piece = piece.strip(" .()}")
                        if len(piece) > 12:
                            assert piece in words, (exp, piece)


@needs_built
def test_second_block_rows_carry_the_whole_first_block() -> None:
    b = _built("e1_belief_before")
    f = b.assign(fac=b["factors"])
    second = f[f["fac"].map(lambda r: r["preceding_block"] != "none")]
    first = f[f["fac"].map(lambda r: r["preceding_block"] == "none")]
    for c in second["condition"].unique()[:20]:
        assert c.startswith(gen.READ_FIRST) and f"\n\n{gen.READ_NEXT}\n\n" in c
        # The first block's corrections and re-rate pages (one lead string serves both).
        assert c.count(gen.RERATE_LEAD) == 2
    for c in first["condition"].unique():
        assert gen.READ_NEXT not in c and gen.RERATE_LEAD not in c


# --- the answer key: the paper ------------------------------------------------------------------
def _beliefs(exp: str, kind: str) -> pd.DataFrame:
    """Per (person, politician shown): mean first and second rating of facts and of myths."""
    out = []
    for stage in ("before", "after"):
        b = _built(f"{exp}_belief_{stage}")
        parts = b["var"].str.split("_", expand=True)
        b = b.assign(pol=parts[1], type=parts[3].str[0])
        b = b[b["type"].eq(kind)]
        m = b.groupby(["pid", "pol"])["response_num"].mean().rename(stage)
        out.append(m)
    return pd.concat(out, axis=1).reset_index()


def _attitude(exp: str, measure: str) -> pd.DataFrame:
    """Per (person, politician): the rating before and after, for the two politicians shown."""
    cols = []
    for when in ("before", "after"):
        b = _built(f"{exp}_politicians_{when}")
        parts = b["var"].str.split("_", expand=True)
        b = b.assign(m=parts[0], pol=parts[2])
        cols.append(b[b["m"].eq(measure)].set_index(["pid", "pol"])["response_num"].rename(when))
    w = pd.concat(cols, axis=1).reset_index()
    x = _export(exp)
    shown = {pid: set(gen.DESIGN[exp][int(r)][1:]) for pid, r in x["Ratio"].items()}
    return w[[pol in shown[pid] for pid, pol in zip(w["pid"], w["pol"], strict=True)]]


def _with_people(exp: str, w: pd.DataFrame) -> pd.DataFrame:
    x = _export(exp)
    party_q, brexit_q = ("Q11", "Q236") if exp == "e1" else ("Q230", "Q11")
    w = w[w["pid"].isin(_authors_sample(exp))].copy()
    w["party_cong"] = [
        {1: "Con", 2: "Lab"}[int(x.at[p, party_q])] == PARTY[pol]
        for p, pol in zip(w["pid"], w["pol"], strict=True)
    ]
    w["brexit_cong"] = [
        {1: "Remain", 2: "Leave"}[int(x.at[p, brexit_q])] == BREXIT[pol]
        for p, pol in zip(w["pid"], w["pol"], strict=True)
    ]
    w["mostly"] = [gen.DESIGN[exp][int(x.at[p, "Ratio"])][0] == "4/1" for p in w["pid"]]
    return w


@needs_raw
def test_authors_sample() -> None:
    # Section 2.1: 248 (166 Labour, 82 Conservative; 173 remain, 75 leave) and 222 (161, 61;
    # 169, 53), from 394 and 395.
    for exp, n, lab, con, rem, leave in [
        ("e1", 248, 166, 82, 173, 75),
        ("e2", 222, 161, 61, 169, 53),
    ]:
        x = _export(exp).loc[_authors_sample(exp)]
        party_q, brexit_q = ("Q11", "Q236") if exp == "e1" else ("Q230", "Q11")
        assert len(x) == n
        assert (x[party_q].eq(2).sum(), x[party_q].eq(1).sum()) == (lab, con)
        assert (x[brexit_q].eq(1).sum(), x[brexit_q].eq(2).sum()) == (rem, leave)
        # ... the same people as the authors' own wide file.
        wide = pd.read_csv(RAW / f"Experiment {exp[1]} Wide Data.csv")
        assert sorted(wide["ID"]) == sorted(x.index)


@needs_raw
@needs_built
def test_e1_reproduces_the_paper() -> None:
    w = _with_people("e1", _beliefs("e1", "M"))
    # 3.1.2: myth belief fell in both, t(251) = 19.90 balanced, t(243) = 25.40 mostly myths.
    for mostly, want in ((False, (19.9, 251)), (True, (25.4, 243))):
        s = w[w["mostly"].eq(mostly)]
        t, df = _paired_t(s["before"], s["after"])
        assert (_sig3(t), df) == want, (mostly, t, df)
    # 3.2.1 voting: party-congruent t(247) = 6.47; incongruent t(247) = 1.83.
    v = _with_people("e1", _attitude("e1", "vote"))
    for cong, want in ((True, 6.47), (False, 1.83)):
        s = v[v["party_cong"].eq(cong)]
        assert _paired_t(s["before"], s["after"]) == pytest.approx((want, 247), abs=0.005)
    # 3.2.2 feelings: congruent t(247) = 5.25; incongruent t(247) = 2.60.
    f = _with_people("e1", _attitude("e1", "feelings"))
    for cong, want in ((True, 5.25), (False, 2.60)):
        s = f[f["party_cong"].eq(cong)]
        assert _paired_t(s["before"], s["after"]) == pytest.approx((want, 247), abs=0.005)
    # 3.1.3 inaccurate claims: mostly myths t(243) = 6.50, balanced t(251) = 1.29; party
    # congruent t(247) = 4.93, incongruent t(247) = 2.27.
    c = _with_people("e1", _attitude("e1", "claims"))
    for mask, want in (
        (c["mostly"], (6.50, 243)),
        (~c["mostly"], (1.29, 251)),
        (c["party_cong"], (4.93, 247)),
        (~c["party_cong"], (2.27, 247)),
    ):
        s = c[mask]
        assert _paired_t(s["before"], s["after"]) == pytest.approx(want, abs=0.005)


@needs_raw
@needs_built
def test_e2_reproduces_the_paper() -> None:
    # 3.1.1 facts: Brexit-congruent t(221) = 12.90, incongruent t(221) = 16.50.
    w = _with_people("e2", _beliefs("e2", "T"))
    for cong, want in ((True, 12.9), (False, 16.5)):
        s = w[w["brexit_cong"].eq(cong)]
        t, df = _paired_t(s["before"], s["after"])
        assert (_sig3(t), df) == (want, 221), (cong, t, df)
    # 3.1.2 myths: congruent t(221) = 18.70, incongruent t(221) = 17.60.
    w = _with_people("e2", _beliefs("e2", "M"))
    for cong, want in ((True, 18.7), (False, 17.6)):
        s = w[w["brexit_cong"].eq(cong)]
        t, df = _paired_t(s["before"], s["after"])
        assert (_sig3(t), df) == (want, 221), (cong, t, df)
    # 3.2.1 voting: Brexit-incongruent t(221) = 5.58, congruent t(221) = 1.10.
    v = _with_people("e2", _attitude("e2", "vote"))
    for cong, want in ((False, 5.58), (True, 1.10)):
        s = v[v["brexit_cong"].eq(cong)]
        assert _paired_t(s["before"], s["after"]) == pytest.approx((want, 221), abs=0.005)
    # 3.2.2 feelings: Brexit-incongruent t(221) = 6.47, congruent t(221) = 0.16.
    f = _with_people("e2", _attitude("e2", "feelings"))
    for cong, want in ((False, 6.47), (True, 0.16)):
        s = f[f["brexit_cong"].eq(cong)]
        assert _paired_t(s["before"], s["after"]) == pytest.approx((want, 221), abs=0.005)


@needs_built
def test_participant_ids_are_disjoint_across_experiments() -> None:
    # Both exports number their people from 1; the ids must not merge two people into one.
    ids = {
        e: set(
            pd.read_parquet(PROCESSED / f"osf_tnzsa_{e}_politicians_before.parquet")[
                "participant_id"
            ]
        )
        for e in gen.EXPS
    }
    assert len(ids["e1"]) == 394 and len(ids["e2"]) == 395
    assert not ids["e1"] & ids["e2"]
    for e in gen.EXPS:
        for name in RECIPES:
            if name.startswith(e):
                got = set(
                    pd.read_parquet(PROCESSED / f"osf_tnzsa_{name}.parquet")["participant_id"]
                )
                assert got <= ids[e], name


@needs_raw
@needs_built
def test_random_pages_are_narrated_as_random() -> None:
    """Read each politician block's options from the .qsf here: a page Qualtrics shuffled
    (RandomizeQuestions RandomWithXPerPage, or Advanced randomisation) must be introduced in the
    rows by a lead that says its order was random and not recorded; a page narrated with no
    such clause must carry no randomisation."""
    random_leads = {gen.RATINGS_LEAD, gen.RATINGS_LEAD_RANDOM, gen.RERATE_LEAD}
    for exp in gen.EXPS:
        survey = json.loads(
            (RAW / f"Dissertation_Experiment_{exp[1]}_Would_I_Lie_To_You.qsf").read_text()
        )
        shuffled, fixed = 0, 0
        for e in survey["SurveyElements"]:
            if e["Element"] != "BL":
                continue
            for b in e["Payload"].values() if isinstance(e["Payload"], dict) else e["Payload"]:
                d = b.get("Description", "")
                if not re.search(r"(Boles|Phillips|Grayling|Hoey)", d) or "Trash" in d:
                    continue
                opts = b.get("Options", {})
                rq = opts.get("RandomizeQuestions", "false")
                if re.search(r"4/[14]", d):  # ratings, corrections, re-rate
                    assert rq in ("RandomWithXPerPage", "Advanced"), (exp, d, rq)
                    shuffled += 1
                else:  # an intro: narrated as a single fixed screen
                    assert rq in ("false", False), (exp, d, rq)
                    adv = (opts.get("Randomization") or {}).get("Advanced", {})
                    assert not adv.get("RandomizeAll") and not adv.get("RandomSubSet"), d
                    fixed += 1
        assert (shuffled, fixed) == (24, 4), (exp, shuffled, fixed)
        # In the rows: every page lead is a random-order lead, three per block.
        for c in _built(f"{exp}_politicians_after")["condition"].unique():
            leads = [ln for ln in c.split("\n") if ln.startswith("Then you")]
            assert len(leads) == 6 and set(leads) <= random_leads, leads
            assert all("random" in ln and "not recorded" in ln for ln in leads), leads
