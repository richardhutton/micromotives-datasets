"""Independent checker for VBWUVG (Findor et al. 2025, UK sample).

Written by the checker, not the maker.

Rebuilds the four conditions straight from the UK sheet with its own reader (no import of the
generator), and checks arms, outcomes, persona and the shared crosswalk change against the
raw deposit and the built parquet.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import openpyxl
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
RAW = REPO / "data" / "raw" / "VBWUVG"
BUILT = REPO / "data" / "processed" / "VBWUVG_persecution.parquet"
pytestmark = pytest.mark.skipif(not BUILT.exists(), reason="VBWUVG not built")

GROUPS = ["Buddhists", "Taoists", "Christians", "Muslims"]
COLS = ["persecution_stop", "ch_govt_stop", "govt_pressure", "un_pressure", "petition"]
STATEMENTS = [
    "I am worried about the religious persecution in China.",
    "Chinese government should immediately stop religious persecution.",
    "United Kingdom's government should put pressure on the Chinese government "
    "to stop religious persecution.",
    "United Nations should put pressure on the Chinese government to stop religious persecution.",
    "I would sign a petition demanding the Chinese government immediately "
    "stops religious persecution.",
]


def _straight(s: str) -> str:
    for a, b in {"“": '"', "”": '"', "’": "'", "‘": "'"}.items():
        s = s.replace(a, b)
    return s


def _sheet_cells() -> list[str]:
    wb = openpyxl.load_workbook(RAW / "Muslim_Bias_Vignettes_Translations.xlsx", read_only=True)
    return [str(r[0]) for r in wb["United Kingdom"].iter_rows(values_only=True) if r[0]]


def _expected_conditions() -> dict[str, str]:
    cells = _sheet_cells()
    intro = cells[0].split(". ", 1)[1]
    out = {}
    for g in GROUPS:
        para = next(c for c in cells if c.startswith("In 2019") and f"grip on {g} " in c)
        out[g] = _straight(f"{intro}\n\nReport on religious persecution in China\n\n{para}")
    return out


@pytest.fixture(scope="module")
def built() -> pd.DataFrame:
    return pd.read_parquet(BUILT)


@pytest.fixture(scope="module")
def uk() -> pd.DataFrame:
    df = pd.read_csv(RAW / "Muslim_Bias_Data_original.csv", encoding="utf-8-sig")
    return df[df["Country"] == "UK"].set_index("respondent_ID")


def test_shape(built: pd.DataFrame) -> None:
    assert len(built) == 7500 and built["participant_id"].nunique() == 1500


def test_conditions_word_for_word_from_uk_sheet(built: pd.DataFrame) -> None:
    exp = _expected_conditions()
    for num, g in enumerate(GROUPS):
        got = set(built[built["condition_num"] == num]["condition"])
        assert got == {exp[g]}, g


def test_uk_sheet_is_uk_instrument() -> None:
    wb = openpyxl.load_workbook(RAW / "Muslim_Bias_Vignettes_Translations.xlsx", read_only=True)
    cells = " ".join(
        str(c) for r in wb["United Kingdom"].iter_rows(values_only=True) for c in r if c
    )
    assert "United Kingdom's government" in cells and "COUNTRY" not in cells


def test_condition_names_participants_raw_arm(built: pd.DataFrame, uk: pd.DataFrame) -> None:
    """The group the text is about is the person's own sb_religion label in the raw file."""
    b = built.drop_duplicates("participant_id").copy()
    b["rid"] = b["participant_id"].str.split(":").str[1].astype(int)
    b["raw"] = b["rid"].map(uk["sb_religion"])
    assert b["raw"].notna().all()
    for _, r in b.iterrows():
        assert f"grip on {r['raw']} " in r["condition"]
    assert b["raw"].value_counts().to_dict() == {
        "Buddhists": 392,
        "Christians": 383,
        "Muslims": 382,
        "Taoists": 343,
    }


