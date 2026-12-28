#!/usr/bin/env python3
"""Write recipes/osf_96awf.yaml: correcting how many young UK workers think peers back unions.

"Which side are you on? Misperceived social norms towards union membership among young
workers", OSF project 96awf (https://osf.io/96awf/, registered 9 Jun 2022), pre-registration
OSF 8qrn3 (https://osf.io/8qrn3). Deposit: experimental_materials.docx (the full survey as
fielded, both studies' screens), experiment_data.csv (Study 2, the Qualtrics export),
experiment_demographics.csv (Prolific's export for the same people), survey_data.csv and
survey_demographics.csv (Study 1, the survey that produced the numbers in the message),
replication_code.R and figure_1_wedge_distribution.R. The pre-registration's answers are kept
as data/raw/osf_96awf/preregistration_8qrn3.json (OSF API). No published paper was found.

    uv run python scripts/gen_osf_96awf.py --prep    # write the coded data file
    uv run python scripts/gen_osf_96awf.py           # write the recipe
    uv run python scripts/gen_osf_96awf.py --check   # exit 1 if the recipe differs

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

THE DESIGN. Study 2: UK workers aged 21-30 on Prolific (employed, not students, low to median
household income) answer screening, background and workplace questions, then a belief block:
for three statements (trade unions benefit a working person; raise the £9.50 national living
wage; UK nationals first for job vacancies), whether they agree, and how many of 100 other
participants they guess agreed. Then one of two conditions at random (`condition`, 222 each):
- TREATMENT (1): one screen, word-for-word in the materials under "Treatment message": the
  same survey run a few weeks earlier, its participants described, "The average participant
  guessed that 67 out of 100 participants would agree with the statement. In fact, 82 out of
  100 participants agreed with the statement." The numbers are fixed, not a per-respondent
  fill: the message reports the earlier sample's average guess, never this person's own
  ("you guessed" appears nowhere). They are Study 1's results, reproduced from the deposit
  (survey_data.csv, approved and complete: 82.2% agreed, mean guess 66.5; asserted).
- CONTROL (0): no message. The materials carry no control text, and the pre-registration
  says why ("conditions"): "Participants in the control condition will not receive any such
  information and be immediately directed to the questions measuring the dependent
  variables." So the control's condition is the shared text alone, and its arm text is empty
  (as 5VJI8X's control). That sentence is the only authority for what the control saw, and it
  is the build's foundation.
Then, for everyone, the two likelihood questions and the TUC screen.

THE CONDITION. Shared by both arms (`shared_context`), so that the message's "one of the
statements you just answered" and "Recall the statement" point at something the row holds:
the belief block's description of the participants and its three statements, word-for-word
(materials paragraphs 131-136 and the three statement pages), joined by two sentences of
ours that narrate what the respondent was asked, never what they answered (CONVENTIONS,
"Narrating what the respondent did"): "Earlier in this survey you read:" and "You were then
asked, for each of three statements, whether you personally agree with it and to guess how
many out of 100 other participants agreed with it. The statements were:". Left out of it:
the block's "On each of the following pages ..." (survey mechanics), the £20 prize for the
most accurate guesser (about scoring the guesses, the same for both arms), the
frequency-of-discussion question asked after the statements, and everything before the block
(consent, screening, background, workplace and an attention check). The treatment arm adds
"You then read:" (ours, so the message does not run on from the statements: the melt joins
shared context and arm text with a space) and the message screen word-for-word, a list's
items as "- " lines under the line before. Typography normalised (curly
apostrophe, non-breaking space, trailing spaces). Source wording kept: "being member of a
trade union", "Likewise to this survey", "the participants responses".

OUTCOMES, in screen order, all after the message (or, in control, after the belief block):
- task 0, intention: "In general, how likely are you to join a trade union in the future?",
  seven labels listed Extremely likely ... Extremely unlikely. Coded 1 Extremely unlikely to 7
  Extremely likely, the authors' intention_scale (replication_code.R); endpoints and the
  midpoint ("Neither likely nor unlikely") are the scale's labels. The screen printed no codes
  and listed "Extremely likely" first. The response-coding reviewer (28 Dec 2026) read that
  listing as code order and asked for 1 = Extremely likely; answered, not changed: 1 is the
  scale's lowest point, as the authors code it, and higher meaning more likely is what their
  regressions and this row's labels both say.
- task 1, perception: "If you had to guess, what did most of the other participants respond to
  the question below?" plus the quoted question, as the screen gave it (a line break between),
  the same seven labels and coding (the authors' perception_scale, their mediator).
- task 2, clicked: a real behaviour. The last screen, word-for-word (thanks, the TUC paragraph,
  "Under the link below you can access the TUC union finder ...", the URL, "(Please note that
  the link will open on a new page)", and the instruction to click the button back to
  Prolific), then ONE bracketed note of ours, since the screen asked nothing: "(The screen
  asked no question; this row records whether you clicked the link to the TUC union
  finder.)" Answer 0 "Did not click the link", 1 "Clicked the link", from the export's
  `clicked` (0/1 for every respondent; 20 clicked). A first draft added a question, "Did you
  click the link to the TUC union finder?"; both reviewers flagged it as a question the
  screen never asked, which is true, so it became a note saying so. The pre-registration says what it records: "Participants are
  free to chose whether they follow the link before finishing the survey. Whether
  participants click on the link or not will be measured and recorded in a binary variable."
NOT OUTCOMES: the belief block (asked before assignment, so the same for both arms), and the
attention check.

SAMPLE: the authors' analysis sample exactly (replication_code.R, Study 2): the Qualtrics
export merged with Prolific's APPROVED rows by Prolific ID, then na.omit. That is 444 people,
222 per arm: the 60 union members the pre-registration excludes ("Observations of respondents
who are currently member of a trade union will be excluded") were screened out after the
membership question and have nothing after it, so na.omit removes exactly them (asserted).
Ids are the export's data-row number ("r001" ...); Prolific IDs are not kept.

PERSONA. From Prolific (experiment_demographics.csv): age (as Prolific exports it; 21-31, the
pre-screen was 21-30, one-year drift kept as recorded) and sex (Female, Male). From the
survey's own questions, labels as written:
- income: "What is your total household income per year, including all earners in your
  household (after tax) in GBP?", four bands occur (the sample was pre-screened to low and
  median incomes); crosswalk scheme uk_osf_96awf, each into its own existing band.
- employment: Full-Time, Part-Time (the existing Prolific labels map them).
- region: the UK area, kept as its region's name only: "North East, England (Tees Valley,
  Durham, Northumberland and Tyne and Wear)" -> "North East", the county list and the
  ", England" being a gloss on the same region (one source label to one name, asserted
  injective). The twelve names are those the corpus already uses.
- ethnicity: White, Black or Black British, Asian or Asian British, Chinese, Mixed, Other,
  as written.
- education: seven Prolific levels as written (the instrument's "GED/GSCE" typo kept);
  crosswalk scheme uk_osf_96awf, as uk_rjtvg8_qualtrics_7 maps the same ladder.
- extra: work_sector (Private, Public sector), industry (the SIC sections as written),
  company_size ("Less than 50 employees", "50 or more employees"), job_tenure, work_role.
Left out: union membership (No for everyone kept), student (No for everyone), the Prolific
country, nationality and language fields (screening), and the belief answers (the person's
own views on unions, same domain as the outcomes and asked in the survey itself).

INDEPENDENT REFERENCE. No paper was found. The authors' replication_code.R estimates model
A.1 (intention_scale ~ condition) and B.1 (clicked ~ condition). Re-run in base R on the
deposit, 28 Dec 2026 (the deposited script needs tidyverse, which is not installed; the
merge, na.omit and scale are transcribed exactly): n 222 and 222; intention mean 4.162162
control, 4.594595 treatment (coefficient 0.432432); perception 4.378378, 5.139640; clicked
8/222 (0.036036) and 12/222 (0.054054), coefficient 0.018018. The test recomputes them from
the BUILT rows. Study 1 (443 people) gives 82.17% agree and a mean guess of 66.53, the
message's 82 and 67.

LICENCE. None stated on OSF 96awf (read 28 Dec 2026). A missing licence does not block a
private build (rich, 9 Nov 2026).
"""

