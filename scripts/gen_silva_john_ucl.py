#!/usr/bin/env python3
"""Write recipes/silva_john_ucl.yaml: "over 90% of UCL students have already paid" in a fees reminder.

Silva A, John P (2017), "Social norms don't always work: An experiment to encourage more
efficient fees collection for students", PLoS ONE 12(5): e0177354,
doi 10.1371/journal.pone.0177354 (CC BY). Data: Figshare item "The use of social norms on the
payment of University tuition fees", private link https://figshare.com/s/cde25efbb058429689a4
(the paper's Data Availability Statement), file 8386373, socialnorms_tuitionfees_data.csv,
licence CC BY 4.0 as the item page shows it (read 28 Dec 2026). The API refuses private links
and the site sits behind a bot challenge, so the file was saved through a browser on 28 Dec 2026
(sha256 5e08adf9...ab926d, asserted). Files in data/raw/silva_john_ucl/ (gitignored):
socialnorms_tuitionfees_data.csv, silva_john.pdf (the article), silva_john.txt (pdftotext of it,
byte-identical to a fresh extraction), PROVENANCE.txt.

    uv run python scripts/gen_silva_john_ucl.py --prep    # write the coded data file
    uv run python scripts/gen_silva_john_ucl.py           # write the recipe
    uv run python scripts/gen_silva_john_ucl.py --check   # exit 1 if the recipe differs

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

THE DESIGN. A field experiment at University College London with the Student Fees Office. The
Office emails a reminder to students who have not paid their fees on time. In four rounds
(November 2013, February 2014, November 2014, February 2015) each late payer was randomised,
blocked by age and gender, to the usual email (CONTROL, `treatment` 0) or the same email with
one line added near the top, "OVER 90% OF UCL STUDENTS HAVE ALREADY PAID." (TREATMENT, 1). The
paper prints both emails in full in its Appendix (pages 6-7); they differ by that line alone,
asserted here. The outcome is real behaviour: whether the student paid within 14 days.

THE CONDITION. The email as received, word-for-word from the Appendix, paragraph breaks as the
PDF indents them (read from the page images), PDF line wraps joined with a space, the page
footer that falls inside the treatment email's signature removed. One sentence of ours opens
it, a blank line before the email: "You received this email from the UCL Student Fees Office:"
(true of every row; the signature names "Student Fees & Credit Control Section"). There is no
shared_context: the melt joins it to the arm text with a space, which would run the sentence
into the email's first line, and the one varying line sits inside the email, so each arm
carries the whole email (both are the paper's, word-for-word). The printed email
is one student's copy, so four places are that student's own details:
- "Student ID: 010207306-11/Nov/2013" (a student number and a date): the deposit holds
  neither, so the line reads "Student ID: (here the email gave your student number and a
  date)". It is kept, not dropped, because the body says "your Student Number (shown above)".
- "Dear Student Name," (the name field, as the authors anonymised it): "Dear (here the email
  gave your name),".
- "The balance now due is £2,375.00.": the deposit's `initial_debt`, per student, rendered
  through value_fills `balance` as "£{{balance}}" in `,.2f`, which is the email's own form
  (thousands comma, pence). See RISK below.
- "If you enrolled for the 2013/14 session on a Time Limited basis": the printed copy is from
  November 2013. Rows from 2013/14 (`year` 1, both rounds) keep "2013/14" through value_fills
  `session` (mapping "2013/14" -> "2013/14"); rows from 2014/15 take the fallback clause
  "(here the email named the academic session)", since no 2014/15 copy is printed and writing
  "2014/15" would be our guess at it.
These four clauses follow CONVENTIONS, "A per-respondent fill the deposit does not hold" and
"... does hold". Nothing else in the email is per-student. The two hyperlinks ("pay is on-line
via the UCL website", "Student Fees website") are kept as their words; the URLs were not
printed. Source wording kept throughout: "are also to be prevented", "on-line", "(sorry, no
Amex, Electron or Diners Club)", the capitals. Typography only: the en dash in the student ID
is gone with the ID itself; no other character is changed.

The paper says the authors "kept the existing wording of the reminder email" and adjusted the
control "so that the only difference between the treatment and control was the insertion of the
new text", and prints one copy of each, which this build applies to all four rounds. So a
February row reads "this is the second email reminder" as the printed November copy does;
whether the February emails said so is not recorded. That is the build's main unverifiable
assumption beyond RISK below, and the notes say so.

THE OUTCOME. task 0, paid within 14 days (`paid_14days`, 0/1 for everyone). The email asked
no question, so the outcome is one bracketed note of ours (as osf_96awf states its click):
"(The email asked no question; this row records whether you paid your tuition fees debt within
14 days of the email being sent.)" Answer 0 "Did not pay within 14 days", 1 "Paid within 14
days". The wording is the paper's own ("set to 1 if a student pays the tuition fees debt 14
days after the reminder email is sent"); whether a part-payment counted is not stated, so the
note says "paid your tuition fees debt" and no more. `days_to_pay` (blank for 2,205) agrees
with it exactly (paid_14days = 1 if and only if days_to_pay <= 14, asserted) and is not built:
a second outcome from the same act.

SAMPLE. Every row of the deposit, 4,298 students, each once: the authors removed the second
email of the 76 students in debt in both years before depositing ("no subjects appeared twice
in our data"). `id` is a number within one round (it restarts at 1; year 1 round 2 starts at
1000), so the participant id is the round plus `id`: "y1r2_1821" (unique, asserted). Rounds
are therefore handled as people, not repeats: each round's students are different people, and
the round sits in the persona as the month and academic year of the reminder.

PERSONA, as recorded. age (years; one blank), sex (`gender` M -> Male, F -> Female; one
blank), and as extra fields reminder_month (`round` 1 -> November, 2 -> February),
academic_year (`year` 1 -> 2013/14, 2 -> 2014/15; the paper's Table 1 and the four round
sizes, 812/1459/652/1375, fix the coding, asserted), and initial_debt (the same value the
email prints, written the same way, "£2,250.00", so it is structured, not only in the text). Every person is a
UCL student who had not paid on time; that is the population, not a persona field.

RISK (the build's riskiest judgement). That `initial_debt` is the figure the email printed as
"The balance now due". The paper calls it the "initial amount of debt" (Table 1, "Initial
Debt"), a covariate measured for each student in the round they were emailed, and "initial"
reads as the debt at the reminder, before any payment it prompted; the values look like
balances, not fees (4,500 = half the £9,000 home fee is the commonest; 15, 50 and 400 occur).
But no sentence says the two are the same number. One student has 0, which would make the
email read "£0.00"; kept as recorded, since the email also went to those missing sponsorship
evidence, not only money. Stored values are float32 renderings of pence (e.g. 133.60001); each
is within 0.0005 of a whole number of pence (asserted) and is written as that 2-decimal value,
so `,.2f` renders it without rounding anything a person saw.

PAPER ERRATA SEEN. Table 1 labels the gender counts Male 1046/1045 and Female 1088/1118; the
deposit has F 1046/1045 and M 1088/1118, so the table's labels are swapped (the counts match
exactly). The reported constant 0.274 is the absolute value of the logit, -0.274.

INDEPENDENT REFERENCE (the paper; tests/test_gen_silva_john_ucl.py recomputes from the BUILT
rows): n 2,135 control and 2,163 treatment; Table 1's year and round counts by arm (1135/1136,
1000/1027, 732/732, 1403/1431); the four round sizes; age mean 27.1 and 27.0; debt mean £3,789
and £3,710; baseline payment 0.43; and Model 1, logit treatment coefficient -0.027 and constant
(-)0.274, reproduced to the third decimal from the arm payment rates (0.43185 and 0.42534).

LICENCE. Data CC BY 4.0 (the Figshare item page); article CC BY.
"""

