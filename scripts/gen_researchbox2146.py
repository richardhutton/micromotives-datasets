#!/usr/bin/env python3
"""Write recipes/researchbox2146_donation.yaml: coronavirus appeals for a malaria charity.

    uv run python scripts/gen_researchbox2146.py --prep    # write the coded data file
    uv run python scripts/gen_researchbox2146.py           # write the recipe
    uv run python scripts/gen_researchbox2146.py --check   # exit 1 if the recipe differs

Geiser A, Lewis J & Small D, "COVID messaging study" (Wharton; ResearchBox 2146, "Impact of
Identifiable Victim Image on Donations", https://researchbox.org/2146, mirrored on Zenodo
record 15039950). CC BY 4.0. AsPredicted #39587 (20 Apr 2020). Prolific, 21 April 2020,
British and American adults (the pre-registration: 1,450 of each). Results summarised by
the authors at https://impact.wharton.upenn.edu/?p=7452 ("Fundraising for an Effective
Cause During an Unrelated Crisis"); no journal article is in the deposit.

THE DESIGN (the .qsf's survey flow, read node by node). Everyone is told they will get a
bonus of 1.00 in their currency and asked whether to donate it to Against Malaria
Foundation (AMF). Three factors, all between people:
- message: control (a description of malaria and AMF only) or one of five arguments that
  open with "Coronavirus has shown just how destructive infectious diseases can be."
  (analogy, comparison, diversion, link, effectiveness), placed before the same
  description, which then begins "Specifically, ...";
- source: for comparison, diversion, link and effectiveness only, whether the argument cites
  the World Health Organization (`authority` 1) or not (0). Control and analogy have no
  such version, so their `source` is "none" like every uncited arm;
- image: whether a photograph (Qualtrics graphic IM_cHmGymHvxHr9cJ7, 555 x 370, QID132, a
  Descriptive Text item with display logic `image` = 1) sits above the appeal. The
  pre-registration calls it "an image of an identifiable victim". It carries no words in the
  .qsf and the picture is not in the deposit.

PICTURE VERDICT. The message and source arms differ in TEXT; the image factor is a picture
and nothing else (the same appeal text whether it is shown or not). So the text arms are
built, and only for the people who were NOT shown the photograph (`image` = 0), whose screen
is wholly words. The `image` = 1 half (1,448 people of the authors' 2,894) goes to the image
list: their screen is the same words plus a picture we do not hold. Building them here with
the picture left out would present a screen they never saw.

ARMS: 10 text arms (control, analogy, and comparison/diversion/link/effectiveness x cited or
not), each its own donation question in the .qsf (QID110, QID6, QID122-QID129), each with
its own export column donate...20 .. donate...29 (the column for each arm is asserted from
the data's own `group` and `authority`, person by person). The arm text is that question's
text: the argument word-for-word (its hyperlink on "World Health Organization" kept as
words), then ${e://Field/control_msg}, resolved from the flow's Embedded Data for the arm
and asserted equal to the `control_msg` the deposit records for every kept person, then the
bonus paragraph. Markup (<b>, <a>) is dropped, &nbsp; is a space. The screen's last
sentence, "Would you like to donate your ${e://Field/currency}1.00 bonus to Against Malaria
Foundation?", is the outcome.

CURRENCY. ${e://Field/currency} is "£" where Qualtrics GeoIP put the respondent in Great
Britain and "$" elsewhere (flow branches FL_42/FL_44). The deposit records it per person
(`currency`, never blank in the sample), so it prints through `value_fills` (CONVENTIONS, "A
per-respondent value the deposit does hold"), word-for-word: "£1.00" or "$1.00". 0 rows
dropped. `units` (pence/cents) is set in the flow but placed in no question text.

SAMPLE. The authors' R script (Code/COVID Messaging Study Code.R), re-implemented here line
for line: drop mobile screen-outs (`mobileexclude`), keep the earliest StartDate per
`id_masked` and then per `ipaddress_masked`, keep DistributionChannel "anonymous" (this
drops 1,400 Qualtrics test responses and 7 previews, which are in the file), a Prolific id,
consent, and Progress 100. That leaves 2,894, and the donation rate by message on those
equals the Wharton page's figures to the percent it prints (49, 55, 52, 56, 52, 56; the
image effect "nearly 10 percentage points": 57.3% against 47.9%, 9.3 points). Built: the 1,446 of them
with `image` = 0.

OUTCOMES.
- task 0, donate: QID110 et al., choices 1 "Yes", 2 "No" (the .qsf recodes them to 1/0 and
  the deposit stores the recode; the coded file puts back the choice codes, so 1 = Yes,
  2 = No, asserted against RecodeValues). ForceResponse ON. Real money: the bonus was paid
  or donated.
- tasks 1-19: the message-rating matrix (QID133 for control, QID53 for the rest; both
  ForceResponse ON, statements in a random order per person, not recorded). Each statement
  is one outcome, 1 "Strongly Disagree" .. 7 "Strongly Agree" (4 "Neither Disagree nor
  Agree"), the export names asserted against ChoiceDataExportTags. The question is the
  screen's own "Please rate your agreement with the following statements." plus the
  statement. LEFT OUT of that question: the screen's header "Here is the message you were
  shown while making your decisions:" and the message it repeats, in grey. The message is
  already the row's condition; the header narrates a sequence the row does not carry. One
  consequence, recorded: for effectiveness cited by the WHO, the repeated message
  (`treat_msg`) reads "charities can prevent it", while the donation screen read "charities
  can effectively prevent it"; the row carries the donation screen's words.

NOT BUILT, with reasons. covid_salience ("... while making your decisions on the previous
pages?": cites the row's position, CONVENTIONS "Sequence signposting"). The four link pages
(learn more about AMF, donate more, newsletter, e-book), recorded only as a click on a
hyperlink (`clicked*`, default 0): no choice was offered, so a response format would be ours.
The open-ended explanation (free text). The COVID-19, malaria and charity attitude questions
asked of everyone after the appeal (not about the stimulus, and possibly moved by it, so
neither outcome nor persona here). Education, employment and race: their .qsf labels are
not all in the persona crosswalks (data/catalog/persona_crosswalk_*.json, outside this
generator's remit), so they are left out rather than passed through unharmonised.

PERSONA. Age (the .qsf's dropdown, labels "18".."100", stored as codes 1..83; the label is
written), gender (Male, Female, Other; "Prefer not to answer" left blank) and ideology (the
.qsf's political orientation labels, "Very left-wing" .. "Very right-wing"). Labels are read
from the .qsf's own choices through its RecodeValues, never typed. Jev
(scripts/recipe_prep.py) was not run: it is a paid call, and the assignment columns are
named in the codebook and set by the survey flow, which this script reads.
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
STUDY_ID = "researchbox2146"
EXPERIMENT = "donation"
RAW = REPO / "data" / "raw" / STUDY_ID
BOX = RAW / "ResearchBox 2146"
QSF = BOX / " Materials" / "COVID messaging study - survey - qsf.qsf"
DEPOSIT = BOX / " Data" / "raw_data_deidentified.csv"
DATA_FILE = f"{STUDY_ID}_{EXPERIMENT}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}_{EXPERIMENT}.yaml"

LICENCE = (
    'CC BY 4.0, stated on the box page https://researchbox.org/2146 ("All content posted '
    'to ResearchBox is under a CC By 4.0 License") and on the Zenodo mirror, record '
    "15039950. Read 10 Dec 2026."
)
PAPER = (
    'Geiser A, Lewis J & Small D, "COVID messaging study", Wharton, April 2020; AsPredicted '
    "#39587. ResearchBox 2146 (https://researchbox.org/2146). Results summarised at "
    "https://impact.wharton.upenn.edu/?p=7452."
)
TITLE = (
    "Would you donate your bonus to Against Malaria Foundation? Appeals that link malaria to "
    "the coronavirus pandemic, with or without the World Health Organization as source "
    "(Britain and the US, April 2020)"
)
IMAGE_ID = "IM_cHmGymHvxHr9cJ7"

# Arm code -> (group, authority, donation question id, export column, factors).
ARMS: dict[int, tuple[str, float | None, str, str]] = {
    1: ("control", None, "QID110", "donate...29"),
    2: ("analogy", None, "QID6", "donate...20"),
    3: ("comparison", 0.0, "QID122", "donate...21"),
    4: ("comparison", 1.0, "QID123", "donate...22"),
    5: ("diversion", 0.0, "QID124", "donate...23"),
    6: ("diversion", 1.0, "QID125", "donate...24"),
    7: ("link", 0.0, "QID126", "donate...25"),
    8: ("link", 1.0, "QID127", "donate...26"),
    9: ("effectiveness", 0.0, "QID128", "donate...27"),
    10: ("effectiveness", 1.0, "QID129", "donate...28"),
}

# The rating matrices' export names, in the .qsf's ChoiceOrder, and their column suffixes
# in the deposit (R's read_csv de-duplicated the names by position).
RATING_TAGS = [
    "convincing",
    "sincere",
    "credible",
    "manipulative",
    "offensive",
    "well_intentioned",
    "undermining",
    "unpopular",
    "misleading",
    "well_reasoned",
    "deliberation",
    "take_action",
    "changed_importance",
    "felt_concerned",
    "relate_malaria",
    "exploited_covid",
    "inaccurate",
    "felt_pressured",
    "felt_demand",
]
TREATED_FIRST, CONTROL_FIRST = 52, 71  # convincing...52 (QID53), convincing...71 (QID133)
RATING_STEM = "Please rate your agreement with the following statements."

# Published donation rates (https://impact.wharton.upenn.edu/?p=7452), whole percent.
PUBLISHED_PCT = {
    "control": 49,
    "analogy": 55,
    "comparison": 52,
    "link": 52,
    "diversion": 56,
    "effectiveness": 56,
}

_TYPO = {"\xa0": " ", "​": "", "’": "'", "‘": "'", "“": '"', "”": '"'}


def norm(raw: str) -> str:
    """HTML to one line of plain text. Typography only."""
    s = re.sub(r"<br\s*/?>", " ", raw or "")
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def paragraphs(raw: str) -> list[str]:
    """A question's text split at its <div>/<br> breaks, each part normalised, empties gone."""
    parts = re.split(r"</div>|<div>|<br\s*/?>", raw)
    return [p for p in (norm(x) for x in parts) if p]


