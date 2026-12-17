#!/usr/bin/env python3
"""Write recipes/osf_g65qu_{share,accuracy}.yaml: true and false COVID headlines, UK sample.

    uv run python scripts/gen_osf_g65qu.py --prep    # check the files and write the coded CSVs
    uv run python scripts/gen_osf_g65qu.py           # write the two recipes
    uv run python scripts/gen_osf_g65qu.py --check   # exit 1 if a recipe differs

Arechar AA, Allen J, Berinsky AJ, Cole R, Epstein Z, Garimella K, Gully A, Lu JG, Ross RM,
Stagnaro MN, Zhang Y, Pennycook G & Rand DG, "Understanding and combatting misinformation across
16 countries on six continents", Nature Human Behaviour 7, 1502-1513 (2023),
doi:10.1038/s41562-023-01641-6. Data, surveys and code: OSF g65qu.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/osf_g65qu/, gitignored)
  CR.csv        the authors' data, one row per participant, all 16 countries (54,757); the UK
                is Country == "uk" (2,893). rating_1..rating_45 hold each person's answers to
                the 20 headlines they were shown (blank for the other 25), already recoded 1-6
                by the .qsf's RecodeValues (asserted).
  Codebook.pdf  the authors' codebook (variable meanings and codes).
  CPUK.qsf      the UK Qualtrics survey as deposited. THE AUTHORITY ON EVERY WORD BELOW. Its
                SurveyCreationDate is 10 Mar 2022, a year after fielding (22 Feb-15 Mar 2021 in
                the data), so it is a copy the authors made to deposit; it is the only UK
                instrument there is, and its print (CPUK.docx) agrees with it.
  CPUK.docx     the Qualtrics print of the same survey. Its 49 pictures are Qualtrics' logic
                and JavaScript icons (1.4-1.5 KB each), not stimuli.
  230412 CR.do  the authors' Stata code: which ratings they analyse and how (the answer key).
  tips_picture.png  the one picture a respondent saw (see TIPS), fetched from the .qsf's own
                Graphic.php link, kept for provenance only.

LICENCE. OSF g65qu states no licence. rich's ruling of 9 Nov 2026: a missing licence does not
block a build; it is recorded.

THE DESIGN (the .qsf's survey flow; asserted in check_instrument)
  Before anything is shown: two block randomisers draw 10 of the 30 FALSE headlines (h1-h30)
  and 10 of the 15 TRUE ones (h31-h45), and a third draws Condition 1-4 (EvenPresentation).
  Then: consent and a captcha; social media accounts (None ends the survey), an attention item
  (failing it ends the survey) and content types shared; an attention check that does NOT end
  the survey (screener 1b); then by Condition:
    2 (accuracy prompt): one non-COVID headline, msg2, drawn from four, rated for accuracy;
    4 (tips): a screen of four digital-literacy tips;
  then the instructions (one wording for 1, 2 and 4; another for 3), then the Headline block:
  a static loop over the 45 headlines, in a random order ("Randomization": "All"), each page
  shown only if that headline was drawn (dummy == h_k). Conditions 1, 2 and 4 ask "how likely
  would you be to share it?"; Condition 3 asks "is the above headline accurate?". After the
  loop: the CRT, a second attention check, the demographics and other measures, a vignette
  for a separate project, and a debrief that lists the 15 TRUE headlines.

  The headlines were TEXT: the loop page prints `${lm://Field/1}` (the headline) in bold and
  nothing else; there is no picture, source or lede (asserted: no <img> in the loop block).

TWO RECIPES, because the outcome differs:
  osf_g65qu_share     Conditions 1, 2, 4 (share only, accuracy prompt, tips); outcome: sharing.
  osf_g65qu_accuracy  Condition 3 alone; outcome: perceived accuracy. One arm, so the only thing
                      varying is the headline.

WHAT EACH ROW SAYS (the condition)
  The arm's own screens, word-for-word, then the instructions, then the one headline the row is
  about. The template is dense: arm x headline (3 x 45 = 135 cells) for share, headline (45)
  for accuracy; condition_num is the odometer over them.
  - Share only: the instructions, then the headline.
  - Accuracy prompt: the pretest screen (QID1728) word-for-word, then the pretest headline and
    its question. msg2, the headline this person rated, is NOT in the deposit (no column holds
    it; asserted), so the row lists the four it was drawn from, in the .qsf's order, after one
    clause of OURS (CONVENTIONS, "A per-respondent fill the deposit does not hold"): "(Here the
    screen showed one of these four headlines, drawn at random; which one was not recorded:)".
    The question is narrated as asked (CONVENTIONS, "Repeated measures"), OUR words around the
    .qsf's: 'You were asked: "To the best of your knowledge, is the above headline accurate?",
    with options from "Extremely inaccurate" to "Extremely accurate".'
  - Tips: the tips screen (QID1801): its bold title and the four bullets, word-for-word ("Be
    sceptical", the UK spelling). The screen also showed a picture between the title and the
    list (IM_7OtGRaKh6lzyaKF, 521 x 251): a drawing of a woman pointing at a web page, with no
    words in it (looked at; kept as tips_picture.png). It is LEFT OUT: these are text rows, the
    picture carries no words, and describing it would put our words in the stimulus.
  - The instructions (QID1744 / QID1748), word-for-word except "(20 in total)", DROPPED: it is a
    count of the screens to come (CONVENTIONS, "Sequence signposting"; the osf_yu4cg "In total"
    precedent). Their two paragraphs stay two paragraphs.
  - The headline: the loop's field 1, typography normalised (curly quotes straightened; headline
    13 opens with a curly and closes with a straight quote in the .qsf, so both become
    straight). Never its truth.
  NOT in any row: the order of the 20 headlines (randomised; Qualtrics wrote it to the embedded
  field loopOrder, which is not in the deposit; asserted), so a row never cites earlier
  headlines; and the attention checks, which are not stimulus.

THE TRUTH OF A HEADLINE is a factor, never text: the headline dimension's level names read
"h07_false" / "h38_true". h1-h30 are false and h31-h45 true by the .qsf's randomisers (10 of
30, 10 of 15), the authors' code (`real=1 if item_num>30`) and the debrief, whose list of TRUE
headlines is exactly h31-h45 (all three asserted).

OUTCOMES. One per headline k (var rating_k, task_num k-1), condition_vars [Condition, hl_k]
(share) or [hl_k] (accuracy); hl_k is a column of the coded file that is k on every row, so the
headline is assigned per item. Both questions are the .qsf's, word-for-word, on 1-6 with the
.qsf's end labels: "If you were to see the above headline online, how likely would you be to
share it?" (Extremely unlikely .. Extremely likely), and "To the best of your knowledge, is the
above headline accurate?" (Extremely inaccurate .. Extremely accurate). The deposit's ratings
are already 1-6 (the .qsf recodes 7,8,9,11,12,13 and 7,8,14,15,16,17 to 1-6; asserted), so the
recode is the identity. A blank rating is a headline the person was not shown, or did not reach.

SAMPLE. Everyone the authors analyse: the 2,108 UK participants with at least one rating
(their `tookpart`; SI Table S2 "Give ratings" 2,108, of whom 2,078 "Finish ratings"). Failing
the screener-1b attention check did not end the survey and the authors keep those people; so
do we.

PERSONA (asserted against the .qsf's labels and RecodeValues)
  From the panel's records (Lucid: the .qsf's embedded data, and the pre-registration):
  - age; sex (codebook: male = 1, female = 2).
  Asked BEFORE the headlines:
  - social_media_accounts: the .qsf's labels, in its display order, of the accounts ticked
    (Facebook, Twitter, Snapchat, Instagram, WhatsApp, Tiktok, Other; the last is "Other (please
    specify)" in the .qsf, its instruction dropped). Everyone has one: None ends the survey.
  Asked AFTER the headlines, kept because they are demographics or standing facts that no arm
  could move (the osf_yu4cg ruling, which covers post-stimulus FACTS only):
  - education_level (the UK ladder: None .. Postgraduate degree, word-for-word; under its own
    name, as no crosswalk scheme holds it), ethnic_majority_or_minority ("Do you see yourself as
    an ethnic majority or minority in your country?"), town_or_community_size and
    town_or_community_size_growing_up (the .qsf's bands);
  - place_on_the_social_ladder (1 Bottom .. 10 Top), rendered "N on a scale from 1 (Bottom) to
    10 (Top)". Judged a self-placement of standing, not an attitude: the question defines the
    ladder by money, education and jobs, and it is the deposit's only measure of income or
    status. A screen of reading tips or one accuracy question has no route to it.
  RULE (coordinator, 17 Dec 2026, after the independent check): a persona never carries an
  attitude or disposition asked after the stimulus, because the prompt and tips arms could
  plausibly move it. Dropped on that ground: willingness to take risks (risk), trust in people
  met in daily life (trust) and the four World Values Survey items (WVS106, WVS108, WVS176,
  WVS250).
  LEFT OUT (recorded in considered_and_rejected):
  - CRT, CRTi, CRTw and nfc: reflective thinking, measured after the headlines, in the very
    faculty the prompt and tips arms set out to engage; the arm could have moved them, and a
    persona must not carry an effect of the condition.
  - imp_accuracy .. imp_funny (what matters when sharing), political .. none (content one would
    share), vaccine1, vaccine2, tested, cues: in the outcome's domain (sharing, COVID, believing
    news); all but the content types were asked after the headlines.
  - believe: the codebook says 1 = "I don't believe in God" and 4 = "I believe in God"; the
    .qsf's RecodeValues give 1 to "I believe in God". The direction cannot be determined from
    the source, so it is not used.
  - best_worse: the .qsf's answer codes are 15-21 with no recode, the deposit's 1-7; not used.
  - trhelp, trlike, trdislike: judgements of the arm's own screen, asked only in two arms.
  - Postcode, the vignette (not in the deposit), mobile, duration, StartDate: not persona.

NOT BUILT. The prompt arm's pretest rating (not in the deposit); the attention checks; the
CRT and the measures above.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls and none were approved. Its four
questions are answered from the files: the assignment is Condition (and the per-item headline);
the persona is the list above; the non-answers are blanks (the deposit has no missing codes);
the condition has no questionnaire directives beyond the display logic read above.

ANSWER KEY (tests/test_gen_osf_g65qu.py, from the BUILT rows): SI Table S2 (2,108 rated, 2,078
rated all 20), SI Table S4's UK means (ladder 5.50, minority 0.20, town
size 3.42 and 3.25 growing up) and Table S5's 41% with a degree among those aged 25-64; and the
authors' pre-registered model (230412 CR.do, Figure 5: rating rescaled to 0-1 on veracity, the
three arm dummies and their interactions) fitted to the built rows against the same model fitted
to the deposit by the .do file's own steps, transcribed in the test.
"""