from __future__ import annotations

import argparse
import hashlib
import math
import re
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "silva_john_ucl"
RAW = REPO / "data" / "raw" / STUDY_ID
CSV = RAW / "socialnorms_tuitionfees_data.csv"
PAPER = RAW / "silva_john.txt"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"
DATA_FILE = f"{STUDY_ID}.csv"
CSV_SHA256 = "5e08adf95f8faf74f1d60ff0541d85bb13c403c556dbfd52396d2a0b76ab926d"

LICENCE = (
    "Data CC BY 4.0, as the Figshare item page shows it (https://figshare.com/s/"
    "cde25efbb058429689a4, read 28 Dec 2026); article CC BY (PLoS ONE)."
)
SOURCE = (
    "Silva A, John P (2017), 'Social norms don't always work: An experiment to encourage more "
    "efficient fees collection for students', PLoS ONE 12(5): e0177354, doi "
    "10.1371/journal.pone.0177354. Data: Figshare, 'The use of social norms on the payment of "
    "University tuition fees', socialnorms_tuitionfees_data.csv (file 8386373). Field "
    "experiment at University College London, November 2013 to February 2015."
)

NORM_LINE = "OVER 90% OF UCL STUDENTS HAVE ALREADY PAID."
INTRO = "You received this email from the UCL Student Fees Office:"
OUTCOME_NOTE = (
    "(The email asked no question; this row records whether you paid your tuition fees debt "
    "within 14 days of the email being sent.)"
)
PAID_LABELS = ("Did not pay within 14 days", "Paid within 14 days")
SESSION_FALLBACK = "(here the email named the academic session)"

