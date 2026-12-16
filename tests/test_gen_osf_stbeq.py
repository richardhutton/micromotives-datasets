"""The osf_stbeq recipes (Liu, Altay & Mercier, Climatic Change 2022: being green or being nice).

The generator reads the words from the two fielded UK .qsf files and each person's answers from
the two UK exports, and writes three recipes (E1 bleak statement, E2 judging the sharer of an
accusatorial statement, E3 sharing it). These tests stop a hand edit drifting from it and check
the facts the rows rest on, reading the instrument and the exports here without the generator:

- the recipes and the coded files are what the generator writes;
- from the BUILT rows, every condition is the .qsf's lead sentence and statement for that
  block, and every block's statement reaches exactly one condition;
- from the BUILT rows, each person's arm(s) are their export's FL_339_DO, and every answer is
  the display position of the option whose .qsf RecodeValue the export stored (likeable and
  friendly are stored reversed);
- from the BUILT rows, the paper's UK results: Negativity and commitment means and SDs (E1 on
  the authors' 199, with t(197); E2 on all 200), Sharing (E3), and the sample descriptions,
  including the paper's swapped E2 lines.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import csv
import functools
import html
import importlib.util
import io
import json
import re
import sys
import zipfile
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_stbeq.py"
RAW = REPO / "data" / "raw" / "osf_stbeq"
PROCESSED = REPO / "data" / "processed"


def _load() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_stbeq", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_stbeq"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _load()
EXPS = ("e1_bleak", "e2_accusatory", "e3_share")
needs_raw = pytest.mark.skipif(not (RAW / "E2+E3_UK.qsf").exists(), reason="osf_stbeq not fetched")
needs_built = pytest.mark.skipif(
    not all((PROCESSED / f"osf_stbeq_{e}.parquet").exists() for e in EXPS),
    reason="osf_stbeq not built",
)


# --- independent readers -----------------------------------------------------------------------
def _norm(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def _text(h: str) -> str:
    """Screen text: a block element (div, p, br) breaks the line; an inline one (span,
    strong) sits inside a word or beside a quote mark and adds nothing."""
    h = re.sub(r"<(?:br|/?div|/?p)\b[^>]*>", " ", h)
    return _norm(html.unescape(re.sub(r"<[^>]+>", "", h)))


@functools.cache
def _qsf(name: str) -> tuple[dict[str, dict[str, Any]], dict[str, list[dict[str, Any]]]]:
    """(export tag -> question payload, block description -> its questions in order)."""
    survey = json.loads((RAW / name).read_text())
    by_qid = {
        e["Payload"]["QuestionID"]: e["Payload"]
        for e in survey["SurveyElements"]
        if e["Element"] == "SQ"
    }
    by_block: dict[str, list[dict[str, Any]]] = {}
    for e in survey["SurveyElements"]:
        if e["Element"] == "BL":
            for b in e["Payload"].values() if isinstance(e["Payload"], dict) else e["Payload"]:
                qs = [
                    by_qid[x["QuestionID"]]
                    for x in b.get("BlockElements", [])
                    if x["Type"] == "Question"
                ]
                by_block[b["Description"]] = qs
    return {p["DataExportTag"]: p for p in by_qid.values()}, by_block


def _position(payload: dict[str, Any], stored: int) -> int:
    """1-based display position of the option whose RecodeValue is `stored`."""
    order = [str(c) for c in payload["ChoiceOrder"]]
    recode = {int(v): k for k, v in payload["RecodeValues"].items()}
    return order.index(recode[stored]) + 1


def _tsv(path: Path) -> list[list[str]]:
    return list(csv.reader(io.StringIO(path.read_bytes().decode("utf-16")), delimiter="\t"))


@functools.cache
def _export_e1() -> pd.DataFrame:
    rows = _tsv(gen.EXPORT_E1)
    keep = [
        c
        for c in rows[0]
        if c in {"ResponseId", "FL_339_DO", "Q7", "Duration (in seconds)"} or re.match(r"C[CB]_", c)
    ]
    idx = [rows[0].index(c) for c in keep]
    return pd.DataFrame([[r[i] for i in idx] for r in rows[3:]], columns=keep)


@functools.cache
def _export_e23() -> pd.DataFrame:
    rows = _tsv(gen.EXPORT_E23)
    return pd.DataFrame(rows[1:], columns=rows[0])


def _strict_xlsx_rows(path: Path) -> list[dict[str, str]]:
    """The authors' E1 analysis file (Strict OOXML, which openpyxl cannot read), as rows of
    column letter -> cell text."""
    import xml.etree.ElementTree as ET

    z = zipfile.ZipFile(path)
    ns = "{http://purl.oclc.org/ooxml/spreadsheetml/main}"
    shared = [
        "".join(t.text or "" for t in si.iter(f"{ns}t"))
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(f"{ns}si")
    ]
    out = []
    for row in ET.fromstring(z.read("xl/worksheets/sheet1.xml")).iter(f"{ns}row"):
        cells: dict[str, str] = {}
        for c in row.findall(f"{ns}c"):
            v = c.find(f"{ns}v")
            text = "" if v is None else (v.text or "")
            col = re.sub(r"\d", "", c.get("r", ""))
            cells[col] = shared[int(text)] if c.get("t") == "s" else text
        out.append(cells)
    return out


def _authors_e1_dropped() -> set[str]:
    """ResponseIds in the export that the authors' 199-row analysis file does not hold, matched
    on duration and all eight rating cells."""
    rows = _strict_xlsx_rows(RAW / "Data_E1_UK.xlsx")
    header = rows[0]
    col = {v: k for k, v in header.items()}
    keys = ["Duration (in seconds)", "CC_Judg", "CC_Lkbl", "CC_Frdl", "CC_ProE",
            "CB_Judg", "CB_Lkbl", "CB_Frdl", "CB_ProE"]  # fmt: skip
    people = [r for r in rows[1:] if r.get(col["Participants"], "").isdigit()]
    assert len(people) == 199
    theirs = sorted(tuple(r.get(col[k], "") for k in keys) for r in people)
    ex = _export_e1()
    ours = {
        rid: tuple(rec[k] for k in keys)
        for rid, rec in ex.set_index("ResponseId").to_dict("index").items()
    }
    remaining = list(theirs)
    dropped = set()
    for rid, key in ours.items():
        if key in remaining:
            remaining.remove(key)
        else:
            dropped.add(rid)
    assert not remaining
    return dropped


@functools.cache
def _built(exp: str) -> pd.DataFrame:
    return pd.read_parquet(PROCESSED / f"osf_stbeq_{exp}.parquet")


def _pid(df: pd.DataFrame) -> pd.Series:
    return df["participant_id"].str.split(":", n=1).str[1]


# --- the recipes are what the generator writes ---------------------------------------------------
@needs_raw
def test_coded_files_are_generated() -> None:
    fresh = gen.prep()
    for exp in EXPS:
        on_disk = pd.read_csv(RAW / gen.data_file(exp))
        fresh[exp].to_csv(tmp := RAW / ".fresh.csv", index=False)
        try:
            assert on_disk.equals(pd.read_csv(tmp)), exp
        finally:
            tmp.unlink()


@needs_raw
def test_recipes_are_generated() -> None:
    for exp in EXPS:
        assert gen.recipe_path(exp).read_text() == gen.dump(exp), exp


# --- the words ---------------------------------------------------------------------------------
STIM_BLOCKS = {
    # experiment -> {condition_num: block description}
    "e1_bleak": {0: "Climate_Change", 1: "Climate_Breakdown"},
    "e2_accusatory": {
        0: "Rich_NoJudg_Perception", 1: "Rich_Judg_Perception",
        2: "Agriculture_NoJudg_Perception", 3: "Agriculture_Judg_Perception",
        4: "Government_NoJudg_Perception", 5: "Government_Judg_Perception",
    },
    "e3_share": {
        0: "Rich_NoJudg_Share", 1: "Rich_Judg_Share",
        2: "Agriculture_NoJudg_Share", 3: "Agriculture_Judg_Share",
        4: "Government_NoJudg_Share", 5: "Government_Judg_Share",
    },
}  # fmt: skip
QSF_OF = {"e1_bleak": "E1_UK.qsf", "e2_accusatory": "E2+E3_UK.qsf", "e3_share": "E2+E3_UK.qsf"}


@needs_raw
@needs_built
def test_each_condition_is_its_blocks_screen() -> None:
    for exp, blocks in STIM_BLOCKS.items():
        _, by_block = _qsf(QSF_OF[exp])
        text = _built(exp).groupby("condition_num")["condition"].agg(set)
        assert set(text.index) == set(blocks), exp
        for num, block in blocks.items():
            (cond,) = text[num]
            stim = by_block[block][0]
            assert stim["QuestionType"] == "DB"
            assert cond == _text(stim["QuestionText"]), (exp, block)
        assert len({next(iter(t)) for t in text}) == len(blocks), exp  # all distinct
        # Nothing of the sequence or the mechanics reaches a row.
        for cond in {next(iter(t)) for t in text}:
            assert "several statements" not in cond and "Scenario" not in cond


@needs_raw
@needs_built
def test_outcome_wording_is_the_qsf() -> None:
    _, by_block = _qsf(QSF_OF["e2_accusatory"])
    built = _built("e2_accusatory")
    items = by_block["Rich_Judg_Perception"][1:]
    stem, first = _text(items[0]["QuestionText"]).split(": ", 1)
    assert stem == "Would you think that"
    want = [first] + [_text(p["QuestionText"]) for p in items[1:]]
    got = built[built["condition_num"].eq(1)].sort_values("task_num")["outcome"].unique()[:5]
    for g, w in zip(got, want, strict=True):
        assert g.startswith(f"Would you think that:\n{w} Only return"), g
    share = _built("e3_share")["outcome"].unique()
    for p in by_block["Rich_Judg_Share"][1:]:
        assert any(o.startswith(_text(p["QuestionText"]) + " Only return") for o in share)


# --- who saw what, and what they answered ------------------------------------------------------
@needs_raw
@needs_built
def test_e1_arms_and_answers_are_the_export() -> None:
    ex = _export_e1().set_index("ResponseId")
    tags, _ = _qsf("E1_UK.qsf")
    built = _built("e1_bleak").assign(pid=lambda d: _pid(d))
    assert built["pid"].nunique() == 200 and len(built) == 800
    arm = built.groupby("pid")["condition_num"].agg(set)
    assert (arm.map(len) == 1).all()
    want = ex.loc[arm.index, "FL_339_DO"].map({"Climate_Change": 0, "Climate_Breakdown": 1})
    assert (arm.map(min) == want).all()
    suffix = {0: "Judg", 1: "Lkbl", 2: "Frdl", 3: "ProE"}
    for r in built.itertuples():
        col = f"{'CC' if r.condition_num == 0 else 'CB'}_{suffix[r.task_num]}"
        assert int(r.response_num) == _position(tags[col], int(ex.at[r.pid, col])), (r.pid, col)


@needs_raw
@needs_built
def test_e23_arms_and_answers_are_the_export() -> None:
    ex = _export_e23().set_index("Participants")
    _, by_block = _qsf("E2+E3_UK.qsf")
    for exp, kind, items in [
        ("e2_accusatory", "Perc", ["Jdgm", "Lkbl", "Frnd", "Crtc", "ProE"]),
        ("e3_share", "Shr", ["NSM", "SM"]),
    ]:
        built = _built(exp).assign(pid=lambda d: _pid(d))
        assert built["pid"].nunique() == 200 and len(built) == 200 * 3 * len(items)
        version = {"FL_419": 1, "FL_426": 0, "FL_466": 1, "FL_471": 0}
        for pid, conds in built.groupby("pid")["condition_num"].agg(set).items():
            v = version[ex.at[pid, "FL_339_DO"]]
            assert conds == {v, 2 + v, 4 + v}, pid  # three topics, one version
        # Each answer: the export's cell, through that block's own .qsf RecodeValues.
        topics = ["Rich", "Agri", "Gov"]
        blocks = STIM_BLOCKS[exp]
        for r in built.itertuples():
            topic, item = topics[r.task_num // len(items)], items[r.task_num % len(items)]
            ver = "Judg" if r.condition_num % 2 else "NJudg"
            col = f"{topic}_{ver}_{kind}_{item}"
            page = by_block[blocks[r.condition_num]][1:]
            payload = page[r.task_num % len(items)]
            assert int(r.response_num) == _position(payload, int(ex.at[r.pid, col])), (r.pid, col)


@needs_raw
def test_likeable_and_friendly_are_stored_reversed() -> None:
    # The fact the coded files rest on, read from the instrument: "Not at all" is stored 6.
    for name in ("E1_UK.qsf", "E2+E3_UK.qsf"):
        tags, _ = _qsf(name)
        for tag, p in tags.items():
            if re.search(r"_(Lkbl|Frdl|Frnd)$", tag) and p.get("RecodeValues"):
                assert _position(p, 6) == 1 and _position(p, 1) == 6, tag
            if re.search(r"_(Judg|Jdgm|Crtc|ProE|NSM|SM)$", tag) and p.get("RecodeValues"):
                assert _position(p, 1) == 1 and _position(p, 6) == 6, tag


# --- the answer key: the paper's UK results ---------------------------------------------------
def _wide(exp: str) -> pd.DataFrame:
    """One row per (person, condition), the built answers as columns by item."""
    b = _built(exp).assign(pid=lambda d: _pid(d))
    per = 4 if exp == "e1_bleak" else (5 if exp == "e2_accusatory" else 2)
    b["item"] = b["task_num"] % per
    w = b.pivot_table(
        index=["pid", "condition_num"], columns="item", values="response_num", aggfunc="first"
    )
    return w.reset_index()


def _m_sd(s: pd.Series) -> tuple[float, float]:
    return round(float(s.mean()), 2), round(float(s.std()), 2)


def _pooled_t(a: pd.Series, b: pd.Series) -> float:
    na, nb = len(a), len(b)
    sp = np.sqrt(((na - 1) * a.var() + (nb - 1) * b.var()) / (na + nb - 2))
    return round(float((a.mean() - b.mean()) / (sp * np.sqrt(1 / na + 1 / nb))), 2)


@needs_raw
@needs_built
def test_e1_reproduces_the_paper() -> None:
    # The authors' 199: the export less the one row their analysis file lacks, the paper's
    # "one participant who failed the attention check".
    dropped = _authors_e1_dropped()
    assert len(dropped) == 1
    q7 = _export_e1().set_index("ResponseId").loc[list(dropped), "Q7"].str.lower()
    assert "attention" not in q7.iloc[0]
    w = _wide("e1_bleak")
    assert len(w) == 200
    w = w[~w["pid"].isin(dropped)]
    assert len(w) == 199
    # E1_UK.R: Negativity = (Judg + Lkbl + Frdl)/3 on the STORED codes, Lkbl/Frdl reversed.
    w["neg"] = (w[0] + (7 - w[1]) + (7 - w[2])) / 3
    ctrl, bleak = w[w["condition_num"].eq(0)], w[w["condition_num"].eq(1)]
    assert _m_sd(ctrl["neg"]) == (2.83, 0.70) and _m_sd(bleak["neg"]) == (3.44, 0.99)
    assert _m_sd(ctrl[3]) == (4.12, 1.09) and _m_sd(bleak[3]) == (4.73, 1.10)
    assert _pooled_t(ctrl["neg"], bleak["neg"]) == -5.08  # t(197) = -5.08
    assert _pooled_t(ctrl[3], bleak[3]) == -3.91  # t(197) = -3.91
    # The sample: 199 participants (144 women, MAge = 38.94, SD = 12.29).
    p = _built("e1_bleak").assign(pid=lambda d: _pid(d)).drop_duplicates("pid")
    p = p[~p["pid"].isin(dropped)]
    persona = p["persona"].map(json.loads)
    assert sum(x["gender"] == "Female" for x in persona) == 144
    assert _m_sd(persona.map(lambda x: x["age"])) == (38.94, 12.29)


@needs_built
def test_e2_reproduces_the_paper() -> None:
    w = _wide("e2_accusatory")
    w["neg"] = (w[0] + (7 - w[1]) + (7 - w[2]) + w[3]) / 4  # E2+E3_UK.R, four items
    ctrl, acc = w[w["condition_num"] % 2 == 0], w[w["condition_num"] % 2 == 1]
    assert len(ctrl) == len(acc) == 300
    assert _m_sd(acc["neg"]) == (3.74, 0.87) and _m_sd(ctrl["neg"]) == (3.19, 0.85)
    assert _m_sd(ctrl[4]) == (4.23, 1.24) and _m_sd(acc[4]) == (4.13, 1.20)
    # The paper prints this sample under E2 US ("140 women, MAge = 36.72, SD = 12.33"): its
    # two E2 participant paragraphs are swapped; the results above are its UK results.
    p = _built("e2_accusatory").drop_duplicates("participant_id")["persona"].map(json.loads)
    assert len(p) == 200 and sum(x["gender"] == "Female" for x in p) == 140
    assert _m_sd(p.map(lambda x: x["age"])) == (36.72, 12.33)


@needs_built
def test_e3_reproduces_the_paper() -> None:
    w = _wide("e3_share")
    w["share"] = (w[0] + w[1]) / 2  # Share_general = (SM + NSM)/2
    ctrl, acc = w[w["condition_num"] % 2 == 0], w[w["condition_num"] % 2 == 1]
    assert _m_sd(ctrl["share"]) == (3.11, 1.34) and _m_sd(acc["share"]) == (2.69, 1.35)
    # "No UK participants failed the attention check (159 women, MAge = 35.36, SD = 11.66)":
    # one age typed 278 is blank here (the authors read 27), so 199 ages and a mean of 35.40.
    p = _built("e3_share").drop_duplicates("participant_id")["persona"].map(json.loads)
    ages = p.map(lambda x: x["age"])
    assert len(p) == 200 and sum(x["gender"] == "Female" for x in p) == 159
    assert ages.isna().sum() == 1 and _m_sd(ages.dropna()) == (35.40, 11.67)
    assert _m_sd(pd.concat([ages.dropna(), pd.Series([27])])) == (35.36, 11.66)