# ---------------------------------------------------------------------------
# The questionnaire
# ---------------------------------------------------------------------------


@cache
def qsf() -> dict[str, Any]:
    raw = QSF.read_text()
    # Exactly one picture in the whole survey, the identifiable-victim photograph.
    assert re.findall(r"IM_[A-Za-z0-9]+", raw) == [IMAGE_ID]
    data: dict[str, Any] = json.loads(raw)
    return data


@cache
def questions() -> dict[str, dict[str, Any]]:
    return {
        e["Payload"]["QuestionID"]: e["Payload"]
        for e in qsf()["SurveyElements"]
        if e["Element"] == "SQ"
    }


def flow_assignments() -> list[dict[str, str]]:
    """Every Embedded Data node that sets `group`, as a dict of its fields, inherited
    `image`/`authority` settings from enclosing Group nodes included."""
    root = next(e for e in qsf()["SurveyElements"] if e["Element"] == "FL")["Payload"]
    out: list[dict[str, str]] = []

    def walk(n: dict[str, Any], ctx: dict[str, str]) -> None:
        ctx = dict(ctx)
        for c in n.get("Flow", []):
            if c.get("Type") == "EmbeddedData":
                fields = {x["Field"]: x.get("Value", "") for x in c["EmbeddedData"]}
                if "group" in fields:
                    out.append({**ctx, **fields})
                else:
                    ctx.update({k: v for k, v in fields.items() if k in ("image",)})
            else:
                walk(c, ctx)

    walk(root, {})
    return out