# Personal fields of the printed copy -> what the row says in their place.
HEADER_PRINTED = "Student ID: 010207306–11/Nov/2013"
HEADER = "Student ID: (here the email gave your student number and a date)"
GREETING_PRINTED = "Dear Student Name,"
GREETING = "Dear (here the email gave your name),"
BALANCE_PRINTED = "The balance now due is £2,375.00."
BALANCE = "The balance now due is £{{balance}}."
SESSION_PRINTED = "If you enrolled for the 2013/14 session"
SESSION = "If you enrolled for the {{session}} session"

# Each paragraph's opening words, in order, as the PDF indents them (pages 6-7). The
# signature's lines are one paragraph, kept as lines.
OPENINGS = [
    "Student ID:",
    "Dear Student Name,",
    "Your UCL Time Limited Enrolment",
    "OVER 90% OF UCL STUDENTS",  # treatment only
    "PLEASE PAY THE AMOUNT DUE NOW.",
    "The easiest way to pay",
    "You can ask somebody",
    "IF YOU FAIL TO ACT",
    "Students in debt to UCL",
    "Please accept our apologies",
    "Any enquiries should be directed",
]
SIGNATURE = [
    "University College London,",
    "Student Fees & Credit Control Section",
    "Gower Street",
    "London, WC1E 6BT",
    "Tel: +44 (0)20 7679 4125 or 4128",
]

ROUND_SIZES = {(1, 1): 812, (1, 2): 1459, (2, 1): 652, (2, 2): 1375}
N_ARM = {0: 2135, 1: 2163}
MONTH = {1: "November", 2: "February"}
SESSION_NAME = {1: "2013/14", 2: "2014/15"}
SEX = {"M": "Male", "F": "Female"}


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------


def _is_footer(line: str) -> bool:
    return (
        line.startswith("PLOS ONE |")
        or line == "Social norms don’t always work"
        or bool(re.fullmatch(r"\d/9", line))
    )


@cache
def email_lines(which: str) -> list[str]:
    """The Appendix email's lines ("Treatment email" or "Control email"), footer removed."""
    text = PAPER.read_text()
    ends = {"Treatment email": "Control email", "Control email": "Acknowledgments"}
    assert text.count(f"\n{which}\n") == 1 and text.count(f"\n{ends[which]}\n") == 1
    body = text.split(f"\n{which}\n", 1)[1].split(f"\n{ends[which]}\n", 1)[0]
    return [ln.strip() for ln in body.split("\n") if ln.strip() and not _is_footer(ln.strip())]


