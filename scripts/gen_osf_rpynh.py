#!/usr/bin/env python3
"""Write the osf_rpynh image recipe: a gambling welcome-bonus advert, shown with or without
a worked example of its wagering requirement, then how attractive the offer is and (without
the example only) how much a £50 depositor must wager.

    uv run python -I scripts/gen_osf_rpynh.py --catalogue   # (re)write this study's images.json entries
    uv run python -I scripts/gen_osf_rpynh.py               # write the derived data file and the recipe
    uv run python -I scripts/gen_osf_rpynh.py --check       # exit 1 if any of them differs

Torrance J, Wright S, Newall P, Quigley M, Crawford T, Dymond S, "(Mis)Comprehension and
(Mistaken) Attractiveness of Financial Gambling Inducements among UK Bettors", Journal of
Gambling Studies (2026), https://doi.org/10.1007/s10899-026-10491-6 (Swansea repository copy,
cronfa 71678, saved to data/raw/osf_rpynh/paper/). OSF project rpynh ("(Mis)comprehension and
perceived attractiveness of financial gambling inducements among UK bettors"), preregistered as
OSF uvn6d (23 June 2025). Every file of the project was fetched through the OSF API into
data/raw/osf_rpynh/ (gitignored): Data/Quantitative/INDUCEMENT DATA.sav,
Data/Qualitative/INDUCEMENT QUAL DATA.xlsx, Materials/Inducement_study.qsf, the two condition
pictures in Materials/, and seven "Supplementary content" examples of other operators' offers
(not shown to respondents: the .qsf references none of them). LICENCE, read from the API
(nodes/rpynh -> licenses/5ad7979bc69830002d8190e2): "CC-By Attribution-ShareAlike 4.0
International". Every file used is pinned by sha256 below.

SAMPLE (paper, Method): UK adults on Prolific, fluent in English, who had gambled on something
other than only the lottery in the past 12 months; 600 recruited, 15 flagged by Prolific as
too fast excluded, 585 analysed. The .sav holds exactly those 585 (asserted) and no
identifier at all (the Prolific ID was not deposited), so participant_id is the respondent's
1-based position in the .sav. All 585 are built.

THE DESIGN AND THE MAPPING, FROM THE INSTRUMENT, NOT INFERRED. The .qsf's survey flow is:
consent, the "message" block (QID22), then a BlockRandomizer (SubSet 1, EvenPresentation)
over two groups: "Typical", which sets embedded data Condition = "1" and shows block Typical
(QID28, QID23, QID26), and "Improved", which sets Condition = "2" and shows block Improved
(QID29, QID24); then the qualitative block, demographics and gambling, and the PGSI. The
.sav's `Condition` is that embedded field (291 x 1, 294 x 2; the paper's control n = 291,
worked example n = 294). QID28 is a display item whose only content is Qualtrics library
graphic IM_7R2FTwMLsZYr46W; QID29 is IM_8weYHqRjtQjQZrU. Both graphics were fetched from the
survey's own Graphic.php URLs (still served on 11 Dec 2026) and are the pictures catalogued:
IM_7R2F is the bare advert, IM_8weY the same advert with the boxed "Wagering Example" below
it. Independently, the .sav's `Offer_estimate` (QID26, in block Typical only) is present for
exactly the 291 Condition 1 respondents and absent for all 294 Condition 2 respondents
(asserted), so code 1 is the Typical block in the data as well as in the flow. QID30 (a third
graphic, IM_aeICm8F8ed5VhVc, the advert with "Terms and conditions apply") and QID25
(Attract_control) sit in the "Trash / Unused Questions" block and were never fielded.
  WHY THE QUALTRICS FILES AND NOT THE OSF PNGS. Materials/Worked example condition stimuli.png
carries a small grey square over "Min Deposit" and "expires" that the fielded graphic does not
(compared by eye at full size); the fielded file is what respondents saw. The OSF control png
is the same advert as IM_7R2F at a larger size (1194 x 858 against 1000 x 716). The OSF pngs
are the licensed deposit of these stimuli; the paper's Fig. 1 prints the same two panels.
"The operator logo was cropped out of the original stimuli" (paper): no operator is named on
either picture.

CONDITION. shared_context is QID22 word-for-word: "On the next page, you will be presented
with an image of a gambling offer (sometimes called financial inducement or incentive). Please
ensure that you look at it, and answer truthfully." "On the next page" points at the advert,
which is in the same row (the osf_cfst2 precedent), so it is not a sequence signpost. The arm
text is OUR "The offer:" then every word printed on the picture in quotation marks
(TEXT_IN_IMAGE, transcribed from the fielded graphics at full size; " / " between blocks,
line wraps joined with a space, the underlining of "any" and "See full terms." not marked),
then `<image>`. The worked example's words are also printed in the paper (Inducement
Stimuli) and in the .qsf's later debrief (QID31), which agree (asserted for the .qsf).
Factor `offer`: typical (condition_num 0, Condition 1) / worked_example (1, Condition 2).

OUTCOMES (each on the advert's own page: blocks Typical and Improved have no page break).
  - task 0, `Attractiveness`: "Using the scale below, please indicate how attractive you find
    this offer" (QID23 = QID24 word-for-word, asserted; the .sav merges them into one
    column). 1 "Very unattractive" .. 6 "Very attractive" (the .qsf's choices and the
    .sav's value labels agree, asserted). Even scale, no midpoint. Both arms.
  - task 1, `Offer_estimate`: "If you deposit £50 using this offer, how much money are you
    required to wager before any bonus winnings can be withdrawn?" (QID26). Typical arm only,
    by design (the Improved block has no such question). THE RISKIEST JUDGEMENT: this is
    built as an outcome, although it has a correct answer (£750) that a careful reader can
    work out from the advert. It is not a recall or attention check (CONVENTIONS): the
    advert is on the same page, the question is the authors' primary outcome (H1), and the
    point is that people get it wrong (269 of 291 underestimated, median £500), so a model
    that computes the right answer scores badly; it measures how people read an offer. The
    qprms numeracy items (Q13-Q15) are the precedent for building calculation questions.
    The box was a free text entry with no validation (.qsf: Validation Type None); the .sav
    holds the authors' numeric `Offer_estimate` ("Estimate of the inducement true cost"),
    integers 0-1500, so a typed "£500" is already read as 500 by the authors; the typed
    strings are not deposited. Scale 0 to 100,000,000 with no labels (an open box has no
    bound; the qprms convention for open amounts, rather than the largest answer given, which
    here would be twice the correct answer and so a hint). The question carries "£" itself.
  NOT BUILT: `Offer_AbsDeviation` (the authors' |estimate - 750|); the qualitative opinion
  box (QID31, open text, asked of everyone after the debrief; the xlsx holds the answers
  without any identifier); the Prolific ID.

PERSONA, all asked AFTER the advert and after the debrief (QID31) that showed everyone the
worked example; the paper reports no arm difference in age, gender, ethnicity, gambling
frequency or PGSI (t(583) = 0.92 for PGSI), which the test reproduces from the built rows.
  - age (19-82); gender ("What is your gender?": Male / Female; "Prefer not to say", 2,
    left absent; "Non-binary / third gender" offered, chosen by nobody);
  - ethnicity, scheme uk_osf_rpynh in data/catalog/persona_crosswalk_ethnicity.json (the
    five options White, Black, Asian, Mixed-race, Other, each its ONS group; read, not asked
    of Jev; "Mixed-race" is the only new label, the others already map identically);
  - "How often do you gamble?" word-for-word (Hardly ever / Monthly / Weekly / Everyday);
  - the forms of gambling engaged with in the last 12 months, two fields (Online, In person:
    the side-by-side grid's two columns), each the ticked options in the .qsf's order joined
    with ", "; a column with nothing ticked is left absent, never rendered as "none";
  - the nine PGSI items, answers word-for-word, under the same keys as rhfd6 (the same
    team's study; "in relation to the previous 12 months" is the block's instruction).
    The PGSI total and category are the authors' derivations, not answers, and are not
    mapped. The gambling items are in the outcome's domain; rhfd6 (same authors, a gambling
    outcome) is the precedent for keeping them: they are the authors' preregistered
    covariate and a behavioural history, not a reaction to the advert.

INDEPENDENT REFERENCE (tests/test_gen_osf_rpynh.py, from the BUILT rows): the paper's arm Ns,
attractiveness means, SDs and 95% CIs, the ANOVA F and eta squared, Levene's F, every
comprehension count (269 under, 16 correct, 6 over; median 500; range 0-1500), the Wilcoxon
W and z, the PGSI < 2 / >= 2 split with its underestimation rates and Mann-Whitney U, the
Kruskal-Wallis H over PGSI categories, the ordinal logit's three coefficients, Table 1 (by
arm) and the randomisation checks.

Jev (scripts/recipe_prep.py) was not run: it is a paid call (rich's cost rule), and every
question it asks is answered by the instrument: the assignment is the flow's embedded field
`Condition`, the persona columns carry their own question wording as variable labels, and the
only non-answer label is gender's "Prefer not to say".
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_rpynh"
EXPERIMENT = "offer"
RAW = REPO / "data" / "raw" / STUDY_ID
SAV = RAW / "Data" / "Quantitative" / "INDUCEMENT DATA.sav"
QSF = RAW / "Materials" / "Inducement_study.qsf"
GRAPHICS = RAW / "qualtrics_graphics"
OSF_PNG = {
    "typical": RAW / "Materials" / "Control condition stimuli.png",
    "worked_example": RAW / "Materials" / "Worked example condition stimuli.png",
}
DATA_FILE = RAW / f"{STUDY_ID}_{EXPERIMENT}.csv"
RECIPE = REPO / "recipes" / "images" / f"{STUDY_ID}_{EXPERIMENT}.yaml"
CATALOG = REPO / "data" / "catalog" / "images.json"

# sha256 of every input, as fetched on 11 Dec 2026 (OSF's own hashes for the OSF files).
PINNED = {
    SAV: "13d3d80ea13438af3af3eadaf1c8c29f5a507bcc8e8de16d68c7f334e81d1b1f",
    QSF: "a56bcf76d492d644233eb097bb10f0edeb4f1626381832807114396bed59658d",
    OSF_PNG["typical"]: "770159e5b2d103a882becda02d46fd67cf906ae516b31e2e44f2f98437ea55e7",
    OSF_PNG["worked_example"]: "357e31dc5b1c8be9a6786308ecdffa24fcb648b3327c07291d225a028be098bb",
    # The fielded Qualtrics graphics, fetched 11 Dec 2026.
    GRAPHICS / "IM_7R2FTwMLsZYr46W.png": (
        "c6813b67ca572bcf7f4601484b5588fbf89bbcbe4bc44267d5c5cc7c784dc2ff"
    ),
    GRAPHICS / "IM_8weYHqRjtQjQZrU.png": (
        "da28f4792bae615dd86a0a5bfd6bb6cec7eb59f622fbc23e7993534d14bd18f2"
    ),
}

N = 585
ARM_N = {1: 291, 2: 294}

# Condition code -> (arm name, condition_num, flow group, block question ids, graphic).
ARMS: dict[int, tuple[str, int, str, list[str], str]] = {
    1: ("typical", 0, "Typical", ["QID28", "QID23", "QID26"], "IM_7R2FTwMLsZYr46W"),
    2: ("worked_example", 1, "Improved", ["QID29", "QID24"], "IM_8weYHqRjtQjQZrU"),
}

LICENCE = (
    "CC BY-SA 4.0 (OSF project rpynh's licence, named by the OSF API \"CC-By "
    'Attribution-ShareAlike 4.0 International"), https://osf.io/rpynh.'
)

INSTRUCTION = (
    "On the next page, you will be presented with an image of a gambling offer (sometimes "
    "called financial inducement or incentive). Please ensure that you look at it, and answer "
    "truthfully."
)
LEAD = "The offer:"  # ours

_ADVERT = [
    "Welcome Bonus",
    "Get 150% up to £150 on your first deposit!",
    "18+ | begambleaware.org | New accounts only. Min Deposit £10, 10x Wagering. Claim offer "
    "within 7 days, bonus expires after 30 days, debit card or instant banking only. Game "
    "contributions vary, max. stake applies. See full terms.",
]
WORKED = (
    "If you deposit £50 and receive a £75 bonus, your total balance is £125. To meet the 10x "
    "wagering requirement, you must wager £750 (10 x £75 bonus) before any bonus winnings "
    "become withdrawable."
)
TEXT_IN_IMAGE: dict[str, str] = {
    "typical": " / ".join(_ADVERT),
    "worked_example": " / ".join([*_ADVERT, f"Wagering Example: {WORKED}"]),
}

_PICTURE = (
    "A landscape advert for an online gambling welcome offer. On the right, a man with "
    "shoulder-length dark hair and a moustache, wearing a dark red velvet jacket over a black "
    "polo neck and a headset microphone, looks at the viewer; behind him a red studio set with "
    "large curved arches. The lower part of the picture is a dark translucent band carrying "
    "the text in white: 'Welcome Bonus' in large letters, the offer line beneath it, and the "
    "terms in smaller type ending with an underlined 'See full terms.' No operator name or "
    "logo appears."
)
DESCRIPTIONS: dict[str, str] = {
    "typical": _PICTURE,
    "worked_example": _PICTURE
    + " Below the advert, a black box with a red border holds a centred three-line note in "
    "white: 'Wagering Example:' in red, then the worked calculation, with the word 'any' "
    "underlined.",
}

ATTRACT_Q = "Using the scale below, please indicate how attractive you find this offer"
ATTRACT = [
    "Very unattractive",
    "Unattractive",
    "Slightly unattractive",
    "Slightly attractive",
    "Attractive",
    "Very attractive",
]
ESTIMATE_Q = (
    "If you deposit £50 using this offer, how much money are you required to wager before any "
    "bonus winnings can be withdrawn?"
)
ESTIMATE_MAX = 100_000_000  # an open box: the qprms bound for typed amounts

# --- persona ---
GENDER_Q = "What is your gender?"
GENDER = ["Male", "Female", "Non-binary / third gender", "Prefer not to say"]
GENDER_MISSING = "Prefer not to say"
ETHNICITY = ["White", "Black", "Asian", "Mixed-race", "Other"]
FREQUENCY = ["Hardly ever", "Monthly", "Weekly", "Everyday"]
FORMS = [
    ("sports_betting", "Sports betting"),
    ("slots", "Slots"),
    ("lottery", "Lottery"),
    ("poker", "Poker"),
    ("blackjack", "Blackjack"),
    ("roulette", "Roulette"),
    ("scratchcards", "Scratch cards"),
    ("bingo", "Bingo"),
    ("other", "Other"),
]
PGSI_ANSWERS = ["Never", "Sometimes", "Most of the time", "Almost always"]
PGSI_ITEMS = [
    "Have you bet more than you could really afford to lose?",
    "Have you needed to gamble with larger amounts of money to get the same feeling of excitement?",
    "Have you gone back on another day to try to win back the money you lost?",
    "Have you borrowed money or sold anything to gamble?",
    "Have you felt that you might have a problem with gambling?",
    "Have people criticised your betting or told you that you had a gambling problem, whether "
    "or not you thought it was true?",
    "Have you felt guilty about the way you gamble or what happens when you gamble?",
    "Has gambling caused you any health problems, including stress or anxiety?",
    "Has your gambling caused any financial problems for you or your household?",
]
FORMS_ONLINE = "forms_of_gambling_engaged_with_in_the_last_12_months_online"
FORMS_IN_PERSON = "forms_of_gambling_engaged_with_in_the_last_12_months_in_person"


def pgsi_key(item: str) -> str:
    """The rhfd6 key: 'in the previous 12 months' + the item, snake-cased."""
    words = re.sub(r"[^a-z0-9 ]", "", f"in the previous 12 months {item}".lower())
    return "_".join(words.split())


PERSONA_MAP: dict[str, str] = {
    "age": "age",
    "gender": "gender",
    "ethnicity": "ethnicity",
    "how_often_do_you_gamble": "gambling_frequency",
    FORMS_ONLINE: "forms_online",
    FORMS_IN_PERSON: "forms_in_person",
    **{pgsi_key(item): f"PGSI_{i}" for i, item in enumerate(PGSI_ITEMS, 1)},
}


def plain(s: str) -> str:
    """HTML to text, typography normalised (CONVENTIONS): words never change."""
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------------------
# Inputs
# ---------------------------------------------------------------------------


def sha256(path: Path) -> str:
    from micromotives_datasets.images import sha256_of

    return sha256_of(path)


def graphic(im: str) -> Path:
    return GRAPHICS / f"{im}.png"


def check_pins() -> None:
    for path, want in PINNED.items():
        assert sha256(path) == want, path


@cache
def qsf() -> dict[str, Any]:
    data: dict[str, Any] = json.loads(QSF.read_text())
    return data


def questions() -> dict[str, dict[str, Any]]:
    return {
        e["Payload"]["QuestionID"]: e["Payload"]
        for e in qsf()["SurveyElements"]
        if e["Element"] == "SQ"
    }


def blocks() -> dict[str, dict[str, Any]]:
    out = {}
    for e in qsf()["SurveyElements"]:
        if e["Element"] == "BL":
            p = e["Payload"]
            for b in p.values() if isinstance(p, dict) else p:
                if isinstance(b, dict):
                    out[b["Description"]] = b
    return out


def check_instrument() -> None:
    """The flow, the arms' pictures and every word used, read from the .qsf."""
    flow = next(e for e in qsf()["SurveyElements"] if e["Element"] == "FL")["Payload"]["Flow"]
    by_id = {b["ID"]: name for name, b in blocks().items()}
    top = [by_id.get(f.get("ID", ""), f["Type"]) for f in flow]
    assert top == [
        "EmbeddedData",
        "Default Question Block",
        "message",
        "BlockRandomizer",
        "Qual",
        "Demographics and gambling behaviour",
        "PGSI",
        "Block 8",
    ], top
    rnd = flow[3]
    assert rnd["SubSet"] == 1 and rnd["EvenPresentation"] is True
    q = questions()
    for (code, (_, _, group, qids, im)), g in zip(ARMS.items(), rnd["Flow"], strict=True):
        assert g["Description"] == group
        (ed,) = g["Flow"][0]["EmbeddedData"]
        assert (ed["Field"], ed["Value"]) == ("Condition", str(code))
        block = blocks()[group]
        assert by_id[g["Flow"][1]["ID"]] == group
        elements = block["BlockElements"]
        assert [x["Type"] for x in elements] == ["Question"] * len(qids), "one page"
        assert [x["QuestionID"] for x in elements] == qids
        shown = q[qids[0]]["QuestionText"]
        assert re.findall(r"IM=(IM_\w+)", shown) == [im] and plain(shown) == ""
    # The message page, word-for-word.
    assert [x["QuestionID"] for x in blocks()["message"]["BlockElements"]] == ["QID22"]
    assert plain(q["QID22"]["QuestionText"]) == INSTRUCTION
    # Attractiveness: the same words and options in both arms.
    for qid in ("QID23", "QID24"):
        assert plain(q[qid]["QuestionText"]) == ATTRACT_Q
        choices = q[qid]["Choices"]
        assert [choices[str(k)]["Display"] for k in q[qid]["ChoiceOrder"]] == ATTRACT
    # The estimate: open text, no number validation, Typical block only.
    assert plain(q["QID26"]["QuestionText"]) == ESTIMATE_Q
    assert q["QID26"]["QuestionType"] == "TE"
    assert q["QID26"]["Validation"]["Settings"]["Type"] == "None"
    # The debrief repeats the worked example's numbers (in its own tense).
    debrief = plain(q["QID31"]["QuestionText"])
    assert "you would need to wager £750 (10 x £75 bonus) before any bonus winnings" in debrief
    # Never fielded: the third picture and its question are in the trash block.
    trash = [x["QuestionID"] for x in blocks()["Trash / Unused Questions"]["BlockElements"]]
    assert {"QID25", "QID30"} <= set(trash)
    # Persona questions.
    assert plain(q["QID8"]["QuestionText"]) == GENDER_Q
    assert [q["QID8"]["Choices"][k]["Display"] for k in map(str, range(1, 5))] == GENDER
    assert [q["QID9"]["Choices"][str(k)]["Display"] for k in range(1, 6)] == ETHNICITY
    assert plain(q["QID10"]["QuestionText"]) == "How often do you gamble?"
    assert [q["QID10"]["Choices"][str(k)]["Display"] for k in range(1, 5)] == FREQUENCY
    assert [q["QID11"]["Choices"][str(k)]["Display"] for k in range(1, 10)] == [
        lab for _, lab in FORMS
    ]
    assert plain(q["QID12"]["QuestionText"]) == (
        "Please use the choices to answer the following questions in relation to the previous "
        "12 months"
    )
    for i, item in enumerate(PGSI_ITEMS, 13):
        assert plain(q[f"QID{i}"]["QuestionText"]) == item
        assert [q[f"QID{i}"]["Choices"][str(k)]["Display"] for k in range(1, 5)] == PGSI_ANSWERS


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