@cache
def control_msg(group: str) -> str:
    """${e://Field/control_msg} for a group, from the flow (one value per group)."""
    vals = {a["control_msg"] for a in flow_assignments() if a["group"] == group}
    assert len(vals) == 1, (group, vals)
    return vals.pop()


@cache
def treat_msg(group: str, authority: float | None) -> str | None:
    want = None if authority is None else str(int(authority))
    vals = {
        a.get("treat_msg")
        for a in flow_assignments()
        if a["group"] == group and a.get("authority") == want
    }
    assert len(vals) == 1, (group, authority, vals)
    return vals.pop()


def display_logic(qid: str) -> dict[str, str]:
    dl = questions()[qid]["DisplayLogic"]["0"]
    return {
        v["LeftOperand"]: v["RightOperand"]
        for k, v in dl.items()
        if k != "Type" and isinstance(v, dict)
    }


CURRENCY_FIELD = "${e://Field/currency}"
CONTROL_FIELD = "${e://Field/control_msg}"
BONUS = (
    "In addition to your payment for participating in this study, you will receive a bonus "
    "payment of {{currency}}1.00. You can choose to either keep your bonus or donate it to "
    "Against Malaria Foundation."
)
DONATE_Q = "Would you like to donate your {{currency}}1.00 bonus to Against Malaria Foundation?"