from __future__ import annotations

import argparse
import html
import json
import re
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_g65qu"
RAW = REPO / "data" / "raw" / STUDY_ID
DEPOSIT = RAW / "CR.csv"
QSF = RAW / "CPUK.qsf"
COUNTRY = "uk"
EXPERIMENTS = ("share", "accuracy")
ARMS_OF = {"share": (1, 2, 4), "accuracy": (3,)}
N_UK, N_RATED, N_FINISHED = 2_893, 2_108, 2_078  # SI Table S2, United Kingdom
N_HEADLINES, N_FALSE = 45, 30
RATINGS = [f"rating_{k}" for k in range(1, N_HEADLINES + 1)]


def recipe_path(exp: str) -> Path:
    return REPO / "recipes" / f"{STUDY_ID}_{exp}.yaml"


def data_file(exp: str) -> str:
    return f"{STUDY_ID}_{exp}.csv"


# --- the words (the .qsf, word for word; asserted in check_instrument) ---------------------
PRETEST = [
    "First, we would like to pretest an actual news headline for future studies. We are "
    "interested in whether people think it is accurate or not.",
    "We only need you to give your opinion about the accuracy of a single headline. We will "
    "then continue on to the primary task.",
]
PRETEST_CLAUSE = (
    "(Here the screen showed one of these four headlines, drawn at random; which one was not "
    "recorded:)"
)
ACCURACY_Q = "To the best of your knowledge, is the above headline accurate?"
ACCURACY_LABELS = ("Extremely inaccurate", "Extremely accurate")
PRETEST_ASKED = (
    f'You were asked: "{ACCURACY_Q}", with options from "{ACCURACY_LABELS[0]}" to '
    f'"{ACCURACY_LABELS[1]}".'
)
TIPS_TITLE = "Think carefully about the news with these tips"
TIPS = [
    "Be sceptical of headlines.",
    "Investigate the source.",
    "Watch for unusual formatting.",
    "Check the evidence.",
]
INSTR_LEAD = "For this study, you will be presented with a set of news headlines about COVID-19."
INSTR_DROPPED = "(20 in total)"
INSTR_SHARE = (
    "We are interested in the extent to which you would consider sharing them on social media "
    "if you saw them."
)
INSTR_ACCURACY = "We are interested in whether you think the information is accurate."
SHARE_Q = "If you were to see the above headline online, how likely would you be to share it?"
SHARE_LABELS = ("Extremely unlikely", "Extremely likely")
ARM_NAMES = {1: "share_only", 2: "accuracy_prompt", 3: "accuracy_rating", 4: "tips"}