from __future__ import annotations

import argparse
import html
import re
import zipfile
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_96awf"
RAW = REPO / "data" / "raw" / STUDY_ID
DOCX = RAW / "experimental_materials.docx"
EXPORT = RAW / "experiment_data.csv"
PROLIFIC = RAW / "experiment_demographics.csv"
SURVEY1 = RAW / "survey_data.csv"
SURVEY1_PROLIFIC = RAW / "survey_demographics.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"
DATA_FILE = f"{STUDY_ID}.csv"

LICENCE = (
    "None stated: OSF project 96awf carries no licence (OSF, read 28 Dec 2026). A missing "
    "licence does not block a private build (rich, 9 Nov 2026)."
)
SOURCE = (
    '"Which side are you on? Misperceived social norms towards union membership among young '
    'workers", OSF project 96awf (https://osf.io/96awf/), pre-registration OSF 8qrn3 '
    "(https://osf.io/8qrn3). Study 2, the experiment; data collected June-July 2022 "
    "(replication_code.R)."
)

LIKELY = [
    "Extremely unlikely",
    "Moderately unlikely",
    "Slightly unlikely",
    "Neither likely nor unlikely",
    "Slightly likely",
    "Moderately likely",
    "Extremely likely",
]
CODE = {label: i + 1 for i, label in enumerate(LIKELY)}  # replication_code.R's scales
REGIONS = [
    "North East",
    "North West",
    "Yorkshire and the Humber",
    "East Midlands",
    "West Midlands",
    "East of England",
    "London",
    "South East",
    "South West",
    "Wales",
    "Scotland",
    "Northern Ireland",
]
N_ARM = {0: 222, 1: 222}
N_UNION_SCREENED = 60

