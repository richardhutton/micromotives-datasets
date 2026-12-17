"""The reshare_854092 recipe (Cram & Moore, University of Edinburgh: belief in nine Brexit claims
before and after a fact-check, and trust in the fact-check's sources; UK Data Service ReShare).

The generator reads the fixed words from the survey docx and each person's piped conclusion and
explanation from the Qualtrics exports. These tests stop a hand edit drifting from it and check
the facts the rows rest on:

- the recipe and the coded file are what the generator writes;
- the claims, questions, source lines and trust grid are the docx's, read here with this file's
  own code, and no row carries "Finally" or a claim number;
- from the BUILT rows, every row's claim, conclusion, explanation, source line and answer are the
  export's for that person, read here without the generator;
- the answer key, from the BUILT rows, for every wave-2 person linked to the authors' processed
  file (linked here, independently): their S level, conclusion and explanation codes (bar the
  authors' own two declared slips), age and gender; and the authors' mean belief shift by
  conclusion level and by source level over those people. The authors' file holds no source
  trust for wave 2, so the trust rows are checked against the export only.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import functools
import html
import importlib.util
import re
import sys
import zipfile
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_reshare_854092.py"
RAW = REPO / "data" / "raw" / "reshare_854092"
SURVEY = RAW / "854092_FactCheckingSurveyBlank.docx"
WAVE = [RAW / f"854092_FactCheckingRawDataWave{w}Complete.csv" for w in (1, 2)]
PROCESSED = RAW / "854092_FactCheckingProcessedDataAllWavesComplete.csv"
BUILT = REPO / "data" / "processed" / "reshare_854092.parquet"


def _load() -> Any:
    spec = importlib.util.spec_from_file_location("gen_reshare_854092", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_reshare_854092"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _load()
needs_raw = pytest.mark.skipif(not PROCESSED.exists(), reason="reshare_854092 not fetched")
needs_built = pytest.mark.skipif(not BUILT.exists(), reason="reshare_854092 not built")

NAMES = ["accounts", "money", "pay", "chicken", "jobs", "davis", "euratom", "ireland", "exports"]
# The export's question columns per source block, claim by claim: (before, after). Read off the
# docx's block order here, not imported.
BLOCKS = {
    "S1": "Q4.2 Q53 Q54 Q55 Q58 Q59 Q61 Q62 Q64 Q65 Q67 Q68 Q70 Q71 Q73 Q74 Q76 Q77",
    "S2": "Q91 Q93 Q95 Q97 Q99 Q101 Q103 Q105 Q107 Q109 Q111 Q113 Q115 Q117 Q119 Q121 Q123 Q125",
    "S3": "Q127 Q129 Q131 Q133 Q135 Q137 Q139 Q141 Q143 Q145 Q147 Q149 Q155 Q157 Q159 Q161 Q163 Q165",  # noqa: E501
}
TRUST_COLS = [
    "ECA_Trust", "CPA_Trust", "ONS_trust", "HMT_trust", "MO_trust", "DBIS_trust", "EFSA_trust",
    "BPC_trust", "R_trust", "ONS_trust.1", "DD_trust", "TM_trust", "POST_trust", "IG_trust",
    "CEUA_trust", "OE_trust", "E_trust", "ONS_trust.2",
]  # fmt: skip
TRUST = ["No trust", "Low trust", "Medium trust", "High trust", "Full trust"]


@functools.cache
def _raw() -> pd.DataFrame:
    frames = []
    for w, path in enumerate(WAVE, start=1):
        d = pd.read_csv(path, dtype=str, keep_default_na=False)
        d = d[d["ResponseId"].str.startswith("R_") & d["DistributionChannel"].eq("anonymous")]
        frames.append(d.assign(wave=w))
    df = pd.concat(frames, ignore_index=True)
    df["pid"] = [f"reshare_854092:{i}" for i in range(1, len(df) + 1)]
    return df.set_index("pid")


@functools.cache
def _processed() -> pd.DataFrame:
    return pd.read_csv(PROCESSED, dtype=str, keep_default_na=False)


@functools.cache
def _built() -> pd.DataFrame:
    return pd.read_parquet(BUILT)


def _squash(s: str) -> str:
    return re.sub(r"\s+", "", s)


@functools.cache
def _docx() -> str:
    xml = zipfile.ZipFile(SURVEY).read("word/document.xml").decode("utf-8")
    return _squash(html.unescape(re.sub(r"<[^>]+>", " ", xml)))


def _cols(s: str, k: int) -> tuple[str, str]:
    q = BLOCKS[s].split()
    return q[2 * (k - 1)], q[2 * (k - 1) + 1]


@functools.cache
def _links() -> dict[str, int]:
    """Built participant -> processed subject: same S level and all 18 ratings, both ways
    unique."""
    p = _processed()
    pk: dict[tuple[str, ...], list[int]] = {}
    for r in p.itertuples(index=False):
        k = (r.S_condition, *(getattr(r, f"{n}_{x}") for n in NAMES for x in ("before", "after")))
        pk.setdefault(k, []).append(int(r.subject))
    rk: dict[tuple[str, ...], list[str]] = {}
    for pid, r in _raw().iterrows():
        k = (r["Condition"], *(r[q] for q in BLOCKS[r["Condition"]].split()))
        rk.setdefault(k, []).append(str(pid))
    return {v[0]: pk[k][0] for k, v in rk.items() if len(v) == 1 and len(pk.get(k, [])) == 1}


# --- the recipe is what the generator writes ------------------------------------------------


@needs_raw
def test_coded_file_is_generated() -> None:
    on_disk = pd.read_csv(RAW / gen.DATA_FILE)
    fresh = gen.prep()
    fresh.to_csv(tmp := RAW / ".fresh.csv", index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


@needs_raw
def test_recipe_is_generated() -> None:
    assert gen.RECIPE.read_text() == gen.dump()


# --- the words ------------------------------------------------------------------------------


@needs_raw
def test_claims_questions_and_sources_are_the_docx() -> None:
    t = _docx()
    for k, claim in gen.CLAIM.items():
        assert t.count(_squash(f"Claim: {claim}")) == 6, k
        for s in (2, 3):
            line = gen.source_line(k, s)
            assert _squash(f"${{e://Field/{k}%20Explanation}} {line}") in t, (k, s)
    assert t.count(_squash(gen.BEFORE_Q)) == 27 and t.count(_squash(gen.AFTER_Q)) == 27
    assert _squash("Finally, " + gen.TRUST_STEM + " ".join(gen.TRUST_DEFS)) in t


@needs_built
def test_no_row_cites_its_position() -> None:
    b = _built()
    for col in ("condition", "outcome"):
        text = " ".join(b[col].unique())
        assert "Finally" not in text
        assert not re.search(r"\b(Claim|claim) [1-9]\b|\bnine\b", text), col


# --- every row is the export's ----------------------------------------------------------------


@needs_built
def test_every_rows_text_and_answer_are_the_exports() -> None:
    b = _built()
    raw = _raw()
    assert len(b) == 24386 and b["participant_id"].nunique() == 818
    for row in b.itertuples(index=False):
        r = raw.loc[row.participant_id]
        s = r["Condition"]
        t = row.task_num
        if t < 18:
            k = t // 2 + 1
            q = _cols(s, k)[t % 2]
            assert row.response == r[q], (row.participant_id, t)
            assert row.condition.count(f"Claim: {gen.CLAIM[k]}") == (1 if t % 2 == 0 else 2)
            if t % 2 == 0:
                assert row.condition == f"Claim: {gen.CLAIM[k]}"
                continue
        else:
            j = t - 17
            k = (j + 1) // 2
            assert s != "S1"
            assert row.response == str(TRUST.index(r[f"Q53_{j}"]) + 1)
            name = gen.SOURCES[k][(j + 1) % 2][0]
            assert f'Report only your rating for "{name}".' in row.outcome
        fc = f"Fact-check: {r[f'{k} Conclusion']} {r[f'{k} Explanation']}"
        assert fc in row.condition, (row.participant_id, t)
        last = row.condition.split("\n")[-1]
        if s == "S1":
            assert "Fact-check sources" not in row.condition
        else:  # S2 names only; S3 each name with its description in brackets (the docx)
            assert last.startswith("Fact-check sources: ")
            assert last.count("(") == (2 if s == "S3" else 0), (row.participant_id, t)
            assert last == gen.source_line(k, int(s[1]))


# --- the answer key: the authors' processed file -------------------------------------------


@needs_built
def test_links_cover_wave_two_only() -> None:
    links = _links()
    assert len(links) == 513
    assert {_raw().at[pid, "wave"] for pid in links} == {2}


@needs_built
def test_conditions_match_the_authors_person_by_person() -> None:
    p = _processed().set_index(_processed()["subject"].astype(int))
    b = _built()
    b = b[b["participant_id"].isin(_links())]
    c_code = {"depends": "C1", "qualified": "C2", "plain": "C3"}
    e_code = {"basic": "E1", "basic then context": "E2", "context then basic": "E3"}
    s_code = {"no sources": "S1", "names": "S2", "names and descriptions": "S3"}
    slips: dict[tuple[int, str, str], int] = {}
    n_trust = 0
    for row in b.itertuples(index=False):
        a = p.loc[_links()[row.participant_id]]
        f = row.factors
        t = row.task_num
        if f["screen"] != "claim only":
            assert s_code[f["sources"]] == a["S_condition"]
        if t < 18:
            if t % 2 == 1:
                name = NAMES[t // 2]
                assert c_code[f["conclusion"]] == a[f"{name}_C_condition"]
                ours, theirs = e_code[f["explanation"]], a[f"{name}_E_condition"]
                if ours != theirs:
                    key = (t // 2 + 1, ours, theirs)
                    slips[key] = slips.get(key, 0) + 1
        else:
            # The authors' file holds no source trust for any wave-2 person (all NA), so the
            # trust rows have no reference beyond the export itself.
            assert a[TRUST_COLS[t - 18]] == "NA", (row.participant_id, t)
            n_trust += 1
    # The authors code claim 2's basic-then-context text E3 for everyone who saw it, and
    # claim 3's context-then-basic text E2 for three people; nothing else differs.
    assert slips == {(2, "E2", "E3"): 173, (3, "E3", "E2"): 3}
    assert n_trust == 18 * sum(1 for pid in _links() if _raw().at[pid, "Condition"] != "S1")


@needs_built
def test_persona_matches_the_authors() -> None:
    p = _processed().set_index(_processed()["subject"].astype(int))
    first = _built().drop_duplicates("participant_id").set_index("participant_id")
    for pid, sid in _links().items():
        per = first.at[pid, "persona"]
        per = per if isinstance(per, dict) else __import__("json").loads(per)
        assert str(per["age"]) == p.at[sid, "age"]
        assert per["gender"][0] == p.at[sid, "gen"][0]


@needs_built
def test_built_rows_reproduce_the_authors_mean_shift_by_level() -> None:
    """The authors' *_shift, averaged by their C and S codes over the linked people, equals the
    same mean from the built rows. Their readme calls it "after minus before"; their file holds
    before minus after on every row (checked here), so the comparison flips its sign."""
    p = _processed().set_index(_processed()["subject"].astype(int))
    b = _built()
    b = b[b["participant_id"].isin(_links()) & b["task_num"].lt(18)].copy()
    b["claim"] = b["task_num"] // 2
    b["resp"] = b["response"].astype(int)
    wide = b.pivot_table(
        index=["participant_id", "claim"], columns=b["task_num"] % 2, values="resp"
    )
    f = b[b["task_num"] % 2 == 1].set_index(["participant_id", "claim"])["factors"]
    ours = pd.DataFrame(
        {
            "shift": wide[1] - wide[0],
            "C": [x["conclusion"] for x in f.reindex(wide.index)],
            "S": [x["sources"] for x in f.reindex(wide.index)],
        }
    ).dropna()
    theirs = []
    for sid in _links().values():
        for n in NAMES:
            v = p.at[sid, f"{n}_shift"]
            if v not in ("", "NA"):
                before, after = (int(p.at[sid, f"{n}_{x}"]) for x in ("before", "after"))
                assert int(v) == before - after
                theirs.append((p.at[sid, f"{n}_C_condition"], p.at[sid, "S_condition"], -float(v)))
    t = pd.DataFrame(theirs, columns=["C", "S", "shift"])
    by_c = {"depends": "C1", "qualified": "C2", "plain": "C3"}
    by_s = {"no sources": "S1", "names": "S2", "names and descriptions": "S3"}
    assert len(t) == len(ours)
    for ours_lv, their_lv in by_c.items():
        assert ours.loc[ours["C"].eq(ours_lv), "shift"].mean() == pytest.approx(
            t.loc[t["C"].eq(their_lv), "shift"].mean(), abs=1e-12
        )
    for ours_lv, their_lv in by_s.items():
        assert ours.loc[ours["S"].eq(ours_lv), "shift"].mean() == pytest.approx(
            t.loc[t["S"].eq(their_lv), "shift"].mean(), abs=1e-12
        )
    # The pinned values, so a change to either file is seen.
    means = ours.groupby("C")["shift"].mean().round(4).to_dict()
    assert means == PINNED_SHIFT_BY_C


PINNED_SHIFT_BY_C = {"depends": 0.0913, "plain": -0.3865, "qualified": -0.3688}


@needs_built
def test_factors_name_what_the_text_says() -> None:
    b = _built()
    for row in b.drop_duplicates("condition_num").itertuples(index=False):
        f = row.factors
        if f["screen"] == "claim only":
            assert "Fact-check" not in row.condition
            continue
        fc = row.condition.split("Fact-check: ", 1)[1]
        assert {
            "depends": fc.startswith("Whether or not this is correct depends on"),
            "qualified": fc.startswith(("Technically, this is", "Overall, this is")),
            "plain": fc.startswith("This is "),
        }[f["conclusion"]], row.condition_num
        assert {
            "no sources": "Fact-check sources" not in row.condition,
            "names": "Fact-check sources" in row.condition and "(" not in fc.split("\n")[-1],
            "names and descriptions": "Fact-check sources" in row.condition
            and "(" in fc.split("\n")[-1],
        }[f["sources"]], row.condition_num
