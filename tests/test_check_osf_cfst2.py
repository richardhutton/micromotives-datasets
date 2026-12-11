"""Independent checker tests for osf_cfst2 (Borghi et al., future anxiety, UK 16-26).

Written by the checker, not the maker. It does not import scripts/gen_osf_cfst2.py: expected
strings below were transcribed by eye from the three jpgs and read from survey_materials.pdf
(pdftotext), and the data are compared against the raw export and the authors' df_long.csv.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path

import pandas as pd
import pytest
import yaml

REPO = Path(__file__).resolve().parents[1]
GH = REPO / "data" / "raw" / "osf_cfst2" / "gh"
RAW_CSV = GH / "01_data" / "raw" / "exp_dat_raw.csv"
LONG_CSV = GH / "01_data" / "analysis" / "df_long.csv"
WIDE_CSV = GH / "01_data" / "analysis" / "df_wide.csv"
PDF = GH / "03_materials" / "survey" / "survey_materials.pdf"
POST_R = REPO / "recipes" / "images" / "osf_cfst2_post.yaml"
CONJ_R = REPO / "recipes" / "images" / "osf_cfst2_conjoint.yaml"
POST_P = REPO / "data" / "processed" / "images" / "osf_cfst2_post.parquet"
CONJ_P = REPO / "data" / "processed" / "images" / "osf_cfst2_conjoint.parquet"
IMAGES = REPO / "data" / "catalog" / "images.json"

pytestmark = pytest.mark.skipif(not GH.exists(), reason="author repository clone absent")

COMMON = (
    "FROM RISING COST OF LIVING TO INFLATION, THE UK IS FACING MANY CHALLENGES. IN THE PAST "
    "THREE YEARS ALONE, PRICES INCREASED BY MORE THAN 20%. HOWEVER, INFLATION RECENTLY CAME "
    "DOWN FOR THE FIRST TIME IN MONTHS, AND TRENDS COULD SHIFT."
)
HEAD = "UKDAILYDIGEST • 1w / United Kingdom / @UKDAILY DIGEST / "
TAIL = " / 45,744 likes / UKDAILYDIGEST "
VIEW = " / View all 2,131 comments / "

# my own reading of the jpgs
EXPECTED = {
    "anxiety": (
        HEAD
        + "COST OF LIVING: REASON FOR CONCERN / "
        + COMMON
        + ' YOUNG PEOPLE FEEL WORRIED ABOUT WHAT LIES AHEAD, WITH MANY SAYING THEY ARE "ANXIOUS '
        'ABOUT THEIR OWN FUTURE AND THAT OF THE COUNTRY".'
        + TAIL
        + "A recent study has revealed that amidst multiple crises young people in the UK feel "
        "worried about their future outlook a... more"
        + VIEW
        + "_chloebaxterx Things are bad rn I honestly feel let down by the idea tech or "
        "innovation will help. I am worried about what is next \U0001f630 / liam.mcr06 well with "
        "prices so high and getting worse by the day I really don't know how I'll ever afford "
        "to do the things I want"
    ),
    "hope": (
        HEAD
        + "COST OF LIVING: REASON FOR OPTIMISM / "
        + COMMON
        + " YOUNG PEOPLE FEEL HOPEFUL ABOUT WHAT LIES AHEAD, WITH MANY SAYING THEY ARE "
        '"OPTIMISTIC ABOUT THEIR OWN FUTURE AND THAT OF THE COUNTRY".'
        + TAIL
        + "A recent study has revealed that despite multiple crises young people in the UK feel "
        "hopeful about their future outlook... more"
        + VIEW
        + "_chloebaxterx Things are bad rn but there is new tech and innovation all the time. "
        "I am certain we can turn things to the better \U0001f60a / liam.mcr06 even if prices "
        "are bad now things will get better, we still get so many chances to pursue the "
        "things we want"
    ),
    "control": (
        HEAD
        + "COST OF LIVING: RECENT DEVELOPMENTS / "
        + COMMON
        + TAIL
        + "A recent study has investigated the current trend of the cost of living crisis. "
        "While in the past years prices increased... more"
        + VIEW
        + "_chloebaxterx it can be useful to see reports like this, helps me to understand the "
        "overall situation a bit better when I see data \U0001f4ca / liam.mcr06 interesting and "
        "tbh always good to keep an eye on how different trends are developing at the time"
    ),
}
INSTRUCTION = (
    "On the next page, you'll see an Instagram post. We're interested in how people engage "
    "with social media, so please take a good look at the post and comments before answering "
    "the questions about the post."
)


def _squash(s: str) -> str:
    s = (
        s.replace("’", "'")
        .replace("‘", "'")
        .replace("“", '"')
        .replace("”", '"')
        .replace("​", "")
        .replace("…", "...")
    )
    return re.sub(r"\s+", " ", s).strip()


def _flat(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


@pytest.fixture(scope="module")
def pdf_text() -> str:
    return _squash(
        subprocess.run(
            ["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True, check=True
        ).stdout
    )


@pytest.fixture(scope="module")
def raw() -> pd.DataFrame:
    return pd.read_csv(RAW_CSV)


@pytest.fixture(scope="module")
def kept(raw: pd.DataFrame) -> pd.DataFrame:
    return raw[raw.pre_attention_exclusion == "include"].reset_index(drop=True)


@pytest.fixture(scope="module")
def post() -> pd.DataFrame:
    return pd.read_parquet(POST_P)


@pytest.fixture(scope="module")
def conj() -> pd.DataFrame:
    return pd.read_parquet(CONJ_P)


def _pid(s: str) -> int:
    return int(s.split(":")[1])


# ---------------------------------------------------------------- 1. condition / images


def test_post_text_in_image_matches_my_reading() -> None:
    cat = json.loads(IMAGES.read_text())
    cat = cat.get("images", cat)
    for arm, want in EXPECTED.items():
        got = cat[f"osf_cfst2_post_{arm}"]["text_in_image"]
        assert _squash(got) == _squash(want), arm


def test_arm_text_quotes_exactly_the_image_text_and_instruction() -> None:
    r = yaml.safe_load(POST_R.read_text())
    assert _squash(r["condition"]["shared_context"]) == INSTRUCTION
    by = {a["factors"]["post"]: a for a in r["condition"]["arms"]}
    assert set(by) == set(EXPECTED)
    for arm, a in by.items():
        assert _squash(a["text"]) == _squash(f'The post: "{EXPECTED[arm]}" <image>'), arm
        assert a["images"] == [f"osf_cfst2_post_{arm}"]


def test_image_files_intact_and_pdf_contains_the_instruction(pdf_text: str) -> None:
    cat = json.loads(IMAGES.read_text())
    cat = cat.get("images", cat)
    for arm in EXPECTED:
        e = cat[f"osf_cfst2_post_{arm}"]
        f = REPO / "data" / e["file"] if not e["file"].startswith("/") else Path(e["file"])
        assert f.exists() and hashlib.sha256(f.read_bytes()).hexdigest() == e["sha256"]
        assert f.name == f"{arm}_stimulus.jpg"  # arm label matches the file the author named
    assert _squash(INSTRUCTION) in pdf_text


def test_descriptions_do_not_name_the_condition_label() -> None:
    cat = json.loads(IMAGES.read_text())
    cat = cat.get("images", cat)
    for arm in EXPECTED:
        d = cat[f"osf_cfst2_post_{arm}"]["description"].lower()
        # describes colours, sky, emoji; must not say "anxiety condition / hope condition"
        assert "condition" not in d and "manipulat" not in d, arm
    d = {a: cat[f"osf_cfst2_post_{a}"]["description"] for a in EXPECTED}
    assert "red" in d["anxiety"] and "yellow" in d["hope"] and "orange" in d["control"]
    assert "dark grey" in d["anxiety"] and "blue" in d["hope"]
    assert "text stops after TRENDS COULD SHIFT" in d["control"]


def test_post_arm_counts_match_authors(post: pd.DataFrame, kept: pd.DataFrame) -> None:
    assert len(kept) == 1895 and post.participant_id.nunique() == 1895
    n = post[post.task_num == 0].groupby("condition_num").size().to_dict()
    assert n == {0: 633, 1: 631, 2: 631}
    # arm per person equals raw exp_condition
    cond = post[post.task_num == 0].set_index("participant_id").condition_num
    name = {0: "anxiety", 1: "hope", 2: "control"}
    for pid, c in cond.items():
        assert kept.loc[kept.id == _pid(pid), "exp_condition"].iloc[0] == name[c]


# ---------------------------------------------------------------- 2. outcomes


def test_outcome_wording_and_scales_in_pdf(pdf_text: str) -> None:
    r = yaml.safe_load(POST_R.read_text())
    stems = []
    for o in r["outcomes"]:
        q = _squash(o["question"])
        if o["var"] == "exp_reaction":
            assert "react with an emoji to the post, which one would you choose" in q
            continue
        if o["var"] == "exp_polinfo":
            assert _flat(q.split(" 1 means")[0]) in _flat(pdf_text)
            continue
        if "_check_" in o["var"]:
            stem, emo = q.split(" ... ")
            assert _flat(stem) in _flat(pdf_text)
            assert f"{emo} 0 (Not at all) - 100 (Very much)" in pdf_text
            assert (o["scale"]["min"], o["scale"]["max"]) == (0, 100)
            continue
        if "_dem_" in o["var"] or "_polpart_" in o["var"]:
            stem, item = re.split(r"(?<=[:?]) ", q, maxsplit=1)
            stems.append(stem)
            assert _flat(item) in _flat(pdf_text), o["var"]
            assert _flat(stem) in _flat(pdf_text)
        else:
            assert _flat(q) in _flat(pdf_text), o["var"]
        s = o["scale"]
        assert (s["min"], s["max"]) == (1, 5)
        assert _flat(s["min_label"]) in _flat(pdf_text) and _flat(s["max_label"]) in _flat(pdf_text)
    assert len(r["outcomes"]) == 21
    # PDF option lists, order and codes
    assert (
        "1. Strongly disagree 2. Disagree 3. Neither agree nor disagree 4. Agree 5. Strongly agree"
        in re.sub(r"\s+", " ", pdf_text)
    )
    assert (
        "1. Very unlikely 2. Unlikely 3. Neither likely nor unlikely 4. Likely 5. Very likely"
        in re.sub(r"\s+", " ", pdf_text)
    )
    emo = [c for c in pdf_text if c in "\U0001f621\U0001f630\U0001f60c\U0001f60a\U0001f604"]
    assert emo == list("\U0001f621\U0001f630\U0001f60c\U0001f60a\U0001f604")
    q0 = r["outcomes"][0]["question"]
    assert (
        '1 means "\U0001f621"; 2 means "\U0001f630"; 3 means "\U0001f60c"; '
        '4 means "\U0001f60a"; 5 means "\U0001f604"' in q0
    )


def test_emoji_labels_follow_pdf_order_and_condition_pattern(kept: pd.DataFrame) -> None:
    """Angry, Anxious, Calm, Hopeful, Happy = codes 1..5 (the PDF's emoji order). The data
    are labels only, so the mapping rests on the authors' figure code; check it also makes
    substantive sense: Anxious modal under anxiety, Calm modal under control."""
    w = pd.read_csv(WIDE_CSV)
    ct = w.groupby("exp_condition").exp_reaction.value_counts().unstack()
    assert ct.loc["anxiety"].idxmax() == "Anxious"
    assert ct.loc["control"].idxmax() == "Calm"
    assert ct.loc["hope", "Hopeful"] > ct.loc["hope", "Happy"]
    assert ct.loc["anxiety", "Hopeful"] < ct.loc["hope", "Hopeful"]


def test_post_responses_equal_raw_not_reverse_coded(post: pd.DataFrame, kept: pd.DataFrame) -> None:
    r = yaml.safe_load(POST_R.read_text())
    code = {"Angry": 1, "Anxious": 2, "Calm": 3, "Hopeful": 4, "Happy": 5}
    k = kept.set_index("id")
    pid = post.participant_id.map(_pid)
    for o in r["outcomes"]:
        sub = post[post.task_num == o["task_num"]]
        ids = sub.participant_id.map(_pid)
        if o["var"] == "exp_reaction":
            want = k.loc[ids, "exp_reaction"].map(code).to_numpy()
        elif o["var"] == "exp_polinfo":
            want = (
                k.loc[ids, "exp_polinfo"].str.startswith("Yes").map({True: 1, False: 2}).to_numpy()
            )
        elif o["var"] in ("exp_share", "exp_like"):
            lab = [
                "Very unlikely",
                "Unlikely",
                "Neither likely nor unlikely",
                "Likely",
                "Very likely",
            ]
            want = k.loc[ids, o["var"]].map({v: i + 1 for i, v in enumerate(lab)}).to_numpy()
        else:
            want = k.loc[ids, o["var"]].to_numpy()
        assert (sub.response_num.to_numpy() == want).all(), o["var"]
    assert pid.notna().all()
    # exact item-to-wording pairing, by the item's own wording, never reversed:
    pair = {
        "exp_dem_censor_media": "censor media sources",
        "exp_dem_one_party": "only one political party",
        "exp_dem_question_vote": "right to vote must be questioned",
        "exp_dem_respect_elections": "respect the results of elections",
        "exp_dem_ignore_courts": "ignore court rulings",
        "exp_dem_ignore_parliament": "parliament hinders the work of the government",
        "exp_dem_bend_law": "bend the law",
        "exp_polpart_explain_vote": "Explain to friends or family",
        "exp_polpart_share_story": "story on social media",
        "exp_polpart_send_video": "TikTok",
        "exp_polpart_discuss_online": "comments sections",
        "exp_polpart_protest": "legal protest",
    }
    for o in r["outcomes"]:
        if o["var"] in pair:
            assert pair[o["var"]] in o["question"], o["var"]
    # only the one pro-democracy item is agreed with on average
    d = post[post.task_num.between(3, 9)].groupby("task_num").response_num.mean()
    assert d.idxmax() == 6 and d[6] > 3.4 and d[[3, 4, 7, 8, 9]].max() < 3.0


def test_emotion_sliders_integers_in_range(post: pd.DataFrame) -> None:
    e = post[post.task_num.between(16, 20)].response_num
    assert e.between(0, 100).all() and (e == e.round()).all()


# ---------------------------------------------------------------- 3. conjoint

ATTR_ORDER = ["Sex", "Age", "Political party", "Recent behaviour", "Reputation"]


def _parse(cond: str) -> tuple[dict[str, tuple[str, str]], str]:
    tail = cond.split("Later in the survey:")[1]
    lines = [ln for ln in tail.strip().split("\n") if " | " in ln and not ln.startswith("|")]
    out = {}
    order = []
    for ln in lines:
        a, x, y = [t.strip() for t in ln.split(" | ")]
        out[a] = (x, y)
        order.append(a)
    assert order == ATTR_ORDER, order
    return out, tail


def test_conjoint_rows_match_raw_profile_and_choice(conj: pd.DataFrame, kept: pd.DataFrame) -> None:
    k = kept.set_index("id")
    assert len(conj) == 4 * 1895
    for _, row in conj.iterrows():
        t = int(row.task_num) + 1
        i = _pid(row.participant_id)
        prof, _ = _parse(row.condition)
        for side, n in (("A", 1), ("B", 2)):
            idx = 0 if side == "A" else 1
            assert prof["Sex"][idx] == k.at[i, f"exp_choice{t}_sex{n}"]
            assert prof["Age"][idx] == str(k.at[i, f"exp_choice{t}_age{n}"])
            assert prof["Political party"][idx] == k.at[i, f"exp_choice{t}_party{n}"]
            assert prof["Recent behaviour"][idx] == k.at[i, f"exp_choice{t}_dem{n}"]
            assert prof["Reputation"][idx] == k.at[i, f"exp_choice{t}_eco{n}"]
        want = 1 if k.at[i, f"exp_conjoint{t}"] == "Candidate A" else 2
        assert row.response_num == want
        post_arm = k.at[i, "exp_condition"]
        assert row.condition_images == [f"osf_cfst2_post_{post_arm}"] or list(
            row.condition_images
        ) == [f"osf_cfst2_post_{post_arm}"]


def test_conjoint_against_authors_long_file(conj: pd.DataFrame) -> None:
    """df_long: candidate 1 = A, 2 = B within trial; conjoint_choice is 1 for the chosen one."""
    long = pd.read_csv(LONG_CSV)
    assert {"trial", "candidate", "conjoint_choice"} <= set(long.columns)
    sample = conj.sample(600, random_state=0)
    for _, row in sample.iterrows():
        i, t = _pid(row.participant_id), int(row.task_num) + 1
        sub = long[(long.id == i) & (long.trial == t)].sort_values("candidate")
        assert len(sub) == 2
        prof, _ = _parse(row.condition)
        assert list(sub.conjoint_sex) == list(prof["Sex"])
        assert [str(a) for a in sub.conjoint_age] == list(prof["Age"])
        assert list(sub.conjoint_party) == list(prof["Political party"])
        assert list(sub.conjoint_eco) == list(prof["Reputation"])
        chosen_pos = int(sub.reset_index(drop=True).conjoint_choice.idxmax()) + 1
        assert chosen_pos == row.response_num


def test_attribute_order_evidence(pdf_text: str, raw: pd.DataFrame) -> None:
    """The maker called the fixed order 'inference from silence'. It is stronger than that:
    the PDF's own screenshot of a real round (page 6, an image) shows exactly this order and
    the raw columns/design string are in this sequence. It still cannot PROVE the order never
    varied, since one screenshot is one draw, but nothing found contradicts it."""
    assert (
        "Imagine that the following two candidates run for the 2029 General Election:" in pdf_text
    )
    cols = [c for c in raw.columns if c.startswith("exp_choice1_") and c.endswith("1")]
    assert [c.split("_")[2][:-1] for c in cols] == ["sex", "age", "party", "dem", "eco"]
    # nothing in the instrument says order was randomised
    assert not re.search(r"(order|rows?)[^.]{0,40}randomi[sz]", pdf_text, re.I)


def test_conjoint_has_no_repeated_prompt(conj: pd.DataFrame) -> None:
    d = conj.groupby(["participant_id", "condition", "outcome"]).size()
    assert (d == 1).all()


def test_behaviour_is_full_raw_sentence(conj: pd.DataFrame) -> None:
    sentences = set()
    for c in conj.condition:
        prof, _ = _parse(c)
        sentences.update(prof["Recent behaviour"])
    assert len(sentences) == 8
    assert all(s.startswith(("Said ", "Supported ")) and len(s) > 40 for s in sentences)
    assert all("/" not in s for s in sentences)


# ---------------------------------------------------------------- 4. persona

POLITICAL = ("left_right", "progressive", "feeling", "polpart", "party_id", "aut_", "dem_", "mii")


def test_persona_matches_raw_and_excludes_outcome_domains(
    post: pd.DataFrame, kept: pd.DataFrame
) -> None:
    k = kept.set_index("id")
    first = post.drop_duplicates("participant_id")
    for _, row in first.iterrows():
        p = json.loads(row.persona)
        i = _pid(row.participant_id)
        assert p["age"] == k.at[i, "age"]
        assert p["gender"] == k.at[i, "gender"].capitalize()
        assert p["region"].lower() == k.at[i, "region"].lower()
        assert p["urban_rural"] == k.at[i, "urbanicity"]
        assert p["extra"]["born_in_the_UK"] == k.at[i, "born_in_country"]
        assert p["extra"]["living_standard"] == k.at[i, "living_standard"]
        for key, val in p.items():
            assert val is None or not any(t in key for t in POLITICAL)
        for key in p["extra"]:
            assert not any(t in key for t in POLITICAL)
        assert p["party_id"] is None and p["ideology"] is None
    assert first.persona.map(lambda s: 16 <= json.loads(s)["age"] <= 26).all()
    cx = json.loads(first.persona.iloc[0])
    assert "Other" not in {cx["education"]}


def test_exclusion_rule_is_preregistered_pre_treatment_check(raw: pd.DataFrame) -> None:
    assert (raw.pre_attention_exclusion == "include").sum() == 1895
    assert (raw.pre_attention_exclusion == "exclude").sum() == 94
    assert len(raw) == 1989


def test_crosswalk_calls_consistent_with_precedent() -> None:
    edu = json.loads((REPO / "data/catalog/persona_crosswalk_education.json").read_text())
    emp = json.loads((REPO / "data/catalog/persona_crosswalk_employment.json").read_text())
    e = edu["schemes"]["uk_osf_cfst2"]
    assert e["1-4 GCSEs A*-C or equivalent"] == "High school"
    assert e["Primary education"] == "Less than high school"
    assert (
        e["2 or more A-levels or equivalent"]
        == edu["schemes"]["uk_yougov_18"]["GCE A level or Higher Certificate"]
    )
    assert e["Ph.D, D.Phil or equivalent"] == "Bachelors to postgraduate"
    w = emp["schemes"]["uk_osf_cfst2"]
    assert w["Unemployed"] == emp["schemes"]["uk_yougov_8"]["Unemployed"] == "Unemployed looking"
    assert w["In school"] == w["At university"] == emp["schemes"]["uk_k369t_osf"]["Student"]
    # every raw education / work label is covered (or declared absent)
    raw = pd.read_csv(RAW_CSV)
    assert set(raw.education.unique()) - {"Other"} <= set(e)
    assert set(raw.work_situation.unique()) <= set(w)


# ---------------------------------------------------------------- 5. recipe.py change


def test_level_images_validator_rejects_mismatch_and_accepts_match() -> None:
    from micromotives_datasets.recipe import Level

    with pytest.raises(ValueError):
        Level(level="x", text="a <image>", images=[])
    with pytest.raises(ValueError):
        Level(level="x", text="a", images=["id"])
    Level(level="x", text="a <image>", images=["id"])
    Level(level="y", text="plain")


# ---------------------------------------------------------------- 6. merge-and-read


def test_rendered_rows_read_sensibly(post: pd.DataFrame, conj: pd.DataFrame) -> None:
    for df in (post, conj):
        c = df.condition
        assert not c.str.contains(r"\{|\}|None|nan", regex=True).any()
        assert not c.str.contains("Scenario|previous page|Round \\d", regex=True).any()
        # the label 'anxiety'/'hope' never appears as a condition name in text
        assert not c.str.contains("anxiety condition|hope condition", regex=True).any()
        assert df.condition_images.map(lambda x: len(x) == 1).all()
        assert df.outcome.str.len().min() > 20
