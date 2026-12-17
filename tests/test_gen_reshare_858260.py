"""The reshare_858260 recipes (Ta, Van Landeghem & Tsuchiya, Health Economics 2024: the SIPHER-7
equivalent-income discrete choice experiment; two waves, one recipe each).

The generator reads every word, and the fourteen cells of each of the 1,200 screens, from the
fielded Qualtrics file, and each person's ten answers from the deposit's workbook. These tests
stop a hand edit drifting from it and check the facts the rows rest on:

- the recipes and the coded files are what the generator writes;
- the explanation page, the table's row labels and the question are the qsf's, read here with
  this file's own code, and the fixed words cite no position or count;
- from the BUILT rows, every person's ten screens, parsed back out of the condition TEXT, with
  their answers, are what the authors' own route gives: the workbook's `choice_N` merged by
  task number with the authors' design files and recoded as their do-file does (code written
  out here, not imported);
- from the BUILT rows, every intact row of the authors' analysis file (the deposited .dta is
  truncated after row 91,198; see below) is one of that person's alternatives, with its
  attributes, income and choice;
- the article's sample sizes, from the built persona and participant ids: 3,362 and 3,533 with
  a household size; P1 = P2 = 1,185; C1 = 2,177; C2 = 2,348;
- the readme's model, `clogit pchoice i.Phy i.Men i.Lon lnY i.Em i.Hou i.Saf if wave==1,
  group(csid)`, fitted on the built wave-1 rows, equals the same fit on the authors' route,
  pinned (Newton-Raphson, this file).

UKDS safeguarded data: no assertion here compares a persona or response value in a way that
would print it; failures report counts.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import functools
import html
import importlib.util
import itertools
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_reshare_858260.py"
RAW = REPO / "data" / "raw" / "reshare_858260"
DATA = RAW / "bundle" / "858260_bundle" / "TheMainDCEDataFiles" / "3. The main DCE data files"
XLSX = DATA / "SIPHER7-Personal-6-1-1.xlsx"
ANALYSIS = DATA / "20022023-full-reshaped-income-equi-Pool-exc_w2-desstat-testweights_P1C1-C2.dta"
QSF = (
    RAW
    / "bundle"
    / "858260_bundle"
    / "TheMainSurveyDevelopment"
    / "2.3 The main survey development"
    / "SIPHER7-6-1-1-Main_Survey_Oct2020.qsf"
)
BUILT = {w: REPO / "data" / "processed" / f"reshare_858260_w{w}.parquet" for w in (1, 2)}


def _load() -> Any:
    spec = importlib.util.spec_from_file_location("gen_reshare_858260", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_reshare_858260"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _load()
needs_raw = pytest.mark.skipif(not XLSX.exists(), reason="reshare_858260 not fetched")
needs_built = pytest.mark.skipif(
    not all(p.exists() for p in BUILT.values()), reason="reshare_858260 not built"
)

N_PEOPLE = {1: 3373, 2: 3557}

# The do-file's recodes of the design files' codes (`replace Phy=1 if PhyH==5`, ...), and the
# words each recoded level shows on screen (the qsf's loop tables; the article's Table 1).
DO_RECODE = {
    "PhyH": {5: 1, 1: 2, 2: 3, 3: 4, 4: 5},
    "MenH": {5: 1, 1: 2, 2: 3, 3: 4, 4: 5},
    "Lone": {3: 1, 1: 2, 2: 3},
    "Emp": {6: 1, 1: 2, 2: 3, 3: 4, 4: 5, 5: 6},
    "Hous": {3: 1, 1: 2, 2: 3},
    "Safe": {3: 1, 1: 2, 2: 3},
}
FREQ5 = ["None of the time", "Little of the time", "Some of the time", "Most of the time"]
FREQ5 += ["All of the time"]
WORDS = {
    "You accomplish less because of physical health:": ("Phy", FREQ5),
    "You accomplish less because of emotional problems:": ("Men", FREQ5),
    "You feel lonely and isolated from others:": (
        "Lon",
        ["Hardly ever", "Some of the time", "Often"],
    ),
    "Your employment situation is:": (
        "Em",
        [
            "Full-time employed",
            "Part-time employed",
            "Job-seeking",
            "Full-time education/ training/ apprenticeship",
            "Taking care of a family member with chronic illness or disability",
            "Not working, and not looking for paid employment",
        ],
    ),
    "Your home is in a reasonable state of repair, has reasonable facilities (cooking/washing) "
    "and provides reasonable warmth:": ("Hou", ["All true", "Partly true", "Not true"]),
    "You are concerned about the safety of the neighbourhood you live in:": (
        "Saf",
        ["Hardly ever", "Some of the time", "All the time"],
    ),
}
INCOME_LABEL = "Disposable income of your household is:"
ATTR = ("Phy", "Men", "Lon", "Em", "Hou", "Saf")


@functools.cache
def _built(w: int) -> pd.DataFrame:
    return pd.read_parquet(BUILT[w])


@functools.cache
def _sheet(name: str) -> pd.DataFrame:
    df = pd.read_excel(XLSX, sheet_name=name)
    if "wave" in df:
        df = df[df["wave"].notna()].reset_index(drop=True)
    return df


def _squash(s: str) -> str:
    return re.sub(r"\s+", "", s)


@functools.cache
def _qsf_text() -> str:
    """Every question text and loop cell of the qsf, tags stripped, no whitespace at all."""
    q = json.loads(QSF.read_text(encoding="utf-8"))
    parts = []
    for e in q["SurveyElements"]:
        if e["Element"] == "SQ":
            parts.append(e["Payload"].get("QuestionText", ""))
    raw = " ".join(parts).replace("&nbsp;", " ")
    return _squash(html.unescape(re.sub(r"<[^>]+>", " ", raw)))


# --- the recipes are what the generator writes ------------------------------------------------


@needs_raw
@pytest.mark.parametrize("w", [1, 2])
def test_coded_file_is_generated(w: int) -> None:
    on_disk = pd.read_csv(RAW / gen.DATA_FILE[w])
    fresh = gen.prep(w)
    fresh.to_csv(tmp := RAW / f".fresh_w{w}.csv", index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


@needs_raw
@pytest.mark.parametrize("w", [1, 2])
def test_recipe_is_generated(w: int) -> None:
    assert gen.RECIPE[w].read_text() == gen.dump(w)


# --- the words ---------------------------------------------------------------------------------


@needs_raw
def test_fixed_words_are_the_qsfs() -> None:
    t = _qsf_text()
    for para in gen.INTRO.split("\n"):
        assert _squash(para.removeprefix("- ")) in t, para[:40]
    assert _squash(gen.QUESTION + gen.SAME) in t
    for label in [*WORDS, INCOME_LABEL]:
        assert _squash(label) in t, label
    # The dropped closing sentence is the page's own.
    assert _squash(gen.INTRO_DROPPED) in t


def test_fixed_words_cite_no_position_or_count() -> None:
    text = gen.template_text() + " " + gen.OUTCOME_QUESTION
    assert not re.search(r"\b(?:task|choice|scenario|question|page)\s+#?\d", text, re.I)
    for banned in ("ten ", "10 ", "next page", "previous", "practice", "{{", "Before we go on"):
        assert banned not in text, banned
    assert gen.template_text().count("\n\nA\n- ") == 1
    assert gen.template_text().count("\n\nB\n- ") == 1


# --- the rows: the condition text says what the deposit recorded ---------------------------------

_INCOME = re.compile(r"£([\d,]+)/month or £[\d,]+/week")


def _scenarios(condition: str) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """(Phy, Men, Lon, Em, Hou, Saf, Inc) for A and for B, read from the condition text."""
    blocks = condition.split("\n\n")
    assert blocks[-2].startswith("A\n") and blocks[-1].startswith("B\n")
    out = []
    for block in blocks[-2:]:
        got: dict[str, int] = {}
        for line in block.split("\n")[1:]:
            assert line.startswith("- ")
            label, value = line[2:].rsplit(": ", 1)
            label += ":"
            if label == INCOME_LABEL:
                m = _INCOME.fullmatch(value)
                assert m
                got["Inc"] = int(m.group(1).replace(",", ""))
            else:
                name, levels = WORDS[label]
                got[name] = levels.index(value) + 1
        assert len(got) == 7
        out.append(tuple(got[a] for a in (*ATTR, "Inc")))
    return out[0], out[1]


def _response_ids(w: int) -> dict[str, str]:
    """Built participant id -> the person's ResponseID in wave `w`, from the workbook: a
    wave-2 person the authors count in both waves (`repeat` = 1) carries the wave-1 id."""
    df = _sheet(f"WAVE{w}")
    if w == 1:
        return {f"reshare_858260:{r}": r for r in df["ResponseID"]}
    w1 = _sheet("WAVE1")
    rc = _sheet("recontacted")
    old = dict(zip(rc["New id_wave 2"], rc["Old id_wave 1"], strict=True))
    w1_by_panel = w1.drop_duplicates("recid", keep=False).set_index("recid")["ResponseID"]
    out = {}
    for r in df.itertuples(index=False):
        pid = w1_by_panel[old[r.recid]] if r.repeat == 1 else r.ResponseID
        out[f"reshare_858260:{pid}"] = r.ResponseID
    return out


@functools.cache
def _authors_route(w: int) -> dict[str, Counter[tuple[Any, ...]]]:
    """The do-file's stages 1-3: each person's answered `choice_N`, merged on (task, alt) with
    the design file for N's income variant, recoded. ResponseID -> Counter of (A, B, answer)."""
    design: dict[tuple[int, int], tuple[int, ...]] = {}
    for v in range(1, 11):
        d = pd.read_stata(DATA / f"201025-Soft-launch-design-income{v}.dta")
        for r in d.itertuples(index=False):
            codes = tuple(DO_RECODE[c][int(getattr(r, c))] for c in DO_RECODE)
            design[(int(r.dce_task), int(r.alt))] = (*codes, int(r.Inc))
    df = _sheet(f"WAVE{w}")
    cols = [c for c in df.columns if re.fullmatch(r"choice_\d+", str(c))]
    out: dict[str, Counter[tuple[Any, ...]]] = {}
    for _, r in df.iterrows():
        tasks: Counter[tuple[Any, ...]] = Counter()
        for c in cols:
            if pd.notna(r[c]):
                n = int(c.split("_")[1])
                tasks[(design[(n, 1)], design[(n, 2)], int(r[c]))] += 1
        out[r["ResponseID"]] = tasks
    return out