def test_outcome_text_and_column_mapping(built: pd.DataFrame, uk: pd.DataFrame) -> None:
    stem = "To what extent do you agree or disagree with the following statements?"
    b = built.copy()
    b["rid"] = b["participant_id"].str.split(":").str[1].astype(int)
    for n, (col, st) in enumerate(zip(COLS, STATEMENTS, strict=True)):
        sub = b[b["task_num"] == n]
        assert len(sub) == 1500
        assert (
            sub["outcome"]
            .str.startswith(f"{stem}\n{st}\nReport only your answer for this statement.")
            .all()
        )
        assert (sub["response_num"].to_numpy() == sub["rid"].map(uk[col]).to_numpy()).all(), col
        assert sub["scale_min"].eq(1).all() and sub["scale_max"].eq(7).all()
    assert '1 means "Strongly disagree"' in b["outcome"].iloc[0]
    assert '7 means "Strongly agree"' in b["outcome"].iloc[0]


def test_arm_means_from_raw(built: pd.DataFrame, uk: pd.DataFrame) -> None:
    raw = uk.assign(index=uk[COLS].mean(axis=1)).groupby("sb_religion")["index"].mean()
    b = built.copy()
    b["g"] = b["condition_num"].map(dict(enumerate(GROUPS)))
    got = b.groupby(["g", "participant_id"])["response_num"].mean().groupby("g").mean()
    for g in GROUPS:
        assert abs(got[g] - raw[g]) < 1e-9, g
    # Muslims lowest, as the paper's headline says
    assert raw.idxmin() == "Muslims"


def test_persona_matches_raw(built: pd.DataFrame, uk: pd.DataFrame) -> None:
    b = built.drop_duplicates("participant_id")
    for _, r in b.iterrows():
        rid = int(r["participant_id"].split(":")[1])
        p = json.loads(r["persona"])
        raw = uk.loc[rid]
        assert p["age"] == raw["Age"]
        exp_g = raw["Gender"] if raw["Gender"] in ("Male", "Female") else None
        assert p["gender"] == exp_g
        assert p["extra"]["religious_attendance"] == raw["religious_attendance"]
        rel = raw["religious_affiliation"]
        if pd.isna(rel) or "," in str(rel).replace("believer, but", "believer but"):
            assert p["religion"] is None, rel
        # nothing from the outcome domain or the treatment leaks into persona
        txt = r["persona"].lower()
        for bad in ("china", "thermometer", "attention", "sb_", "persecut"):
            assert bad not in txt
        assert p["education"] is None


def test_religion_crosswalk_change_is_additive_only() -> None:
    # Compared with the commit before VBWUVG landed (b5fec44), not HEAD, which now includes it.
    old = json.loads(
        subprocess.run(
            ["git", "show", "b5fec44^:data/catalog/persona_crosswalk_religion.json"],
            cwd=REPO,
            capture_output=True,
            text=True,
            check=True,
        ).stdout
    )
    new = json.loads((REPO / "data/catalog/persona_crosswalk_religion.json").read_text())
    for k, v in old["canonical"].items():
        assert new["canonical"][k] == v
    for s, m in old["schemes"].items():
        assert new["schemes"][s] == m, s  # no existing scheme altered
    added = set(new["canonical"]) - set(old["canonical"])
    assert added == {
        "Protestant or Evangelical",
        "Believer, but not belonging to any church or religious group",
    }
    scheme = new["schemes"]["eu_nms_religion"]
    assert all(v in new["canonical"] for v in scheme.values())
    assert len(set(scheme.values())) == len(scheme)  # injective: nothing merged away or split


def test_religion_values_in_built_are_canonical(built: pd.DataFrame) -> None:
    cw = json.loads((REPO / "data/catalog/persona_crosswalk_religion.json").read_text())
    vals = {json.loads(p)["religion"] for p in built.drop_duplicates("participant_id")["persona"]}
    assert vals - {None} <= set(cw["canonical"])