@cache
def email_paragraphs(which: str) -> list[str]:
    """The email as paragraphs: PDF wraps joined by a space, the signature kept as lines."""
    lines = email_lines(which)
    sig = lines.index(SIGNATURE[0])
    assert lines[sig:] == SIGNATURE, lines[sig:]
    paras: list[str] = []
    for ln in lines[:sig]:
        if any(ln.startswith(o) for o in OPENINGS):
            paras.append(ln)
        else:
            assert paras, ln
            paras[-1] += " " + ln
    starts = [next(o for o in OPENINGS if p.startswith(o)) for p in paras]
    expected = OPENINGS if which == "Treatment email" else [o for o in OPENINGS if o != OPENINGS[3]]
    assert starts == expected, starts
    return [*paras, "\n".join(SIGNATURE)]


def personalised(paras: list[str]) -> str:
    """The email with its four per-student places replaced (see the docstring)."""
    out = []
    for p in paras:
        if p.startswith("Student ID:"):
            assert p == HEADER_PRINTED, p
            p = HEADER
        elif p.startswith("Dear "):
            assert p == GREETING_PRINTED, p
            p = GREETING
        else:
            for printed, ours in [(BALANCE_PRINTED, BALANCE), (SESSION_PRINTED, SESSION)]:
                if printed in p:
                    assert p.count(printed) == 1
                    p = p.replace(printed, ours)
        out.append(p)
    text = "\n\n".join(out)
    for gone in ("010207306", "11/Nov/2013", "Student Name", "2,375", "2013/14"):
        assert gone not in text, gone
    return text


def arm_texts() -> dict[int, str]:
    treat, control = email_paragraphs("Treatment email"), email_paragraphs("Control email")
    assert [p for p in treat if p != NORM_LINE] == control, "the emails differ by one line"
    assert treat.count(NORM_LINE) == 1 and treat.index(NORM_LINE) == 3
    assert "PLEASE PAY THE AMOUNT DUE NOW." in control
    return {k: INTRO + "\n\n" + personalised(v) for k, v in [(0, control), (1, treat)]}


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


def pence(x: float) -> str:
    """A float32-stored amount as its 2-decimal value; refuses anything not near pence."""
    p = round(x * 100)
    assert math.isclose(x * 100, p, abs_tol=0.05), x
    return f"{p / 100:.2f}"


def read_deposit() -> pd.DataFrame:
    assert hashlib.sha256(CSV.read_bytes()).hexdigest() == CSV_SHA256
    d = pd.read_csv(CSV)
    assert list(d.columns) == [
        "id",
        "treatment",
        "days_to_pay",
        "round",
        "year",
        "paid_14days",
        "age",
        "initial_debt",
        "gender",
    ], list(d.columns)
    return d


def prep() -> pd.DataFrame:
    d = read_deposit()
    assert len(d) == 4298
    assert d.groupby(["year", "round"]).size().to_dict() == ROUND_SIZES
    assert d["treatment"].value_counts().to_dict() == N_ARM
    assert set(d["paid_14days"]) == {0, 1}
    paid = d["days_to_pay"].notna() & (d["days_to_pay"] <= 14)
    assert (paid == (d["paid_14days"] == 1)).all(), "paid_14days is days_to_pay <= 14"
    pid = "y" + d["year"].astype(str) + "r" + d["round"].astype(str) + "_" + d["id"].astype(str)
    assert pid.is_unique
    assert set(d["gender"].dropna()) == set(SEX)
    assert d["initial_debt"].notna().all() and (d["initial_debt"] >= 0).all()
    out = pd.DataFrame(
        {
            "pid": pid,
            "arm": d["treatment"],
            "paid_14days": d["paid_14days"],
            "balance": d["initial_debt"].map(pence),
            "session": d["year"].map(SESSION_NAME),
            "age": d["age"].astype("Int64"),
            "sex": d["gender"].map(SEX),
            "reminder_month": d["round"].map(MONTH),
            "academic_year": d["year"].map(SESSION_NAME),
            "initial_debt": d["initial_debt"].map(lambda x: f"£{float(pence(x)):,.2f}"),
        }
    )
    assert out.drop(columns=["age", "sex"]).notna().all().all()
    return out


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------

