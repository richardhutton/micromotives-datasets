"""The osf_xj8mu recipes (Maertens et al., misinformation resilience): the dynamic-norm
experiment on climate action, UK respondents, Studies 1-3.

The generator reads the texts from the fielded .qsf files and each person's block and answer
from the authors' raw exports. These tests stop a hand edit drifting from it and check the
facts the rows rest on:

- each recipe and coded file is what the generator writes;
- the two arms render exactly the instrument's sentences, and only the norm arm the trend;
- from the BUILT rows, every UK person in the authors' own CLEANED dataset has the same arm
  and the same answer there, decoded through the authors' recode of Act. No published
  estimate of this experiment exists, so this is the independent reference: a second build
  of the same data, by the authors' cleaning scripts, which never read our timers.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_xj8mu.py"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_xj8mu", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_xj8mu"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
STUDIES = list(gen.STUDIES)


def built_path(study: str) -> Path:
    return REPO / "data" / "processed" / f"osf_xj8mu_{study}_dynamic_norm.parquet"


# The authors' cleaned files code Act 1 Not at all, 2 A moderate amount, 3 A lot, 4 A little,
# 5 A great deal (s2_cleaning2.R l.1533-1544; s3_cleaning2.R l.2343-2355). Transcribed here,
# not imported, so a change to the generator's copy cannot pass silently.
AUTHORS_ACT = {
    1: "Not at all",
    2: "A moderate amount",
    3: "A lot",
    4: "A little",
    5: "A great deal",
}
BUILT_ACT = {"Not at all": 1, "A little": 2, "A moderate amount": 3, "A lot": 4, "A great deal": 5}
# Study 3's file has no response id; its rows are matched on the export's own timestamps.
S3_KEY = ["StartDate.T0", "EndDate.T0", "RecordedDate.T0", "Duration..in.seconds..T0"]


@pytest.mark.parametrize("study", STUDIES)
def test_recipe_is_generated(study: str) -> None:
    assert gen.recipe_path(study).read_text() == gen.render(study)


@pytest.mark.parametrize("study", STUDIES)
def test_coded_file_is_generated(study: str) -> None:
    if not (gen.RAW / gen.STUDIES[study]["data"]).exists():
        pytest.skip("osf_xj8mu not fetched")
    on_disk = pd.read_csv(gen.RAW / gen.data_file(study))
    fresh = gen.prep(study)
    fresh.to_csv(tmp := gen.RAW / f".fresh_{study}.csv", index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


def test_arm_texts() -> None:
    r = gen.recipe("s1")
    cond = r["condition"]
    assert (
        cond["shared_context"] == "Climate change is an issue that needs to be urgently addressed."
    )
    text = {a["condition_num"]: a["text"] for a in cond["arms"]}
    assert text[0] == ""
    trend = (
        "More and more people in the country you live in have been changing their behavior "
        "to help stop climate change."
    )
    assert text[1].count(trend) == 2
    assert text[1].endswith("You were then asked: How do you feel about this growing trend?")
    # The three studies fielded the same block: one set of texts.
    assert (
        gen.recipe("s2")["condition"]["arms"]
        == gen.recipe("s3")["condition"]["arms"]
        == cond["arms"]
    )


@pytest.mark.parametrize("study", STUDIES)
def test_built_rows_match_the_authors_clean_file(study: str) -> None:
    if not built_path(study).exists() or not (gen.RAW / gen.STUDIES[study]["clean"]).exists():
        pytest.skip("osf_xj8mu not fetched/built")
    cfg = gen.STUDIES[study]
    s = cfg["suffix"]
    clean = pd.read_csv(gen.RAW / cfg["clean"], low_memory=False, dtype=str)
    clean = clean[clean["Country"].eq(gen.UK)]
    if study == "s3":
        raw = pd.read_csv(gen.RAW / cfg["data"], low_memory=False, dtype=str)
        ids = raw.set_index(S3_KEY)["Unnamed: 0"]
        clean = clean.assign(key=[ids.loc[tuple(k)] for k in clean[S3_KEY].itertuples(index=False)])
    else:
        clean = clean.assign(key=clean[cfg["id"]]).drop_duplicates("key")
    con = pd.to_numeric(clean[f"Con_Act{s}"]).map(AUTHORS_ACT)
    exp = pd.to_numeric(clean[f"Exp_Act{s}"]).map(AUTHORS_ACT)
    assert (con.isna() ^ exp.isna()).all()
    want = pd.DataFrame(
        {
            "arm": exp.notna().astype(int).to_numpy(),
            "act": con.fillna(exp).map(BUILT_ACT).to_numpy(),
        },
        index=(study + "_" + clean["key"]).to_numpy(),
    )

    built = pd.read_parquet(built_path(study))
    pid = built["participant_id"].str.split(":").str[-1]
    got = pd.DataFrame(
        {
            "arm": built["condition_num"].to_numpy(),
            "act": built["response_num"].astype(int).to_numpy(),
        },
        index=pid.to_numpy(),
    )
    assert got.index.is_unique and len(got) == cfg["n_uk"]
    # Every UK person the authors kept is in the build, in the same arm with the same answer.
    assert want.index.isin(got.index).all()
    assert got.loc[want.index].equals(want)
    if study != "s1":  # Study 1's clean file drops people; the others keep all
        assert len(want) == len(got)


@pytest.mark.parametrize("study", STUDIES)
def test_every_uk_person_once_and_only_uk(study: str) -> None:
    if not built_path(study).exists():
        pytest.skip("osf_xj8mu not built")
    built = pd.read_parquet(built_path(study))
    assert built["participant_id"].is_unique
    assert built["condition_num"].value_counts().to_dict() == gen.STUDIES[study]["arm_n"]
    assert set(built["outcome_type"]) == {"ordinal_scale"}