_TYPO = {"\xa0": " ", "’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-"}


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------


@cache
def paragraphs() -> list[tuple[str, bool]]:
    """The materials' paragraphs as (text, is a list item), typography normalised."""
    xml = zipfile.ZipFile(DOCX).read("word/document.xml").decode("utf-8")
    out = []
    for p in re.findall(r"<w:p[ >].*?</w:p>", xml, flags=re.S):
        t = html.unescape("".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", p)))
        for a, b in _TYPO.items():
            t = t.replace(a, b)
        out.append((re.sub(r"\s+", " ", t).strip(), "<w:numPr>" in p))
    return out


def block(start: str, end: str) -> list[tuple[str, bool]]:
    """Paragraphs after the heading `start` up to the heading `end`, empty ones dropped."""
    texts = [t for t, _ in paragraphs()]
    assert texts.count(start) == 1 and texts.count(end) == 1, (start, end)
    i, j = texts.index(start), texts.index(end)
    assert i < j
    return [(t, li) for t, li in paragraphs()[i + 1 : j] if t]


def as_text(paras: list[tuple[str, bool]]) -> str:
    """Paragraphs joined by blank lines; a list's items as "- " lines under the line before."""
    chunks: list[str] = []
    for t, li in paras:
        if li and chunks:
            chunks[-1] += "\n- " + t
        else:
            chunks.append(("- " if li else "") + t)
    return "\n\n".join(chunks)


PARTICIPANTS = [
    "from the UK",
    "aged 21-30",
    "employed",
    "not students",
    "earning a low to median household income",
]
STATEMENTS = {
    "Trade union": "In my opinion, being member of a trade union benefits a working person.",
    "National living wage": "In my opinion, the national living wage of £9.50 should be "
    "raised above its current level.",
    "Expatriate workers": "In my opinion, UK nationals should receive privileged access to "
    "job vacancies before expatriate workers.",
}
NARRATE_OPEN = "Earlier in this survey you read:"
NARRATE_ASKED = (
    "You were then asked, for each of three statements, whether you personally agree with it "
    "and to guess how many out of 100 other participants agreed with it. The statements were:"
)
NARRATE_MESSAGE = "You then read:"
CLICK_QUESTION = (
    "(The screen asked no question; this row records whether you clicked the link to the TUC "
    "union finder.)"
)
CLICK_LABELS = ("Did not click the link", "Clicked the link")


def shared_context() -> str:
    """The belief block's participant description and its three statements, narrated."""
    intro = block("Belief elicitation", "Trade union")
    assert intro[0][0].startswith("On each of the following pages"), intro[0]
    assert intro[1] == ("All participants in this survey are:", False), intro[1]
    bullets = [t for t, li in intro[2:7]]
    assert all(li for _, li in intro[2:7]) and bullets == [
        *PARTICIPANTS[:4],
        PARTICIPANTS[4] + ".",
    ], bullets
    assert intro[7][0].startswith("The participant who guesses most accurately"), intro[7]
    assert len(intro) == 8
    heads = list(STATEMENTS)
    for head, nxt in zip(heads, [*heads[1:], "Frequency of discussion"], strict=True):
        page = block(head, nxt)
        assert page[0] == ("Do you agree with the following statement?", False), page
        assert page[1] == (STATEMENTS[head], False), page[1]
        assert [t for t, _ in page[2:4]] == ["No, I disagree", "Yes, I agree"], page
        assert page[4][0] == (
            "Out of 100 other participants, how many would you guess agreed with the statement:"
        ), page[4]
    return "\n\n".join(
        [
            NARRATE_OPEN,
            as_text(intro[1:7]),
            NARRATE_ASKED,
            "\n".join(STATEMENTS.values()),
        ]
    )


def treatment_text() -> str:
    """The message screen, word-for-word."""
    paras = block("Treatment message", "Self-reported likelihood of joining a union")
    texts = [t for t, _ in paras]
    assert texts[0] == "The same survey you have just completed has been conducted a few weeks ago."
    assert [t for t, li in paras if li] == PARTICIPANTS, paras
    assert texts[-2] == "In my opinion, being member of a trade union benefits a working person."
    assert texts[-1] == (
        "The average participant guessed that 67 out of 100 participants would agree with the "
        "statement. In fact, 82 out of 100 participants agreed with the statement."
    )
    assert not any("you guessed" in t.lower() for t in texts)
    return NARRATE_MESSAGE + "\n\n" + as_text(paras)


def likelihood_questions() -> tuple[str, str]:
    own = block(
        "Self-reported likelihood of joining a union",
        "Perception of other participants' self-reported likelihood of joining a union",
    )
    peer = block(
        "Perception of other participants' self-reported likelihood of joining a union",
        "Accessing TUC Union Finder",
    )
    q = "In general, how likely are you to join a trade union in the future?"
    assert own[0] == (q, False) and [t for t, _ in own[1:]] == LIKELY[::-1], own
    assert all(li for _, li in own[1:])
    assert peer[0][0] == (
        "If you had to guess, what did most of the other participants respond to the question "
        "below?"
    ), peer[0]
    assert peer[1] == (f'"{q}"', False) and [t for t, _ in peer[2:]] == LIKELY[::-1], peer
    return q, f"{peer[0][0]}\n{peer[1][0]}"


def click_screen() -> str:
    texts = [t for t, _ in paragraphs()]
    i = texts.index("Accessing TUC Union Finder")
    screen = [t for t in texts[i + 1 :] if t]
    assert screen[0] == "Thank you for taking part in this survey."
    assert screen[3] == "https://www.tuc.org.uk/join-a-union"
    assert screen[-1] == (
        "Please click the button below to be redirected back to Prolific to register your "
        "submission."
    )
    assert len(screen) == 6, screen
    return "\n\n".join([*screen, CLICK_QUESTION])


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


def region_name(label: str) -> str:
    """The UK area's region name: the county gloss and ", England" dropped."""
    name = re.sub(r"\s*\(.*\)$", "", label)
    name = re.sub(r", England$", "", name)
    assert name in REGIONS, label
    return name


def authors_sample() -> pd.DataFrame:
    """replication_code.R's study_2_no_union: export x APPROVED Prolific rows, na.omit."""
    exp = pd.read_csv(EXPORT, dtype=str, keep_default_na=False)
    exp.insert(0, "row", range(1, len(exp) + 1))
    pro = pd.read_csv(PROLIFIC, dtype=str, keep_default_na=False)
    pro = pro[pro["status"] == "APPROVED"]
    assert exp["Prolific ID"].is_unique and pro["participant_id"].is_unique
    m = exp.merge(pro, left_on="Prolific ID", right_on="participant_id", how="inner")
    assert len(m) == len(exp), "every export row is an approved Prolific submission"
    complete = (m != "").all(axis=1)
    union = m["union"] == "Yes"
    assert (complete == ~union).all(), "na.omit removes exactly the union members"
    assert int(union.sum()) == N_UNION_SCREENED
    return m[complete].reset_index(drop=True)


def prep() -> pd.DataFrame:
    d = authors_sample()
    assert set(d["union"]) == {"No"} and set(d["student"]) == {"No"}
    names = {lab: region_name(lab) for lab in d["region"].unique()}
    assert len(set(names.values())) == len(names), "region names are one to one"
    out = pd.DataFrame(
        {
            "pid": [f"r{r:03d}" for r in d["row"]],
            "arm": d["condition"].map({"0": 0, "1": 1}),
            "intention": d["intention"].map(CODE),
            "perception": d["perception"].map(CODE),
            "clicked": d["clicked"].map({"0": 0, "1": 1}),
            "age": d["age"].astype(int),
            "sex": d["Sex"],
            "income": d["income"],
            "employment": d["employment"],
            "region": d["region"].map(names),
            "ethnicity": d["ethnicity"],
            "education": d["education"],
            "work_sector": d["sector"],
            "industry": d["industry"],
            "company_size": d["company"],
            "job_tenure": d["tenure"],
            "work_role": d["role"],
        }
    )
    assert out.notna().all().all()
    assert out["arm"].value_counts().to_dict() == N_ARM
    assert set(out["sex"]) <= {"Female", "Male"}
    return out


def study1_numbers() -> tuple[float, float]:
    """Study 1's share agreeing (%) and mean guess, the authors' way (approved, na.omit)."""
    s = pd.read_csv(SURVEY1, dtype=str, keep_default_na=False)
    p = pd.read_csv(SURVEY1_PROLIFIC, dtype=str, keep_default_na=False)
    p = p[p["status"] == "APPROVED"]
    m = s.merge(p, left_on="prolific_id", right_on="participant_id")
    m = m[(m != "").all(axis=1)]
    agree = (m["q1a"] == "Yes, I agree").mean() * 100
    return float(agree), float(pd.to_numeric(m["q1b"]).mean())


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------

TITLE = (
    "Correcting a misperceived norm about unions: young UK workers told, or not told, that 82 "
    "of 100 peers agreed unions benefit a working person (the average guess was 67), then "
    "rate their likelihood of joining and may click the TUC union finder"
)


def notes() -> str:
    return (
        f"{SOURCE}\n\nGENERATED by scripts/gen_osf_96awf.py; every judgement is in its "
        "docstring.\n\n"
        "UK workers aged 21-30 on Prolific, not union members, randomised to a message giving "
        "an earlier sample's average guess (67 of 100) and the actual share agreeing (82 of "
        "100) that union membership benefits a working person, or to no message. The control "
        "saw nothing in its place: the pre-registration (OSF 8qrn3) says control participants "
        "'will not receive any such information and be immediately directed to the questions "
        "measuring the dependent variables', and the materials hold no control text. The "
        "message is word-for-word from experimental_materials.docx; its numbers are fixed "
        "(Study 1's results), not the respondent's own guess.\n\n"
        "SHARED CONTEXT. The belief block's description of the participants and its three "
        "statements, word-for-word, joined by two sentences of ours that narrate what was "
        f"asked, never what was answered: '{NARRATE_OPEN}' and '{NARRATE_ASKED}' The "
        f"treatment arm's message is introduced by three words of ours, '{NARRATE_MESSAGE}' "
        "Left out: "
        "the block's page mechanics, its £20 prize for the most accurate guesser, the "
        "frequency-of-discussion question, and the screens before the block.\n\n"
        "OUTCOMES. Likelihood of joining a union and the guess of what most others answered "
        "to it (seven labels, listed on screen from Extremely likely down and printed without "
        "codes; coded 1 Extremely unlikely to 7 Extremely likely, as the authors' "
        "replication_code.R codes them), and a real behaviour: whether the person clicked the TUC union "
        "finder link on the last screen. That screen is given word-for-word and asked "
        f"nothing, so one bracketed note of ours is added after it: '{CLICK_QUESTION}' (0 "
        f"'{CLICK_LABELS[0]}', 1 '{CLICK_LABELS[1]}'; the export's clicked, which the "
        "pre-registration says records whether the link was followed).\n\n"
        "SAMPLE. The authors' analysis sample (replication_code.R): 444 people, 222 per arm; "
        "the 60 union members were screened out before the experiment, as pre-registered. "
        "Ids are the export's row numbers; Prolific IDs are not kept.\n\n"
        "PERSONA. Age and sex (Prolific); household income (four GBP bands), employment, "
        "region (the region's name, the county gloss dropped), ethnicity and education as "
        "written; work sector, industry, company size, job tenure and role. Union membership "
        "and student status are constant and left out, and so are the belief answers."
    )


def scale(min_: int, max_: int, lo: str, hi: str, mid: str | None = None) -> dict[str, Any]:
    s: dict[str, Any] = {"min": min_, "max": max_, "min_label": lo, "max_label": hi}
    if mid:
        s["mid_label"] = mid
    return s


def recipe() -> dict[str, Any]:
    own_q, peer_q = likelihood_questions()
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes(),
        "condition": {
            "source_var": "arm",
            "factors": ["norm_message"],
            "considered_and_rejected": {
                "belief block": "The agree/guess questions on three statements, asked of "
                "everyone before assignment: narrated in the shared context as asked, never "
                "as answered, and not built as outcomes.",
                "q4": "How often the union statement is discussed among peers, asked of "
                "everyone before assignment; not carried.",
            },
            "shared_context": shared_context(),
            "arms": [
                {
                    "raw": 0,
                    "condition_num": 0,
                    "factors": {"norm_message": "none"},
                    "text": "",
                },
                {
                    "raw": 1,
                    "condition_num": 1,
                    "factors": {"norm_message": "correction"},
                    "text": treatment_text(),
                },
            ],
        },
        "outcomes": [
            {
                "var": "intention",
                "task_num": 0,
                "question": own_q,
                "scale": scale(1, 7, LIKELY[0], LIKELY[-1], LIKELY[3]),
                "response_recode": {k: k for k in range(1, 8)},
            },
            {
                "var": "perception",
                "task_num": 1,
                "question": peer_q,
                "scale": scale(1, 7, LIKELY[0], LIKELY[-1], LIKELY[3]),
                "response_recode": {k: k for k in range(1, 8)},
            },
            {
                "var": "clicked",
                "task_num": 2,
                "question": click_screen(),
                "scale": scale(0, 1, *CLICK_LABELS),
                "response_recode": {0: 0, 1: 1},
            },
        ],
        "response_recode": {},
        "missing_codes": [],
        "persona_map": {
            "age": "age",
            "sex": "sex",
            "income": "income",
            "employment": "employment",
            "region": "region",
            "ethnicity": "ethnicity",
            "education": "education",
            "work_sector": "work_sector",
            "industry": "industry",
            "company_size": "company_size",
            "job_tenure": "job_tenure",
            "work_role": "work_role",
        },
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        agree, guess = study1_numbers()
        assert round(agree) == 82 and round(guess) == 67, (agree, guess)
        data = prep()
        path = RAW / DATA_FILE
        data.to_csv(path, index=False)
        print(f"wrote {path.relative_to(REPO)} ({len(data)} people)")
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