@cache
def sav() -> tuple[pd.DataFrame, Any]:
    import pyreadstat

    df, meta = pyreadstat.read_sav(str(SAV), apply_value_formats=False)
    assert len(df) == N
    return df, meta


def labels(meta: Any, col: str) -> dict[int, str]:
    return {int(k): v for k, v in meta.variable_value_labels[col].items()}


def derive() -> pd.DataFrame:
    df, meta = sav()
    labs = meta.column_names_to_labels
    assert df["Condition"].value_counts().to_dict() == ARM_N
    # The estimate was asked in block Typical only: present for code 1, absent for code 2.
    asked = df["Offer_estimate"].notna()
    assert (asked == (df["Condition"] == 1)).all()
    est = df.loc[asked, "Offer_estimate"]
    assert (est == est.round()).all() and est.between(0, ESTIMATE_MAX).all()
    assert ((est - 750).abs() == df.loc[asked, "Offer_AbsDeviation"]).all()
    assert labels(meta, "Attractiveness") == dict(enumerate(ATTRACT, 1))
    assert df["Attractiveness"].isin(range(1, 7)).all()
    assert labs["Attractiveness"] == ATTRACT_Q

    out = pd.DataFrame({"participant_id": range(1, N + 1)})
    out["Condition"] = df["Condition"].astype(int)
    out["Attractiveness"] = df["Attractiveness"].astype(int)
    out["Offer_estimate"] = df["Offer_estimate"].astype("Int64")

    # Persona, as the labels respondents chose.
    assert df["age"].between(18, 100).all() and (df["age"] == df["age"].round()).all()
    out["age"] = df["age"].astype(int)
    assert labels(meta, "gender") == dict(enumerate(GENDER, 1))
    gender = df["gender"].astype(int).map(dict(enumerate(GENDER, 1)))
    out["gender"] = gender.where(gender != GENDER_MISSING)
    assert labels(meta, "ethnicity") == dict(enumerate(ETHNICITY, 1))
    out["ethnicity"] = df["ethnicity"].astype(int).map(dict(enumerate(ETHNICITY, 1)))
    assert labels(meta, "Gambling_frequency") == dict(enumerate(FREQUENCY, 1))
    out["gambling_frequency"] = (
        df["Gambling_frequency"].astype(int).map(dict(enumerate(FREQUENCY, 1)))
    )
    for prefix, col, where in (
        ("O", "forms_online", "Online"),
        ("IP", "forms_in_person", "In person"),
    ):
        ticked = []
        for _, rec in df.iterrows():
            chosen = []
            for stem, lab in FORMS:
                v = rec[f"{prefix}_{stem}"]
                assert pd.isna(v) or v == 1
                if v == 1:
                    assert labs[f"{prefix}_{stem}"].endswith(f" - {where} - {lab}")
                    chosen.append(lab)
            ticked.append(", ".join(chosen) if chosen else None)
        out[col] = ticked
    for i, item in enumerate(PGSI_ITEMS, 1):
        col = f"PGSI_{i}"
        assert labs[col] == item
        assert labels(meta, col) == dict(enumerate(PGSI_ANSWERS))
        out[col] = df[col].astype(int).map(dict(enumerate(PGSI_ANSWERS)))
    for col in ["age", "ethnicity", "gambling_frequency", *(f"PGSI_{i}" for i in range(1, 10))]:
        assert out[col].notna().all(), col
    return out


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------