# --- persona -------------------------------------------------------------------------------
SEX = {1: "Male", 2: "Female"}  # codebook: male = 1, female = 2
MINORITY = {1: "Ethnic minority", 2: "Ethnic majority"}
# The social media dummies, in the .qsf's display order (ChoiceOrder), with its labels.
ACCOUNTS = [
    ("fb", "Facebook"),
    ("tw", "Twitter"),
    ("sn", "Snapchat"),
    ("ig", "Instagram"),
    ("wh", "WhatsApp"),
    ("ti", "Tiktok"),
    ("ot", "Other"),
]
# field -> (deposit column, QID, low code, high code, low label, high label)
SCALES: dict[str, tuple[str, str, int, int, str, str]] = {
    "place_on_the_social_ladder": ("SES", "QID1398", 1, 10, "Bottom", "Top"),
}
# field -> (deposit column, QID): a labelled single choice, label from the .qsf via its recode.
LABELLED: dict[str, tuple[str, str]] = {
    "education_level": ("Edu", "QID1372"),
    "town_or_community_size": ("urbanrural", "QID1768"),
    "town_or_community_size_growing_up": ("urchild", "QID1792"),
}
PERSONA_FIELDS = [
    "age",
    "sex",
    "social_media_accounts",
    *LABELLED,
    "ethnic_majority_or_minority",
    *SCALES,
]
CANONICAL = {"age", "sex"}  # Persona's own fields; the rest go to `extra` under these names