def arm_text(code: int) -> str:
    """The donation screen of arm `code`, less its closing question, word-for-word."""
    group, authority, qid, _ = ARMS[code]
    q = questions()[qid]
    logic = display_logic(qid)
    assert logic.get("group") == group, qid
    assert logic.get("authority") == (None if authority is None else str(int(authority))), qid
    raw = q["QuestionText"].replace(CURRENCY_FIELD, "{{currency}}")
    raw = raw.replace(CONTROL_FIELD, "<div>CONTROL_MSG</div>")
    paras = paragraphs(raw)
    assert paras[-2:] == [BONUS, DONATE_Q], (qid, paras[-2:])
    body = paras[:-2]
    assert body[-1] == "CONTROL_MSG", (qid, body)
    body[-1] = norm(control_msg(group))
    if group == "control":
        assert len(body) == 1 and body[0].startswith("Malaria is")
    else:
        assert len(body) == 2 and body[0].startswith(
            "Coronavirus has shown just how destructive infectious diseases can be"
        )
        assert body[1].startswith("Specifically, malaria is")
        # The rating pages repeat `treat_msg`; it equals the donation screen's argument,
        # except for one word in effectiveness-cited (see the docstring).
        tm = norm(treat_msg(group, authority) or "")
        if (group, authority) == ("effectiveness", 1.0):
            assert body[0] == tm.replace(
                "charities can prevent", "charities can effectively prevent"
            )
        else:
            assert body[0] == tm, (qid, body[0], tm)
    for p in body:
        assert "<" not in p and "&" not in p and "${" not in p
    return "\n\n".join([*body, BONUS])


def binary_choices(qid: str) -> dict[int, str]:
    q = questions()[qid]
    assert q["Validation"]["Settings"]["ForceResponse"] == "ON", qid
    assert {k: v["Display"] for k, v in q["Choices"].items()} == {"1": "Yes", "2": "No"}, qid
    assert q["RecodeValues"] == {"1": "1", "2": "0"}, qid
    return {1: "Yes", 2: "No"}


def matrix(qid: str) -> tuple[list[str], dict[int, str]]:
    """The statements in ChoiceOrder, checked against RATING_TAGS, and the 1-7 labels."""
    q = questions()[qid]
    assert q["Validation"]["Settings"]["ForceResponse"] == "ON", qid
    tags = q["ChoiceDataExportTags"]
    order = [str(c) for c in q["ChoiceOrder"]]
    assert [tags[c] for c in order] == RATING_TAGS, qid
    statements = [norm(q["Choices"][c]["Display"]) for c in order]
    labels = {int(q["RecodeValues"][k]): v["Display"] for k, v in q["Answers"].items()}
    assert sorted(labels) == list(range(1, 8)), qid
    return statements, labels


def ratings() -> tuple[list[str], dict[int, str]]:
    treated, control = matrix("QID53"), matrix("QID133")
    assert treated == control
    assert display_logic("QID133") == {"group": "control"}
    for qid in ("QID53", "QID133"):
        assert RATING_STEM in norm(questions()[qid]["QuestionText"])
    return treated


def choice_labels(qid: str) -> dict[int, str]:
    """Stored (recoded) value -> the .qsf's own label."""
    q = questions()[qid]
    return {int(q["RecodeValues"][k]): v["Display"] for k, v in q["Choices"].items()}


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------


@cache
def deposit() -> pd.DataFrame:
    return pd.read_csv(DEPOSIT, low_memory=False)