def image_id(arm: str) -> str:
    return f"{STUDY_ID}_{arm}"


def arm_text(arm: str) -> str:
    return f'{LEAD} "{TEXT_IN_IMAGE[arm]}" <image>'


def arms() -> list[dict[str, Any]]:
    return [
        {
            "raw": code,
            "condition_num": num,
            "factors": {"offer": name},
            "text": arm_text(name),
            "images": [image_id(name)],
        }
        for code, (name, num, _, _, _) in ARMS.items()
    ]


def outcomes(data: pd.DataFrame) -> list[dict[str, Any]]:
    given = sorted(int(v) for v in data["Offer_estimate"].dropna().unique())
    return [
        {
            "var": "Attractiveness",
            "task_num": 0,
            "question": ATTRACT_Q,
            "scale": {"min": 1, "max": 6, "min_label": ATTRACT[0], "max_label": ATTRACT[-1]},
            "response_recode": {i: i for i in range(1, 7)},
        },
        {
            "var": "Offer_estimate",
            "task_num": 1,
            "question": ESTIMATE_Q,
            "scale": {"min": 0, "max": ESTIMATE_MAX},
            "response_recode": {v: v for v in given},
        },
    ]


TITLE = (
    "A gambling welcome-bonus advert (150% up to £150, 10x wagering), shown as typically "
    "advertised or with a worked example of the true wagering cost, then how attractive the "
    "offer is and how much a £50 depositor must wager (UK adults who gamble, 2025)"
)

