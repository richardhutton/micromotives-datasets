"""Independent checker's tests for osf_s4kwv (IMG137, bottled-water adverts).

Written without importing the generator. Words printed on pictures were transcribed by eye
from the fielded graphics; arm-to-picture maps are re-read from the .qsf loop-and-merge
blocks; the sample is re-derived from the raw export and the authors' Rmd rules; Table 1
values are the paper's printed numbers.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
RAW = REPO / "data" / "raw" / "osf_s4kwv"
BUILT = REPO / "data" / "processed" / "images"
CATALOG = REPO / "data" / "catalog" / "images.json"

needs = pytest.mark.skipif(
    not (RAW / "authors_rdata_csv").exists()
    or not all(
        (BUILT / f"osf_s4kwv_{n}.parquet").exists() for n in ("exp4", "exp4_choice", "exp5", "exp6")
    ),
    reason="osf_s4kwv raw or build absent",
)

DIRS = {"exp4": "Experiment 1", "exp5": "Experiment 2", "exp6": "Experiment 3"}
QSF = {
    "exp4": "Sugary_drinks_Project_3_Exp4.qsf",
    "exp5": "Sugary_drinks_Project_3_Exp5.qsf",
    "exp6": "Sugary_drinks_Project_3_Exp6.qsf",
}
BLOCK = {
    0: ("Sim_Enhanced",),
    1: ("Health_Focused",),
    2: ("Control_Insurance", "Control"),
}
ARM = {0: "simulation_enhancing", 1: "health_focused", 2: "control"}


def _built(name: str) -> pd.DataFrame:
    return pd.read_parquet(BUILT / f"osf_s4kwv_{name}.parquet")


def _raw(e: str) -> pd.DataFrame:
    df = pd.read_csv(RAW / DIRS[e] / "Data and results" / f"Raw_qualtrics_data_{e}_an.csv")
    return df[df["ResponseId"].astype(str).str.startswith("R_")].copy()


def _catalog() -> dict[str, dict[str, str]]:
    return {k: v for k, v in json.loads(CATALOG.read_text()).items() if k.startswith("osf_s4kwv")}


# What I read off the pictures (full size), image file -> printed words.
SEEN = {
    "IM_6S6Ye4WGVYSq42G": "AQUAVIVA TAKES CARE OF YOUR HEALTH / AQUAVIVA / Mineral Water",
    "IM_5ojZshWZ80nTwyi": "THE PUREST GIFT FOR HEALTHY BODIES / AQUAVIVA / Mineral Water",
    "IM_839DekPbZnnxMZU": "STAY YOUNG WITH THIS PURIFYING WATER / AQUAVIVA / Mineral Water",
    "IM_cYZ8g5MAyy2wqlU": "AQUAVIVA TAKES CARE OF YOUR HEALTH / AQUAVIVA / Mineral Water",
    "IM_8rijPUgG04fhpEq": "STAY YOUNG WITH THIS NOURISHING WATER / AQUAVIVA / Mineral Water",
    "IM_0jjmeZcqkcj4nOe": "THE HEALTHIEST GIFT FOR ALL-ROUND VITALITY / AQUAVIVA / Mineral Water",
    "IM_9LC8wxBep0A6e22": "FEEL AND SHARE THE FRESH ENERGY OF SUMMER / AQUAVIVA / Mineral Water",
    "IM_56zjaTjXEB3XZoG": "FEEL AND SHARE THE FRESH ENERGY OF SUMMER / AQUAVIVA / Mineral Water",
    "IM_09d327szxRgLyMS": "KEEP YOUR BELONGINGS IN SAFE HANDS / HOME, CAR, LIFE.",
    "IM_1ZGxRn2w2thaUzc": "100% HASSLE-FREE: WE DO THE WORK, YOU ENJOY / HOME, CAR, LIFE.",
    "IM_elXiHOhVg6uWB38": "AQUAVIVA / Mineral Water",
    "IM_a9SX9SNDN6A7n38": "AQUAVIVA / Mineral Water",
    "IM_d6HCQmJKM23n4bk": "AQUAVIVA / Mineral Water / Coca-Cola",
}


@needs
def test_catalogue_words_match_my_transcription() -> None:
    cat = _catalog()
    by_stem = {Path(v["file"]).stem: v for v in cat.values()}
    for stem, words in SEEN.items():
        assert by_stem[stem]["text_in_image"] == words, stem
    # every catalogued file exists and every description is non-empty
    for k, v in cat.items():
        assert (REPO / "data" / v["file"]).exists(), k
        assert len(v["description"]) > 40, k


def _loops(e: str) -> dict[int, list[str]]:
    q = json.loads((RAW / DIRS[e] / "Materials" / QSF[e]).read_text())
    out: dict[int, list[str]] = {}
    for el in q["SurveyElements"]:
        if el["Element"] != "BL":
            continue
        pl = el["Payload"]
        for b in pl.values() if isinstance(pl, dict) else pl:
            if not isinstance(b, dict) or not b.get("Options", {}).get("Looping"):
                continue
            for arm, names in BLOCK.items():
                if b["Description"] in names:
                    st = b["Options"]["LoopingOptions"]["Static"]
                    out[arm] = [
                        re.findall(r"IM=(IM_\w+)", next(iter(st[i].values())))[0]
                        for i in sorted(st, key=int)
                    ]
    return out


@needs
@pytest.mark.parametrize("e", ["exp4", "exp5", "exp6"])
def test_every_arm_picture_list_equals_the_qsf_loop(e: str) -> None:
    cat = _catalog()
    stem = {k: Path(v["file"]).stem for k, v in cat.items()}
    loops = _loops(e)
    assert sorted(loops) == [0, 1, 2]
    df = _built(e)
    for arm in (0, 1, 2):
        sub = df[df["condition_num"] == arm]
        lists = {tuple(stem[i] for i in ims) for ims in sub["condition_images"]}
        assert len(lists) == 1, (e, arm)
        (got,) = lists
        assert got[:-1] == tuple(loops[arm]), (e, arm)  # loop order, then the bottle
        assert got[-1] == "IM_5d6UKMHGTW176n4"  # the bottle is last
    if e == "exp6":
        assert loops[0][:3] == loops[1][:3] == loops[2][:3]  # shared insurance filler


@needs
@pytest.mark.parametrize("e", ["exp4", "exp5", "exp6"])
def test_condition_layout(e: str) -> None:
    clause = "(shown one per page, in a random order; the order was not recorded)"
    df = _built(e)
    for c, ims in zip(df["condition"], df["condition_images"], strict=True):
        assert c.count(clause) == 1
        assert c.count("<image>") == len(ims)
        assert "Click" not in c and ">>" not in c
        assert not re.search(r"(?i)\b(advert(isement)?|scenario|page) ?(#|no\.?)? ?\d\b", c)
        assert c.rstrip().endswith("a few more questions about the drink.")
        # the intro precedes the clause, the clause the first advert
        assert c.index(clause) < c.index("The advertisement:")
    assert df["factors"].map(lambda f: f["advert"]).isin(set(ARM.values())).all()


@needs
def test_exp4_choice_condition() -> None:
    df = _built("exp4_choice")
    assert len(df) == 984
    c = df["condition"].iloc[0]
    assert c.rstrip().endswith('The drinks: "AQUAVIVA / Mineral Water / Coca-Cola" <image>')
    assert df["condition_images"].map(lambda x: x[-1]).eq("osf_s4kwv_exp4_choice").all()
    assert df["scale_nominal"].all()
    out = df["outcome"].iloc[0]
    assert '1 means "Aquaviva water"; 2 means "Coca Cola"' in out
    raw = _raw("exp4").set_index("ResponseId")
    ids = df["participant_id"].str.removeprefix("osf_s4kwv:")
    want = raw.loc[ids, "choice"].map({"Aquaviva water": 1, "Coca Cola": 2})
    assert (want.to_numpy() == df["response_num"].to_numpy()).all()
    arm = df["factors"].map(lambda f: f["advert"])
    tab = df.groupby(arm)["response_num"].apply(
        lambda s: (int((s == 1).sum()), int((s == 2).sum()))
    )
    assert tab.to_dict() == {  # paper Table 1, binary choices
        "control": (247, 81),
        "health_focused": (250, 78),
        "simulation_enhancing": (247, 81),
    }


@needs
@pytest.mark.parametrize("e", ["exp4", "exp5", "exp6"])
def test_scale_and_responses_against_raw(e: str) -> None:
    df = _built(e)
    raw = _raw(e).set_index("ResponseId")
    assert df["scale_min"].eq(0).all() and df["scale_max"].eq(100).all()
    sens = df["outcome"].str.startswith("When I see this drink")
    assert (df.loc[sens, "scale_decimals"] == 1).all()
    assert (df.loc[~sens, "scale_decimals"] == 0).all()
    assert (df.loc[~sens, "response_num"] % 1 == 0).all()
    assert (df.loc[sens, "response_num"] * 10 % 1 == 0).all()
    if e != "exp4":
        assert sens.sum() == 3 * df["participant_id"].nunique()
        assert (df.loc[sens, "response_num"] % 1 != 0).mean() > 0.6  # decimals really occur
    else:
        assert not sens.any()
    col = {
        "This drink would taste very nice": "water_reward_1",
        "This drink would be very refreshing": "water_reward_2",
        "This drink would make me feel energised": "water_reward_4",
        "I would really enjoy drinking this drink": "water_reward_5",
        "This drink is healthy": "water_health_1",
        "This drink would help me reach my health goals": "water_health_2",
        "This drink would be good for my body in the long-term": "water_health_3",
        "How attractive do you find this drink?": "water_attr_1",
        "How much would you like to drink this drink right now?": "water_des_1",
        "I imagine drinking it": "water_sens _1",
        "I imagine its taste": "water_sens _5",
        "I Imagine what it will feel like in my mouth": "water_sens _6",
    }
    checked = 0
    for key, c in col.items():
        m = df["outcome"].str.contains(re.escape(key) + r" Only return")
        if not m.any():
            continue
        ids = df.loc[m, "participant_id"].str.removeprefix("osf_s4kwv:")
        want = pd.to_numeric(raw.loc[ids, c]).to_numpy()
        assert (want == df.loc[m, "response_num"].to_numpy()).all(), (e, c)
        checked += 1
    assert checked == (9 if e == "exp4" else 11)
    assert not df["outcome"].str.contains("pay|pounds", case=False).any()  # WTP not built


def _authors(e: str) -> set[str]:
    return set(pd.read_csv(RAW / "authors_rdata_csv" / f"p3_{e}.csv")["response_id"])


@needs
@pytest.mark.parametrize("e", ["exp4", "exp5", "exp6"])
def test_sample_rederived_from_raw(e: str) -> None:
    r = _raw(e)
    dur = pd.to_numeric(r["Duration (in seconds)"])
    ready = r["study_instructions"] == "I confirm that I am ready to begin"
    fin = r["Finished"].astype(str).str.upper() == "TRUE"
    if e == "exp4":
        age = pd.to_numeric(r["age"], errors="coerce")
        keep = (
            fin
            & ready
            & (age.isna() | age.between(18, 70))
            & (r["currently_living"] != "Other")
            & dur.between(106.5, 1704)
        )
    elif e == "exp5":
        keep = ready & (r["ResponseId"] != "R_1r7kMo0kSTvU8Sy")
    else:
        boxes = [c for c in r.columns if c.startswith("feature_listing")]
        keep = ready & fin & (dur >= 86.375) & r[boxes].notna().any(axis=1)
    mine = set(r.loc[keep, "ResponseId"])
    ids = set(_built(e)["participant_id"].str.removeprefix("osf_s4kwv:"))
    assert mine == ids == _authors(e)
    assert len(ids) == {"exp4": 984, "exp5": 785, "exp6": 907}[e]


@needs
@pytest.mark.parametrize("e", ["exp4", "exp5", "exp6"])
def test_arm_equals_randomiser_record(e: str) -> None:
    df = _built(e).drop_duplicates("participant_id")
    raw = _raw(e).set_index("ResponseId")
    do = raw.loc[df["participant_id"].str.removeprefix("osf_s4kwv:"), "FL_1259_DO"].to_numpy()
    arm = df["condition_num"].to_numpy()
    for a, d in zip(arm, do, strict=True):
        assert d in BLOCK[int(a)]
    assert df["factors"].map(lambda f: f["advert"]).to_numpy().tolist() == [
        ARM[int(a)] for a in arm
    ]


@needs
@pytest.mark.parametrize("e", ["exp4", "exp5", "exp6"])
def test_persona_against_raw(e: str) -> None:
    df = _built(e).drop_duplicates("participant_id")
    raw = _raw(e).set_index("ResponseId")
    n_other = 0
    for pid, pj in zip(df["participant_id"], df["persona"], strict=True):
        p = json.loads(pj)
        r = raw.loc[pid.removeprefix("osf_s4kwv:")]
        x = p["extra"]
        assert set(x) == {
            "country_of_residence",
            "thirst_before_the_adverts",
            "usual_consumption_of_bottled_water",
            "usual_consumption_of_tap_water",
            "usual_consumption_of_sugary_drinks",
        }
        assert x["thirst_before_the_adverts"] == (
            f"{int(r['thirst_2'])} (0 = Not at all thirsty, 50 = Somewhat, 100 = Very thirsty)"
        )
        legend = "(0 = Never, 50 = Sometimes, 100 = Very often)"
        for c, k in (
            ("frequency_1", "bottled_water"),
            ("frequency_2", "tap_water"),
            ("frequency_27", "sugary_drinks"),
        ):
            assert x[f"usual_consumption_of_{k}"] == f"{int(r[c])} {legend}"
        assert x["country_of_residence"] == r["currently_living"]
        if r["gender"] == "Other/Prefer not to say":
            n_other += 1
            assert p["gender"] is None
        else:
            assert p["gender"] == r["gender"]
        age = pd.to_numeric(r["age"], errors="coerce")
        assert (p["age"] is None) == bool(pd.isna(age))
        # no outcome-measure value leaks into the persona
        assert not any(k.startswith("water_") for k in x)
    assert n_other == {"exp4": 4, "exp5": 1, "exp6": 3}[e]


@needs
def test_table1_exp1_means_from_built_rows() -> None:
    df = _built("exp4")
    df["arm"] = df["factors"].map(lambda f: f["advert"])
    for key, want in {
        "How attractive": {"control": 49.5, "health_focused": 47.8, "simulation_enhancing": 49.1},
        "How much would you like": {
            "control": 56.6,
            "health_focused": 54.1,
            "simulation_enhancing": 56.3,
        },
    }.items():
        sub = df[df["outcome"].str.contains(key)]
        got = sub.groupby("arm")["response_num"].mean().round(1).to_dict()
        assert got == want, key
    assert df.groupby("arm")["participant_id"].nunique().to_dict() == {
        "control": 328,
        "health_focused": 328,
        "simulation_enhancing": 328,
    }