@cache
def sample() -> pd.DataFrame:
    """The R script's cleaning, step for step."""
    d = deposit()
    d = d[d["mobileexclude"].isna()]
    d = d[d["StartDate"] == d.groupby("id_masked", dropna=False)["StartDate"].transform("min")]
    d = d[
        d["StartDate"] == d.groupby("ipaddress_masked", dropna=False)["StartDate"].transform("min")
    ]
    d = d[
        (d["DistributionChannel"] == "anonymous")
        & d["id_masked"].notna()
        & (d["id_masked"] != "")
        & (d["consent"] == 1)
        & (d["Progress"] == 100)
    ].copy()
    cols = [c for _, _, _, c in ARMS.values()]
    filled = d[cols].notna()
    assert filled.sum(axis=1).eq(1).all()
    d["donate"] = d[cols].bfill(axis=1).iloc[:, 0]
    d["arm"] = 0
    for code, (group, authority, _, col) in ARMS.items():
        hit = filled[col]
        assert (d.loc[hit, "group"] == group).all(), col
        if authority is None:
            assert d.loc[hit, "authority"].isna().all(), col
        else:
            assert (d.loc[hit, "authority"] == authority).all(), col
        d.loc[hit, "arm"] = code
    assert d["arm"].ne(0).all()
    return d


def check_sample() -> None:
    d = sample()
    assert len(d) == 2894 and d["ResponseId"].is_unique
    rates = d.groupby("group")["donate"].mean()
    assert {g: round(100 * r) for g, r in rates.items()} == PUBLISHED_PCT
    # "nearly 10 percentage points" more donated with the photograph: 829/1,448 (57.3%)
    # against 693/1,446 (47.9%), 9.3 points.
    by_image = d.groupby("image")["donate"].agg(["sum", "size"])
    assert by_image.astype(int).to_dict("index") == {
        0.0: {"sum": 693, "size": 1446},
        1.0: {"sum": 829, "size": 1448},
    }
    # Every kept person saw the flow's messages for their arm.
    for code, (group, authority, _, _) in ARMS.items():
        g = d[d["arm"] == code]
        assert (g["control_msg"] == control_msg(group)).all(), code
        tm = treat_msg(group, authority)
        assert (g["treat_msg"].isna().all()) if tm is None else (g["treat_msg"] == tm).all()
    assert set(d["currency"]) == {"£", "$"}


def prep() -> pd.DataFrame:
    """One row per person NOT shown the photograph: arm, currency, answers, persona."""
    check_sample()
    d = sample()
    d = d[d["image"] == 0.0]
    assert len(d) == 1446
    ages = choice_labels("QID21")
    genders = choice_labels("QID20")
    ideology = choice_labels("QID32")
    assert genders == {1: "Male", 2: "Female", 3: "Other", 4: "Prefer not to answer"}
    out = pd.DataFrame(
        {
            "pid": d["ResponseId"].to_numpy(),
            "arm": d["arm"].astype(int).to_numpy(),
            "currency": d["currency"].to_numpy(),
            # The .qsf's choice codes back: stored 1 (Yes) -> 1, stored 0 (No) -> 2.
            "donate": d["donate"].map({1.0: 1, 0.0: 2}).astype("Int64").to_numpy(),
        }
    )
    assert out["donate"].notna().all()
    treated = d["group"].ne("control").to_numpy()
    for i, tag in enumerate(RATING_TAGS):
        t = d[f"{tag}...{TREATED_FIRST + i}"].to_numpy()
        c = d[f"{tag}...{CONTROL_FIRST + i}"].to_numpy()
        assert pd.isna(t[~treated]).all() and pd.isna(c[treated]).all(), tag
        out[f"r_{tag}"] = pd.array([a if tr else b for a, b, tr in zip(t, c, treated, strict=True)])
        out[f"r_{tag}"] = pd.to_numeric(out[f"r_{tag}"]).astype("Int64")
    out["age"] = [ages[int(a)] if pd.notna(a) else None for a in d["age"]]
    out["gender"] = [genders[int(g)] if pd.notna(g) and int(g) != 4 else None for g in d["gender"]]
    out["ideology"] = [ideology[int(x)] if pd.notna(x) else None for x in d["conservatism"]]
    return out


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------


def arms() -> list[dict[str, Any]]:
    out = []
    for code, (group, authority, qid, _) in ARMS.items():
        binary_choices(qid)
        source = "who" if authority == 1.0 else "none"
        out.append(
            {
                "raw_values": {"arm": code},
                "condition_num": code - 1,
                "factors": {"message": group, "source": source},
                "text": arm_text(code),
            }
        )
    return out