NOTES = "\n\n".join(
    [
        'Torrance J et al., "(Mis)Comprehension and (Mistaken) Attractiveness of Financial '
        'Gambling Inducements among UK Bettors", Journal of Gambling Studies (2026), '
        "doi 10.1007/s10899-026-10491-6. OSF project rpynh (data, .qsf, pictures), "
        "preregistration uvn6d. CC BY-SA 4.0.",
        "GENERATED by scripts/gen_osf_rpynh.py; every judgement is in its docstring.",
        "SAMPLE. 585 UK adults on Prolific who had gambled on more than the lottery in the past "
        "year, after the authors' 15 too-fast exclusions; all built. The .sav has no "
        "identifier, so participant_id is the row's position in it.",
        'CONDITION. The page before the advert (QID22) word-for-word, then OUR words "The '
        "offer:\", the advert's printed words in quotation marks (transcribed from the fielded "
        "Qualtrics graphics) and the picture. Two arms from the flow's BlockRandomizer: "
        "typical (Condition 1, IM_7R2FTwMLsZYr46W, 291) and worked_example (Condition 2, "
        "IM_8weYHqRjtQjQZrU, the same advert with a boxed 'Wagering Example', 294). The "
        "fielded graphics are used, not the OSF pngs: the OSF worked-example png carries a "
        "stray grey square the fielded one does not.",
        "OUTCOMES. Attractiveness, 1 'Very unattractive' .. 6 'Very attractive' (both arms). "
        "The wager estimate (typical arm only, by design): the authors' primary comprehension "
        "outcome, built because people's answers are mostly wrong (median 500 against 750), "
        "so it measures how an offer is read, not whether the screen was read; a free text box "
        "whose numeric reading is the authors' `Offer_estimate`; scale 0 to 100,000,000, the "
        "qprms bound for an open amount. Not built: the authors' absolute deviation, the "
        "open opinion box, the Prolific ID.",
        "PERSONA (all asked after the advert and the debrief; the arms do not differ). Age, "
        "gender ('Prefer not to say' absent), ethnicity (scheme uk_osf_rpynh), how often they "
        "gamble, the forms of gambling engaged with online and in person in the last 12 months "
        "(ticked options; nothing ticked left absent), the nine PGSI items word-for-word "
        "(rhfd6's keys). PGSI total and category are not answers and are not mapped.",
        "REFERENCE: the paper's means, SDs, CIs, ANOVA, comprehension counts, nonparametric "
        "tests, ordinal logit, Table 1 and randomisation checks, reproduced from the built "
        "rows (tests/test_gen_osf_rpynh.py).",
    ]
)