TITLE = (
    "A descriptive norm in a university fees reminder: late-paying UCL students get the usual "
    "Student Fees Office email or the same email with 'OVER 90% OF UCL STUDENTS HAVE ALREADY "
    "PAID.' added; did they pay within 14 days?"
)


def notes() -> str:
    return (
        f"{SOURCE}\n\nGENERATED by scripts/gen_silva_john_ucl.py; every judgement is in its "
        "docstring.\n\n"
        "Field experiment: 4,298 UCL students who had not paid their tuition fees on time, in "
        "four reminder rounds (November 2013, February 2014, November 2014, February 2015), "
        "randomised (blocked by age and gender) to the Fees Office's usual reminder email or "
        f"the same email with one line added near the top: '{NORM_LINE}' Both emails are "
        "word-for-word from the paper's Appendix (data/raw/silva_john_ucl/silva_john.pdf, "
        "pages 6-7) and differ by that line alone. Each student "
        "appears once.\n\n"
        "CONDITION. One sentence of ours opens it: "
        f"'{INTRO}' The printed email is one student's copy, so its personal places are "
        f"handled as follows. The ID line reads '{HEADER}' and the greeting '{GREETING}' "
        "(clauses of ours; the deposit holds neither). The balance due is the student's "
        "initial_debt from the deposit, in the email's own form (£ with thousands comma and "
        "pence); that this column is the figure the email printed is a judgement (the paper "
        "calls it the initial amount of debt). The academic session reads 2013/14 for 2013/14 "
        f"rows, as printed, and '{SESSION_FALLBACK}' for 2014/15 rows, since no 2014/15 copy "
        "is printed. The printed copy (November 2013) is applied to all four rounds, as the "
        "paper describes one email kept in its existing wording.\n\n"
        f"OUTCOME. Real behaviour. The email asked nothing, so a note of ours: '{OUTCOME_NOTE}' "
        f"(0 '{PAID_LABELS[0]}', 1 '{PAID_LABELS[1]}'; the deposit's paid_14days, which equals "
        "days_to_pay <= 14 for every student).\n\n"
        "PERSONA. Age and sex as recorded (one blank each), the month and academic year of "
        "the reminder, and the initial debt in pounds. Participant ids are year, round and "
        "the deposit's within-round id."
    )


def recipe() -> dict[str, Any]:
    texts = arm_texts()
    return {
        "study_id": STUDY_ID,
        "source": "figshare",
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes(),
        "condition": {
            "source_var": "arm",
            "factors": ["norm_line"],
            "considered_and_rejected": {
                "days_to_pay": "Days from the email to payment, blank for 2,205 who did not "
                "pay in the period; the same act as paid_14days (paid_14days = 1 exactly when "
                "days_to_pay <= 14), so not built as a second outcome.",
            },
            "arms": [
                {
                    "raw": 0,
                    "condition_num": 0,
                    "factors": {"norm_line": "none"},
                    "text": texts[0],
                },
                {
                    "raw": 1,
                    "condition_num": 1,
                    "factors": {"norm_line": "over_90_percent_paid"},
                    "text": texts[1],
                },
            ],
        },
        "outcomes": [
            {
                "var": "paid_14days",
                "task_num": 0,
                "question": OUTCOME_NOTE,
                "scale": {
                    "min": 0,
                    "max": 1,
                    "min_label": PAID_LABELS[0],
                    "max_label": PAID_LABELS[1],
                },
                "response_recode": {0: 0, 1: 1},
            }
        ],
        "response_recode": {},
        "missing_codes": [],
        "persona_map": {
            "age": "age",
            "sex": "sex",
            "reminder_month": "reminder_month",
            "academic_year": "academic_year",
            "initial_debt": "initial_debt",
        },
        "value_fills": {
            "balance": {"var": "balance", "kind": "number", "format": ",.2f"},
            "session": {
                "var": "session",
                "kind": "text",
                "mapping": {"2013/14": "2013/14"},
                "fallback": SESSION_FALLBACK,
            },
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
