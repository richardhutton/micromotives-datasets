"""Independent checker tests for osf_rpynh (Torrance et al., gambling inducement, UK bettors).

Written by the checker. Does not import scripts/gen_osf_rpynh.py: wordings were transcribed by
eye from the fielded Qualtrics graphics; the data are compared with the raw .sav and .qsf.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
RAW = REPO / "data" / "raw" / "osf_rpynh"
SAV = RAW / "Data" / "Quantitative" / "INDUCEMENT DATA.sav"
QSF = RAW / "Materials" / "Inducement_study.qsf"
BUILT = REPO / "data" / "processed" / "images" / "osf_rpynh_offer.parquet"
IMAGES = REPO / "data" / "catalog" / "images.json"
RHFD6 = REPO / "recipes" / "images" / "rhfd6.yaml"

pytestmark = pytest.mark.skipif(not (SAV.exists() and QSF.exists()), reason="deposit absent")

ADVERT = (
    "Welcome Bonus / Get 150% up to £150 on your first deposit! / 18+ | begambleaware.org | "
    "New accounts only. Min Deposit £10, 10x Wagering. Claim offer within 7 days, bonus "
    "expires after 30 days, debit card or instant banking only. Game contributions vary, "
    "max. stake applies. See full terms."
)
EXAMPLE = (
    " / Wagering Example: If you deposit £50 and receive a £75 bonus, your total balance is "
    "£125. To meet the 10x wagering requirement, you must wager £750 (10 x £75 bonus) before "
    "any bonus winnings become withdrawable."
)


def _qsf() -> dict:
    return json.loads(QSF.read_text())


def _sav() -> pd.DataFrame:
    import pyreadstat

    df, _ = pyreadstat.read_sav(str(SAV), apply_value_formats=False)
    return df


def test_catalogued_text_matches_my_transcription() -> None:
    d = json.loads(IMAGES.read_text())
    assert d["osf_rpynh_typical"]["text_in_image"] == ADVERT
    assert d["osf_rpynh_worked_example"]["text_in_image"] == ADVERT + EXAMPLE


def test_catalogued_graphics_are_the_fielded_ones() -> None:
    q = {
        e["Payload"]["QuestionID"]: e["Payload"]["QuestionText"]
        for e in _qsf()["SurveyElements"]
        if e["Element"] == "SQ"
    }
    assert re.findall(r"IM=(IM_\w+)", q["QID28"]) == ["IM_7R2FTwMLsZYr46W"]
    assert re.findall(r"IM=(IM_\w+)", q["QID29"]) == ["IM_8weYHqRjtQjQZrU"]
    d = json.loads(IMAGES.read_text())
    assert "IM_7R2FTwMLsZYr46W" in d["osf_rpynh_typical"]["file"]
    assert "IM_8weYHqRjtQjQZrU" in d["osf_rpynh_worked_example"]["file"]


def test_flow_maps_condition_1_typical_2_worked_example() -> None:
    els = _qsf()["SurveyElements"]
    flow = next(e for e in els if e["Element"] == "FL")["Payload"]["Flow"]
    rnd = next(f for f in flow if f["Type"] == "BlockRandomizer")
    got = {}
    for g in rnd["Flow"]:
        ed = g["Flow"][0]["EmbeddedData"][0]
        got[ed["Value"]] = g["Description"]
    assert got == {"1": "Typical", "2": "Improved"}
    # Trash items are never in the flow.
    in_flow = json.dumps(flow)
    blocks = {}
    for e in els:
        if e["Element"] == "BL":
            p = e["Payload"]
            for b in p.values() if isinstance(p, dict) else p:
                blocks[b["Description"]] = b
    trash = blocks["Trash / Unused Questions"]
    assert trash["ID"] not in in_flow
    assert {x["QuestionID"] for x in trash["BlockElements"]} >= {"QID25", "QID30"}


def test_data_supports_mapping() -> None:
    df = _sav()
    assert df.Condition.value_counts().to_dict() == {2.0: 294, 1.0: 291}
    assert (df.Offer_estimate.notna() == (df.Condition == 1)).all()


def test_attractiveness_means_recomputed() -> None:
    df = _sav()
    m = df.groupby("Condition").Attractiveness.mean()
    assert m[1] == pytest.approx(3.749, abs=1e-3)
    assert m[2] == pytest.approx(2.388, abs=1e-3)


@pytest.mark.skipif(not BUILT.exists(), reason="not built")
def test_built_rows_match_sav() -> None:
    p = pd.read_parquet(BUILT)
    df = _sav()
    assert len(p) == 585 + 291
    pid = p.participant_id.str.split(":").str[1].astype(int)
    for task, col in ((0, "Attractiveness"), (1, "Offer_estimate")):
        t = p[p.task_num == task].assign(pid=pid)
        src = df[col].dropna()
        got = t.set_index("pid").response_num.sort_index()
        want = src.set_axis(src.index + 1).sort_index()
        assert (got.index == want.index).all()
        assert (got.values == want.values).all()
    # Arm text and image agree with the assignment, in every row.
    cond = df.set_index(df.index + 1).Condition
    for _, r in p.assign(pid=pid).iterrows():
        typical = cond[r.pid] == 1
        assert r.condition_num == (0 if typical else 1)
        assert list(r.condition_images) == [
            "osf_rpynh_typical" if typical else "osf_rpynh_worked_example"
        ]
        assert ("Wagering Example" in r.condition) == (not typical)
    # The estimate is asked in the typical arm only.
    assert set(p[p.task_num == 1].condition_num) == {0}


@pytest.mark.skipif(not BUILT.exists(), reason="not built")
def test_persona_has_no_outcome_and_precedent_exists() -> None:
    p = pd.read_parquet(BUILT)
    txt = " ".join(p.persona_text.unique()[:50]).lower()
    assert "attractive" not in txt and "wager" not in txt
    assert "in_the_previous_12_months" in RHFD6.read_text()


@pytest.mark.skipif(not BUILT.exists(), reason="not built")
def test_estimate_answers_are_in_stated_range() -> None:
    p = pd.read_parquet(BUILT)
    e = p[p.task_num == 1].response_num
    assert e.between(0, 100_000_000).all() and e.max() == 1500
    assert (e < 750).sum() == 269 and (e == 750).sum() == 16 and (e > 750).sum() == 6