def recipe(data: pd.DataFrame) -> dict[str, Any]:
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": EXPERIMENT,
        "title": TITLE,
        "data_file": DATA_FILE.name,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "participant_id",
        "notes": NOTES,
        "condition": {
            "source_var": "Condition",
            "shared_context": INSTRUCTION,
            "factors": ["offer"],
            "considered_and_rejected": {
                "Offer_AbsDeviation": "the authors' |estimate - 750|, derived, not an answer",
                "PGSI_Total": "the authors' sum of the nine PGSI items (each item is mapped)",
                "PGSI_category": "the authors' banding of PGSI_Total",
            },
            "arms": arms(),
        },
        "outcomes": outcomes(data),
        "response_recode": {i: i for i in range(1, 7)},
        "missing_codes": [],
        "persona_map": PERSONA_MAP,
        "persona_missing": {},
    }


def dump(obj: dict[str, Any]) -> str:
    return yaml.dump(obj, Dumper=yaml.SafeDumper, sort_keys=False, allow_unicode=True, width=100)


# ---------------------------------------------------------------------------
# Image catalogue
# ---------------------------------------------------------------------------


def catalogue_entries() -> dict[str, dict[str, str]]:
    out = {}
    for _, (name, _, group, qids, im) in ARMS.items():
        f = graphic(im)
        out[image_id(name)] = {
            "file": str(f.relative_to(REPO / "data")),
            "sha256": sha256(f),
            "source": (
                f"Qualtrics library graphic {im}, the only content of display item {qids[0]} "
                f"in block {group!r} of the Inducement study survey (Materials/"
                "Inducement_study.qsf, OSF https://osf.io/rpynh/); fetched 11 Dec 2026 from "
                f"https://swanseachhs.eu.qualtrics.com/CP/Graphic.php?IM={im}. The OSF "
                f"deposit's copy is Materials/{OSF_PNG[name].name}."
            ),
            "licence": LICENCE,
            "text_in_image": TEXT_IN_IMAGE[name],
            "description": DESCRIPTIONS[name],
        }
    return out