# --- reading the instrument ----------------------------------------------------------------
def plain(s: str) -> str:
    s = re.sub(r"<(?:br|/?div|/?p|/?li|/?ul)\b[^>]*>", " ", s or "")
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s).replace("\xa0", " ")
    return re.sub(r"\s+", " ", s).strip()


def straight(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"'}.items():
        s = s.replace(a, b)
    return s


@cache
def qsf() -> dict[str, Any]:
    out: dict[str, Any] = json.loads(QSF.read_text())
    return out


def by_qid() -> dict[str, dict[str, Any]]:
    return {
        e["PrimaryAttribute"]: e["Payload"] for e in qsf()["SurveyElements"] if e["Element"] == "SQ"
    }


def blocks() -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for e in qsf()["SurveyElements"]:
        if e["Element"] == "BL":
            pl = e["Payload"]
            for b in pl.values() if isinstance(pl, dict) else pl:
                out[b["Description"]] = b
    return out


def headlines_raw() -> list[str]:
    loop = blocks()["Headline"]["Options"]["LoopingOptions"]["Static"]
    assert list(loop) == [str(k) for k in range(1, N_HEADLINES + 1)]
    for k, item in loop.items():
        assert item["2"] == k and item["3"] == "${e://Field/h" + k + "}", k
    return [loop[str(k)]["1"] for k in range(1, N_HEADLINES + 1)]


def headlines() -> list[str]:
    """The 45 headlines, typography normalised; index k-1 is headline k."""
    return [straight(h) for h in headlines_raw()]


def pretest_headlines() -> list[str]:
    flow = next(e for e in qsf()["SurveyElements"] if e["Element"] == "FL")["Payload"]["Flow"]
    found: list[str] = []

    def walk(items: list[dict[str, Any]]) -> None:
        for x in items:
            for ed in x.get("EmbeddedData", []):
                if ed["Field"] == "msg2":
                    found.append(straight(ed["Value"]))
            walk(x.get("Flow", []))

    walk(flow)
    return found


def flow_facts() -> dict[str, Any]:
    flow = next(e for e in qsf()["SurveyElements"] if e["Element"] == "FL")["Payload"]["Flow"]
    by_id = {b["ID"]: name for name, b in blocks().items()}
    rands = [f for f in flow if f["Type"] == "BlockRandomizer"]
    fields = [[ed["Field"] for x in r["Flow"] for ed in x["EmbeddedData"]] for r in rands]
    order: list[str] = []

    def walk(items: list[dict[str, Any]]) -> None:
        for x in items:
            if x["Type"] in ("Block", "Standard"):
                order.append(by_id[x["ID"]])
            walk(x.get("Flow", []))

    walk(flow)
    return {
        "randomisers": [(int(r["SubSet"]), f) for r, f in zip(rands, fields, strict=True)],
        "order": order,
        "conditions": [x["EmbeddedData"][0]["Value"] for x in rands[2]["Flow"]],
    }


def check_instrument() -> None:
    """Every word the rows carry, and every design fact the docstring states, from the .qsf."""
    q = by_qid()
    facts = flow_facts()
    assert facts["randomisers"][0] == (10, [f"h{k}" for k in range(1, N_FALSE + 1)])
    assert facts["randomisers"][1] == (10, [f"h{k}" for k in range(N_FALSE + 1, 46)])
    assert facts["randomisers"][2] == (1, ["Condition"] * 4)
    assert facts["conditions"] == ["1", "2", "3", "4"]
    order = facts["order"]
    want = ["Acc Pre Q", "Condition 4 prompt image", "Instructions", "Headline", "CRT"]
    assert [b for b in order if b in want] == want, order
    assert order.index("Headline") < order.index("Demographics") < order.index("Comments/ Length")
    # The headline loop: random order, every page shown only if drawn, text only.
    hb = blocks()["Headline"]
    assert hb["Options"]["LoopingOptions"]["Randomization"] == "All"
    assert [e["QuestionID"] for e in hb["BlockElements"]] == ["QID1727", "QID1750", "QID1425"]
    for qid, cond, op, question, choices in (
        ("QID1727", "3", "NotEqualTo", SHARE_Q, ["7", "8", "9", "11", "12", "13"]),
        ("QID1750", "3", "EqualTo", ACCURACY_Q, ["7", "8", "14", "15", "16", "17"]),
    ):
        p = q[qid]
        assert "<img" not in p["QuestionText"]
        assert plain(p["QuestionText"]) == "${lm://Field/1} " + question, qid
        dl = p["DisplayLogic"]["0"]
        assert (dl["0"]["LeftOperand"], dl["0"]["Operator"], dl["0"]["RightOperand"]) == (
            "Condition",
            op,
            cond,
        )
        assert (dl["1"]["LeftOperand"], dl["1"]["RightOperand"]) == ("dummy", "${lm://Field/3}")
        assert [str(c) for c in p["ChoiceOrder"]] == choices
        assert {k: int(v) for k, v in p["RecodeValues"].items()} == {
            c: i for i, c in enumerate(choices, 1)
        }
        labels = [plain(p["Choices"][c]["Display"]) for c in choices]
        lo, hi = SHARE_LABELS if qid == "QID1727" else ACCURACY_LABELS
        assert (labels[0], labels[-1]) == (lo, hi), qid
    # The truth of each headline: the debrief lists exactly h31-h45 as TRUE.
    debrief = q["QID1822"]
    assert "Below, you can see all of the TRUE headlines" in plain(debrief["QuestionText"])
    true_listed = [straight(plain(c["Display"])) for c in debrief["Choices"].values()]
    assert true_listed == headlines()[N_FALSE:]
    # The pretest screen and its question (Condition 2).
    assert plain(q["QID1728"]["QuestionText"]) == " ".join(PRETEST)
    assert plain(q["QID1820"]["QuestionText"]) == "${e://Field/msg2} " + ACCURACY_Q
    nr = q["QID1820"]
    nr_labels = [plain(nr["Choices"][str(c)]["Display"]) for c in nr["ChoiceOrder"]]
    assert (nr_labels[0], nr_labels[-1]) == ACCURACY_LABELS
    assert len(pretest_headlines()) == 4
    # The tips screen (Condition 4): title, one picture, four bullets.
    tips_html = q["QID1801"]["QuestionText"]
    assert tips_html.count("<img") == 1 and "IM_7OtGRaKh6lzyaKF" in tips_html
    assert plain(tips_html) == f"{TIPS_TITLE} " + " ".join(TIPS)
    assert re.findall(r"<li>(.*?)</li>", tips_html) == TIPS
    # The instructions, one per outcome.
    for qid, second in (("QID1744", INSTR_SHARE), ("QID1748", INSTR_ACCURACY)):
        text = plain(q[qid]["QuestionText"])
        assert text == f"{INSTR_LEAD[:-1]} {INSTR_DROPPED}. {second}", (qid, text)
    # The persona labels.
    assert [str(c) for c in q["QID1650"]["ChoiceOrder"]][:7] == ["1", "2", "3", "4", "5", "8", "6"]
    shown = [plain(q["QID1650"]["Choices"][c]["Display"]) for c in ("1", "2", "3", "4", "5", "8")]
    assert shown == [label for _, label in ACCOUNTS[:6]]
    assert plain(q["QID1650"]["Choices"]["6"]["Display"]) == "Other (please specify)"
    assert [plain(c["Display"]) for c in q["QID1798"]["Choices"].values()] == list(
        MINORITY.values()
    )
    for _field, (_col, qid, lo, hi, lo_label, hi_label) in SCALES.items():
        p = q[qid]
        if p["QuestionType"] == "Matrix":  # a bipolar row: the end labels are the statement
            ends = plain(next(iter(p["Choices"].values()))["Display"]).split(":")
            ends = [re.sub(r"^\d+ - ", "", e) for e in ends]
            assert [int(v) for v in p["RecodeValues"].values()] == list(range(lo, hi + 1))
        else:
            disp = [plain(p["Choices"][str(c)]["Display"]) for c in p["ChoiceOrder"]]
            ends = [re.sub(r"^\d+ - |^-?\d+ ", "", d) for d in (disp[0], disp[-1])]
            assert [int(p["RecodeValues"][str(c)]) for c in p["ChoiceOrder"]] == list(
                range(lo, hi + 1)
            ), qid
        assert ends == [lo_label, hi_label], (qid, ends)


def labelled(qid: str) -> dict[int, str]:
    """Deposit code -> the .qsf's label, through its RecodeValues."""
    p = by_qid()[qid]
    return {
        int(p["RecodeValues"][str(c)]): plain(p["Choices"][str(c)]["Display"]) for c in p["Choices"]
    }


# --- reading the deposit -------------------------------------------------------------------
@cache
def deposit() -> pd.DataFrame:
    df = pd.read_csv(DEPOSIT, low_memory=False)
    return df[df["Country"] == COUNTRY].copy()


def check_deposit(uk: pd.DataFrame) -> pd.DataFrame:
    """The UK rows the authors analyse (`tookpart`), with every fact the build rests on."""
    assert len(uk) == N_UK and uk["id"].is_unique
    assert not [c for c in uk.columns if re.search(r"loop|order|msg|headline|^h\d", c, re.I)]
    rated = uk[uk[RATINGS].notna().any(axis=1)]
    assert len(rated) == N_RATED
    n = rated[RATINGS].notna().sum(axis=1)
    assert (n == 20).sum() == N_FINISHED
    assert (rated[RATINGS[:N_FALSE]].notna().sum(axis=1) <= 10).all()
    assert (rated[RATINGS[N_FALSE:]].notna().sum(axis=1) <= 10).all()
    assert set(rated[RATINGS].stack().dropna().astype(int)) == set(range(1, 7))
    assert (rated[RATINGS].stack().dropna() % 1 == 0).all()
    assert set(rated["Condition"]) == {1, 2, 3, 4}
    # Demographics exist only for people who rated (the others were screened out).
    rest = uk.drop(rated.index)
    assert rest[["Edu", "SES", "Minority", "urbanrural", "risk", "trust"]].isna().all().all()
    assert set(rated["sex"]) == set(SEX) and rated["age"].between(18, 99).all()
    assert (rated["no"] == 0).all()
    acc = rated[[c for c, _ in ACCOUNTS]]
    assert (acc.sum(axis=1) >= 1).all() and set(acc.stack().dropna()) <= {0, 1}
    assert set(rated["Minority"].dropna()) == set(MINORITY)
    for _f, (col, qid) in LABELLED.items():
        assert set(rated[col].dropna().astype(int)) <= set(labelled(qid)), col
    for _f, (col, _q, lo, hi, _l, _h) in SCALES.items():
        assert rated[col].dropna().between(lo, hi).all() and (rated[col].dropna() % 1 == 0).all()
    return rated


def scale_text(value: Any, lo: int, hi: int, lo_label: str, hi_label: str) -> str | None:
    if pd.isna(value):
        return None
    return f"{int(value)} on a scale from {lo} ({lo_label}) to {hi} ({hi_label})"


def persona(rec: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {"age": int(rec["age"]), "sex": SEX[int(rec["sex"])]}
    out["social_media_accounts"] = ", ".join(lab for col, lab in ACCOUNTS if rec[col] == 1)
    for field, (col, qid) in LABELLED.items():
        v = rec[col]
        out[field] = None if pd.isna(v) else labelled(qid)[int(v)]
    v = rec["Minority"]
    out["ethnic_majority_or_minority"] = None if pd.isna(v) else MINORITY[int(v)]
    for field, (col, _q, lo, hi, lo_label, hi_label) in SCALES.items():
        out[field] = scale_text(rec[col], lo, hi, lo_label, hi_label)
    return out


def prep() -> dict[str, pd.DataFrame]:
    """One coded file per recipe: id, Condition, hl_k (= k), rating_k, persona."""
    check_instrument()
    rated = check_deposit(deposit())
    out: dict[str, pd.DataFrame] = {}
    for exp in EXPERIMENTS:
        rows = []
        for rec in rated[rated["Condition"].isin(ARMS_OF[exp])].to_dict("records"):
            w: dict[str, Any] = {"id": int(rec["id"]), "Condition": int(rec["Condition"])}
            for k in range(1, N_HEADLINES + 1):
                w[f"hl_{k}"] = k
                v = rec[f"rating_{k}"]
                w[f"rating_{k}"] = None if pd.isna(v) else int(v)
            w |= persona(rec)
            rows.append(w)
        df = pd.DataFrame(rows).sort_values("id").reset_index(drop=True)
        for k in range(1, N_HEADLINES + 1):
            df[f"rating_{k}"] = df[f"rating_{k}"].astype("Int64")
        out[exp] = df
    assert sum(len(d) for d in out.values()) == N_RATED
    return out


# --- rendering -----------------------------------------------------------------------------
def bullets(items: list[str]) -> str:
    return "\n".join(f"- {s}" for s in items)


def instructions(exp: str) -> str:
    return f"{INSTR_LEAD}\n\n{INSTR_SHARE if exp == 'share' else INSTR_ACCURACY}"


def arm_text(arm: int) -> str:
    """Everything the arm showed before the headline loop, then the instructions."""
    if arm == 1:
        return instructions("share")
    if arm == 2:
        pretest = "\n".join([PRETEST_CLAUSE, bullets(pretest_headlines())])
        return "\n\n".join([*PRETEST, pretest, PRETEST_ASKED, instructions("share")])
    if arm == 4:
        return "\n\n".join([f"{TIPS_TITLE}\n{bullets(TIPS)}", instructions("share")])
    raise ValueError(arm)


def headline_level(k: int) -> str:
    return f"h{k:02d}_{'false' if k <= N_FALSE else 'true'}"


def dimensions(exp: str) -> dict[str, dict[str, Any]]:
    heads = headlines()
    head = {
        "var": "hl_1",
        "levels": {
            k: {"level": headline_level(k), "text": heads[k - 1]} for k in range(1, N_HEADLINES + 1)
        },
    }
    if exp == "accuracy":
        return {"headline": head}
    arms = {
        "var": "Condition",
        "levels": {a: {"level": ARM_NAMES[a], "text": arm_text(a)} for a in ARMS_OF["share"]},
    }
    return {"arm": arms, "headline": head}


def template_text(exp: str) -> str:
    if exp == "accuracy":
        return f"{instructions('accuracy')}\n\n{{headline}}"
    return "{arm}\n\n{headline}"


def outcomes(exp: str) -> list[dict[str, Any]]:
    question, (lo, hi) = (
        (SHARE_Q, SHARE_LABELS) if exp == "share" else (ACCURACY_Q, ACCURACY_LABELS)
    )
    out = []
    for k in range(1, N_HEADLINES + 1):
        o: dict[str, Any] = {
            "var": f"rating_{k}",
            "task_num": k - 1,
            "question": question,
            "scale": {"min": 1, "max": 6, "min_label": lo, "max_label": hi},
        }
        if k > 1:
            o["condition_vars"] = (["Condition"] if exp == "share" else []) + [f"hl_{k}"]
        out.append(o)
    return out


TITLES = {
    "share": (
        "Accuracy prompt or digital-literacy tips before COVID-19 headlines: how likely people "
        "are to share each of 20 true and false headlines, against no intervention (UK adults, "
        "Lucid, February-March 2021)"
    ),
    "accuracy": (
        "How accurate people judge each of 20 true and false COVID-19 headlines (UK adults, "
        "Lucid, February-March 2021; the accuracy-rating arm of a sharing experiment)"
    ),
}
LICENCE = (
    "OSF g65qu states no licence. Built under rich's ruling of 9 Nov 2026 that a missing "
    "licence does not block a build; recorded here."
)
PAPER = (
    "Arechar AA, Allen J, Berinsky AJ, Cole R, Epstein Z, Garimella K, Gully A, Lu JG, Ross RM, "
    'Stagnaro MN, Zhang Y, Pennycook G & Rand DG, "Understanding and combatting misinformation '
    'across 16 countries on six continents", Nature Human Behaviour 7, 1502-1513 (2023), '
    "doi:10.1038/s41562-023-01641-6. Data, surveys and code: OSF g65qu."
)

CONSIDERED_AND_REJECTED = {
    "CRT": "reflective thinking (with CRTi, CRTw, nfc), measured after the headlines, in the "
    "faculty the prompt and tips arms set out to engage, so possibly moved by the arm",
    "imp_accuracy": "what matters when sharing (with the other imp_ items): the outcome's "
    "domain, asked after the headlines",
    "political": "content types one would share (with sports .. none): the outcome's domain",
    "vaccine1": "COVID vaccination intent (with vaccine2, tested): the outcome's domain, asked "
    "after the headlines",
    "cues": "party or evidence when forming opinions: about believing claims, asked after",
    "believe": "codebook and .qsf disagree on the direction of the codes (1 = no belief in "
    "the codebook, 1 = belief in the .qsf's recode); cannot be determined",
    "best_worse": "the .qsf's codes are 15-21 with no recode, the deposit's 1-7",
    "trhelp": "judgements of the arm's own screen (with trlike, trdislike), two arms only",
    "risk": "a disposition asked after the headlines (with trust, WVS106, WVS108, WVS176, "
    "WVS250): the prompt and tips arms could move it, and a persona carries no post-stimulus "
    "attitude",
    "pass_Attention1": "an attention check, not persona or outcome",
}


def notes(exp: str, n_people: int) -> str:
    if exp == "share":
        what = f"""\
This recipe: the three sharing arms (Conditions 1, 2, 4), {n_people:,} people. Share only: the
instructions, then the headline. Accuracy prompt: first a screen asking for the accuracy of
one non-COVID headline, then the instructions. Tips: a screen of four digital-literacy tips,
then the instructions. Outcome: "If you were to see the above headline online, how likely
would you be to share it?", 1-6. The accuracy-rating arm is osf_g65qu_accuracy."""
    else:
        what = f"""\
This recipe: the accuracy-rating arm (Condition 3), {n_people:,} people, who were asked of each
headline "To the best of your knowledge, is the above headline accurate?", 1-6, instead of
whether they would share it. One arm; the headline is what varies. The three sharing arms are
osf_g65qu_share."""
    return f"""\
{PAPER}

GENERATED by scripts/gen_osf_g65qu.py; every judgement is in its docstring.

UK adults on Lucid, 22 Feb-15 Mar 2021, all of them social media users (none ends the survey).
Each was shown 20 of 45 COVID-19 headlines, 10 of 30 false and 10 of 15 true, one per page in
a random order, under one of four randomised arms. The headlines were plain text (no picture,
source or lede). Built: the 2,108 who rated at least one headline (the authors' sample; 2,078
rated all 20); failing the in-survey attention check did not end the survey and is kept.

{what}

WORDING. The deposited UK .qsf (CPUK.qsf; its .docx print agrees), word-for-word, typography
normalised. Each row: the arm's screens, the instructions, and one headline. DROPPED: "(20 in
total)" from the instructions (a count of screens to come). The order of the 20 headlines was
not recorded, so a row never names earlier ones. The truth of each headline is a factor
(level names hNN_false / hNN_true), never text.

OURS, in the accuracy-prompt arm only: the pretest headline a person rated (one of four, drawn
at random) is not in the deposit, so the row lists the four after the clause "(Here the screen
showed one of these four headlines, drawn at random; which one was not recorded:)", and narrates
its question as asked: 'You were asked: "To the best of your knowledge, is the above headline
accurate?", with options from "Extremely inaccurate" to "Extremely accurate".' The " - " bullets
are layout. LEFT OUT, tips arm: a picture between the tips' title and list, a drawing of a woman
pointing at a web page with no words in it.

PERSONA: age and sex (panel records); social media accounts (asked before the headlines);
education (the UK ladder, word-for-word), ethnic majority or minority, size of town now and
growing up, and place on the social ladder (a self-placement of standing), asked after the
headlines and kept as demographics and standing facts. Not used: every attitude or disposition
asked after the headlines, which an arm could move (willingness to take risks, trust, four
World Values Survey items); the CRT and need for cognition; what matters when sharing, content shared,
COVID vaccination and testing, party-or-evidence, belief in God (the codebook and .qsf disagree
on its direction), and the arm-evaluation items.

LICENCE: none stated on OSF g65qu; built under rich's ruling of 9 Nov 2026.

Reproduced from the built rows: SI Tables S2, S4 and S5 (UK), and the authors' pre-registered
model fitted to the deposit by their .do file; see tests/test_gen_osf_g65qu.py."""


def recipe(exp: str) -> dict[str, Any]:
    # Built from the coded file --prep wrote, so the recipe consumes that step's output.
    coded = pd.read_csv(RAW / data_file(exp))
    seen = set(coded["Condition"])
    assert seen == set(ARMS_OF[exp]), seen
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": exp,
        "title": TITLES[exp],
        "data_file": data_file(exp),
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": notes(exp, len(coded)),
        "condition": {
            "considered_and_rejected": CONSIDERED_AND_REJECTED,
            "template": {"text": template_text(exp), "dimensions": dimensions(exp)},
        },
        "outcomes": outcomes(exp),
        "response_recode": {i: i for i in range(1, 7)},
        "missing_codes": [],
        "persona_map": {field: field for field in PERSONA_FIELDS},
    }


def dump(exp: str) -> str:
    return yaml.dump(recipe(exp), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        for exp, df in prep().items():
            path = RAW / data_file(exp)
            df.to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)} ({len(df):,} people)")
        return 0
    status = 0
    for exp in EXPERIMENTS:
        text, path = dump(exp), recipe_path(exp)
        if args.check:
            same = path.exists() and path.read_text() == text
            print(("matches " if same else "DIFFERS ") + path.name)
            status |= 0 if same else 1
        else:
            path.write_text(text)
            print(f"wrote {path.relative_to(REPO)}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