@functools.cache
def _built_tasks(w: int) -> dict[str, Counter[tuple[Any, ...]]]:
    rid = _response_ids(w)
    out: dict[str, Counter[tuple[Any, ...]]] = {}
    for r in _built(w).itertuples(index=False):
        a, b = _scenarios(r.condition)
        out.setdefault(rid[r.participant_id], Counter())[(a, b, int(r.response_num))] += 1
    return out


@needs_raw
@needs_built
@pytest.mark.parametrize("w", [1, 2])
def test_every_persons_screens_and_answers_are_the_authors_route(w: int) -> None:
    ours, theirs = _built_tasks(w), _authors_route(w)
    assert len(ours) == N_PEOPLE[w]
    assert set(ours) == set(theirs)
    mismatched = sum(ours[k] != theirs[k] for k in ours)
    assert mismatched == 0
    assert all(sum(c.values()) == 10 for c in ours.values())


@functools.cache
def _analysis_file() -> pd.DataFrame:
    """The authors' analysis file. The deposited copy is TRUNCATED: from row 91,198 on, every
    numeric cell reads 0 and every string is empty (pandas and pyreadstat agree that the file
    ends early; its value-label table cannot be read). The intact rows are kept. Their
    `csid` is `egen group(ResponseID dce_task)`, so (csid - 1) // 10 indexes the sorted
    ResponseIDs: checked on every intact row against its own ResponseID."""
    cols = ["ResponseID", "dce_task", "alt", "pchoice", "csid", "wave", "hhsize"]
    cols += [*ATTR, "Inc"]
    d = pd.io.stata.StataReader(ANALYSIS).read(convert_categoricals=False, columns=cols)
    assert len(d) == 138600
    intact = d["wave"].ne(0)
    assert intact.sum() == 91198 and intact.iloc[:91198].all() and not intact.iloc[91198:].any()
    d = d.iloc[:91198].copy()
    everyone = sorted([*_sheet("WAVE1")["ResponseID"], *_sheet("WAVE2")["ResponseID"]])
    by_csid = [everyone[(int(c) - 1) // 10] for c in d["csid"]]
    assert (pd.Series(by_csid, index=d.index) == d["ResponseID"]).all()
    return d


@needs_raw
@needs_built
def test_built_rows_hold_every_intact_row_of_the_authors_analysis_file() -> None:
    d = _analysis_file()
    ours: dict[str, Counter[tuple[Any, ...]]] = {}
    for w in (1, 2):
        for rid, tasks in _built_tasks(w).items():
            c = ours.setdefault(rid, Counter())
            for (a, b, answer), n in tasks.items():
                c[(1, a, int(answer == 1))] += n
                c[(2, b, int(answer == 2))] += n
    theirs: dict[str, Counter[tuple[Any, ...]]] = {}
    for r in d.itertuples(index=False):
        key = (int(r.alt), tuple(int(getattr(r, a)) for a in (*ATTR, "Inc")), int(r.pchoice))
        theirs.setdefault(r.ResponseID, Counter())[key] += 1
    missing = sum(sum((theirs[k] - ours.get(k, Counter())).values()) for k in theirs)
    assert missing == 0
    assert sum(sum(c.values()) for c in theirs.values()) == 91198


# --- the article's samples ----------------------------------------------------------------------


@functools.cache
def _with_hhsize(w: int) -> set[str]:
    df = _built(w).drop_duplicates("participant_id")
    has = df["persona"].map(lambda p: json.loads(p).get("household_size") is not None)
    return set(df.loc[has, "participant_id"])


@needs_built
def test_built_rows_reproduce_the_articles_sample_sizes() -> None:
    both = set(_built(1)["participant_id"]) & set(_built(2)["participant_id"])
    assert len(both) == 1185  # P1 = P2
    assert len(_with_hhsize(1)) == 3362 and len(_with_hhsize(2)) == 3533
    assert len(_with_hhsize(1) - both) == 2177  # C1
    assert len(_with_hhsize(2) - both) == 2348  # C2
    assert both <= _with_hhsize(1) and both <= _with_hhsize(2)


@needs_built
def test_every_row_is_a_two_option_unordered_choice() -> None:
    for w in (1, 2):
        b = _built(w)
        assert len(b) == 10 * N_PEOPLE[w]
        assert (b["outcome_type"] == "binary_unordered").all() and (b["n_options"] == 2).all()
        assert b["outcome"].str.startswith(gen.OUTCOME_QUESTION).all()
        assert set(b["task_num"]) == set(range(10))
        assert not b.duplicated(["participant_id", "condition", "outcome"]).any()
        assert (b["experiment"] == f"w{w}").all() and (b["source"] == "ukds_reshare").all()


@needs_built
def test_factors_name_what_the_text_says() -> None:
    """A structured factor must agree with the words beside it."""
    for w in (1, 2):
        bad = 0
        for r in _built(w).itertuples(index=False):
            blocks = r.condition.split("\n\n")[-2:]
            for side, block in zip("AB", blocks, strict=True):
                values = [line.rsplit(": ", 1)[1] for line in block.split("\n")[1:]]
                names = [r.factors[f"{a}_{side}"] for a in gen.ATTRS]
                bad += values != names
        assert bad == 0


# --- the answer key: the readme's conditional logit, wave 1 ---------------------------------------

# Newton-Raphson on the pairwise conditional logit (P(A) = logistic(b'(x_A - x_B))), the
# readme's `clogit pchoice i.Phy i.Men i.Lon lnY i.Em i.Hou i.Saf if wave==1, group(csid)` on
# the authors' route (workbook + design files), sample = wave-1 people with a household size
# (lnY missing otherwise). lnY = ln(Inc / sqrt(hhsize)); within a pair the household size
# cancels. Baselines: the best level; full-time employed. Run 17 Dec 2026.
CLOGIT_W1 = {
    "Phy2": -0.11564797492558915,
    "Phy3": -0.13541569778087906,
    "Phy4": -0.4787613177730702,
    "Phy5": -0.837245878879986,
    "Men2": -0.14008335150585646,
    "Men3": -0.21514211537631991,
    "Men4": -0.6564820767727215,
    "Men5": -0.876932539680527,
    "Lon2": -0.18632496539622767,
    "Lon3": -0.5913735156538956,
    "lnY": 1.2821540753749268,
    "Em2": 0.03289398839715566,
    "Em3": -0.2825874102484195,
    "Em4": -0.18431647953224423,
    "Em5": -0.7547088388463223,
    "Em6": -0.22076875967237913,
    "Hou2": -0.23500468718410603,
    "Hou3": -0.6958588676887458,
    "Saf2": -0.291231687740865,
    "Saf3": -0.5993561702609146,
}
CLOGIT_W1_N_GROUPS = 33620


def _design_row(codes: tuple[int, ...]) -> list[float]:
    phy, men, lon, em, hou, saf, inc = codes
    row = [float(phy == k) for k in range(2, 6)] + [float(men == k) for k in range(2, 6)]
    row += [float(lon == k) for k in (2, 3)] + [float(np.log(inc))]
    row += [float(em == k) for k in range(2, 7)]
    row += [float(hou == k) for k in (2, 3)] + [float(saf == k) for k in (2, 3)]
    return row


def _clogit(tasks: list[tuple[tuple[int, ...], tuple[int, ...], int]]) -> dict[str, float]:
    d = np.array([np.subtract(_design_row(a), _design_row(b)) for a, b, _ in tasks])
    y = np.array([float(ans == 1) for _, _, ans in tasks])
    beta = np.zeros(d.shape[1])
    for _ in range(100):
        p = 1 / (1 + np.exp(-d @ beta))
        hess = (d * (p * (1 - p))[:, None]).T @ d
        step = np.linalg.solve(hess, d.T @ (y - p))
        beta += step
        if np.abs(step).max() < 1e-13:
            break
    return dict(zip(CLOGIT_W1, beta.tolist(), strict=True))


def _w1_hhsize_ids() -> set[str]:
    df = _sheet("WAVE1")
    return set(df.loc[df["hhsize"] > 0, "ResponseID"])


@needs_raw
def test_authors_route_gives_the_pinned_clogit() -> None:
    keep = _w1_hhsize_ids()
    tasks = [t for rid, c in _authors_route(1).items() if rid in keep for t in c.elements()]
    assert len(tasks) == CLOGIT_W1_N_GROUPS
    fit = _clogit(tasks)
    for name, ref in CLOGIT_W1.items():
        assert fit[name] == pytest.approx(ref, abs=1e-8), name


@needs_raw
@needs_built
def test_built_rows_reproduce_the_clogit() -> None:
    keep = {f"reshare_858260:{r}" for r in _w1_hhsize_ids()}
    assert keep == _with_hhsize(1)
    tasks = []
    for r in _built(1).itertuples(index=False):
        if r.participant_id in keep:
            a, b = _scenarios(r.condition)
            tasks.append((a, b, int(r.response_num)))
    assert len(tasks) == CLOGIT_W1_N_GROUPS
    fit = _clogit(tasks)
    for name, ref in CLOGIT_W1.items():
        assert fit[name] == pytest.approx(ref, abs=1e-8), name
    # The directions the article reports: worse levels cost more, income helps, part-time
    # employment is preferred to full-time.
    assert fit["lnY"] > 0 and fit["Em2"] > 0
    for stem, top in (("Phy", 5), ("Men", 5), ("Lon", 3), ("Hou", 3), ("Saf", 3)):
        series = [0.0] + [fit[f"{stem}{k}"] for k in range(2, top + 1)]
        assert all(x > y for x, y in itertools.pairwise(series)), stem