def write_catalogue() -> None:
    current = json.loads(CATALOG.read_text())
    current.update(catalogue_entries())
    CATALOG.write_text(json.dumps(current, indent=2, ensure_ascii=False))


def catalogue_matches() -> bool:
    current = json.loads(CATALOG.read_text())
    return all(current.get(k) == v for k, v in catalogue_entries().items())


# ---------------------------------------------------------------------------


def outputs() -> dict[Path, str]:
    check_pins()
    check_instrument()
    data = derive()
    return {DATA_FILE: data.to_csv(index=False), RECIPE: dump(recipe(data))}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="exit 1 if any output differs")
    ap.add_argument(
        "--catalogue", action="store_true", help="write this study's images.json entries"
    )
    args = ap.parse_args()
    if args.catalogue:
        check_pins()
        check_instrument()
        write_catalogue()
        print(f"updated {CATALOG.relative_to(REPO)} ({len(ARMS)} {STUDY_ID} entries)")
        return 0
    files = outputs()
    if args.check:
        bad = [p for p, text in files.items() if not p.exists() or p.read_text() != text]
        if not catalogue_matches():
            bad.append(CATALOG)
        for p in bad:
            print(f"DIFFERS: {p.relative_to(REPO)}")
        return 1 if bad else 0
    for p, text in files.items():
        p.write_text(text)
        print(f"wrote {p.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