NOTES = """\
{paper}

GENERATED by scripts/gen_researchbox2146.py; every judgement is in its docstring.
Prolific, 21 April 2020, British and American adults. Everyone was offered a bonus of
1.00 in their currency (£ if Qualtrics placed them in Great Britain, $ otherwise; printed
per person through value_fills) and asked whether to donate it to Against Malaria
Foundation. Factors: message (control, or one of five arguments tying malaria to the
coronavirus pandemic: analogy, comparison, diversion, link, effectiveness); source (for
comparison, diversion, link and effectiveness, whether the argument cites the World Health
Organization); and a photograph of an identifiable victim ({image}) above the appeal, or
none.

BUILT: only the people NOT shown the photograph (image = 0), 1,446 of the authors' 2,894
after their own exclusions (the R script's rules, re-applied; test and preview responses in
the file are among those dropped). The photograph half goes to the image list: same words,
plus a picture the deposit does not hold. Ten arms, each its own donation screen in the
.qsf, word-for-word; the screen's final question is the outcome.

OUTCOMES: task 0, the donation decision (1 Yes, 2 No; the bonus was really paid or
donated). Tasks 1-19, the message-rating matrix that followed (1 Strongly Disagree .. 7
Strongly Agree, statements in a random order per person). Its question is the screen's own
stem and statement; the screen's header "Here is the message you were shown while making
your decisions:" and the grey repeat of the message are left out, the message being the
row's condition. For effectiveness cited by the WHO that repeat read "charities can prevent
it" where the donation screen read "charities can effectively prevent it"; the row carries
the donation screen. Not built: covid_salience (cites "the previous pages"), the four
click-a-link pages (no choice offered), the free-text explanation, and the COVID-19,
malaria and charity attitude questions.

Persona: age, gender ("Prefer not to answer" blank), ideology, from the .qsf's labels.
Education, employment and race left out until their labels are in the persona crosswalks.
Reference: the donation rate by message on the authors' 2,894 equals the authors' published
figures (49, 55, 52, 56, 52, 56%), and the built rows equal that sample's image = 0 half
arm by arm; see tests/test_gen_researchbox2146.py."""


def recipe() -> dict[str, Any]:
    statements, labels = ratings()
    outcomes: list[dict[str, Any]] = [
        {
            "var": "donate",
            "task_num": 0,
            "question": DONATE_Q,
            "scale": {"min": 1, "max": 2, "min_label": "Yes", "max_label": "No"},
        }
    ]
    for i, (tag, statement) in enumerate(zip(RATING_TAGS, statements, strict=True), start=1):
        outcomes.append(
            {
                "var": f"r_{tag}",
                "task_num": i,
                "question": f"{RATING_STEM} {statement}",
                "scale": {
                    "min": 1,
                    "max": 7,
                    "min_label": labels[1],
                    "max_label": labels[7],
                    "mid_label": labels[4],
                },
            }
        )
    return {
        "study_id": STUDY_ID,
        "source": "researchbox",
        "experiment": EXPERIMENT,
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": NOTES.format(paper=PAPER, image=IMAGE_ID),
        "condition": {
            "source_vars": ["arm"],
            "factors": ["message", "source"],
            "considered_and_rejected": {
                "image": "the photograph factor (picture only, not in the deposit): its "
                "image = 1 half goes to the image list; only image = 0 is built",
                "units": "set in the flow (pence/cents) but placed in no question text",
            },
            "arms": arms(),
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(1, 8)},
        "missing_codes": [],
        "persona_map": {"age": "age", "gender": "gender", "ideology": "ideology"},
        "value_fills": {"currency": {"var": "currency", "kind": "text"}},
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the sample and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        path = RAW / DATA_FILE
        prep().to_csv(path, index=False)
        print(f"wrote {path.relative_to(REPO)}")
        return 0
    text = render()
    if args.check:
        same = RECIPE.exists() and RECIPE.read_text() == text
        print(("matches " if same else "DIFFERS ") + RECIPE.name)
        return 0 if same else 1
    RECIPE.write_text(text)
    print(f"wrote {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
