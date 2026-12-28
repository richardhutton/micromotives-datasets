#!/usr/bin/env python3
"""Write recipes/osf_scu2f.yaml: a one-shot public goods game under time pressure or forced delay.

Bouwmeester S, Verkoeijen PPJL, Aczel B, et al. (2017), "Registered Replication Report: Rand,
Greene, and Nowak (2012)", Perspectives on Psychological Science 12(3):527-542,
doi:10.1177/1745691617693624. OSF project scu2f (https://osf.io/scu2f/): Materials (rftsp: the
three Qualtrics files Rand_RRR_Qualtrics_150821/150907/150908.qsf and the payoff sheet), Official
Protocol (ypd78: Protocol_Rand_150824.pdf), Data and Analyses (9tpgx: Data.zip, the codebook,
Scripts.zip with the authors' R analysis), Manuscript (xyfqn: the accepted pre-data manuscript).

    uv run python scripts/gen_osf_scu2f.py --prep    # write the coded data file
    uv run python scripts/gen_osf_scu2f.py           # write the recipe
    uv run python scripts/gen_osf_scu2f.py --check   # exit 1 if the recipe differs

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

THE DESIGN. Each person is put in a group of four with three others in the room, given $4 and
decides how much (0 to 400 cents) to put in a common project that is doubled and split four
ways. Randomised by the Qualtrics BlockRandomizer (EvenPresentation, one of two blocks): time
pressure ("You must make your decision in less than 10 seconds!", with a countdown) or forced
delay ("You must wait and think for at least 10 seconds before making your decision!", with a
count-up). One decision, one outcome: the contribution in cents, Q70_1 under time pressure and
FDD_1 under delay. Nobody has both (asserted); the arm is which column is filled.

WHICH SITES ARE BUILT. The deposit has 21 labs (Data.zip, one CSV each). The protocol's
screens "are for USA labs"; labs elsewhere translated them and "adjust[ed] this amount to
account for differences in currency" (protocol, "Note for non-USA labs"). We hold only the
English US wording (the three .qsf files; their question texts are identical, asserted), so a
site is built only where we can show its people read that wording:
- BUILT, the five US labs, each from its own lab page on OSF (linked from the RRR's Participating
  Labs wiki): Hauser (Harvard, "No differences or additions are planned", "officially provided
  materials"), Salomon (Illinois, "the provided materials, including the Qualtrics script"),
  Wills (NYU, the same, plus a questionnaire appended after the protocol's measures),
  Trueblood (Guo & Trueblood, Vanderbilt in the data's coordinates, "the provided materials,
  including the Qualtrics scripts"), Neal (Arizona State; its lab page has no readable
  implementation component). Neal's and Salomon's CSVs keep Qualtrics's second header row,
  which holds each question's text as fielded: their game screen and both decision screens
  open with the .qsf's words (asserted in the tests), and their slider runs 0-400 (asserted for
  all five).
- NOT BUILT, the two UK labs. Espin (Middlesex University London): its lab log says "participants
  made their contributions in Pounds, instead of Dollars, with a maximum contribution for each
  participant of 4 Pounds". The pound wording was never deposited; writing it ourselves ("£4",
  "400 pence"?) would be fabricating the stimulus. Hernan (Nottingham): its implementation page
  says both "We will be using the provided materials, including the Qualtrics scripts" and "We
  will payout subjects in GBP", so whether its screen said $ or £ cannot be determined from the
  source. Both are recorded as not built, with these reasons.
- NOT BUILT, the fourteen other labs (Hungary, Spain, Netherlands x2, Denmark, Germany x3,
  France, Portugal, Sweden x2, Czech Republic, India): translated and/or re-denominated
  instruments that were not deposited (Lohse's CSV header shows a German screen; the slider
  maxima are 550, 65, 3000, 80, 40, 2 in local units). Pagà has no time-pressure column at all
  (its file names it TPC_1, and it is not built anyway).

SCREENS AND WHAT THE ROW CARRIES. The condition is screen 2 (the game, shared by both arms,
`shared_context`) and the arm's own instruction from screen 3, word-for-word from QID5 and
QID99/QID57 of Rand_RRR_Qualtrics_150907.qsf, HTML removed: a <div>/<p> is a paragraph,
<br> a line break, &nbsp; a space; the bold-underline on "make your decision in less than 10
seconds" and "wait and think for at least 10 seconds" is lost (formatting, not words).
Typography normalised (curly apostrophe, en dash). The instrument's own typo "Please carefully
consider you decision" is kept. The outcome is the slider's question, "Please use the slider to
choose the amount of money you wish to contribute.", the last sentence of the same screen,
answered 0 to 400 (CSSliderMin/Max, asserted; NumDecimals 0); the unit is the game text's own
"(from 0 to 400 cents)", so no words are added. The slider's answer label ("Your contribution:")
and its start position (about the middle) are not carried.
NOT CARRIED, and why:
- Screen 1 ("You will receive a $5 show-up fee ..."): the protocol lets labs change it ("[Labs
  using subject pools might not provide the show-up fee]") and they did: Neal's fielded header
  reads "You will receive two credit...", and Wills paid "five dollars (or course credit)". No
  single wording is true for everyone, and it is about the session's pay, not the game.
- The timers ("Time remaining:" over a countdown from 10; "Time elapsed so far:" over a
  count-up): a live number we cannot render; describing it would be our words about what was
  shown. The arm's instruction states the time rule in the instrument's own words. The timer
  did not advance the page (TPT MaxSeconds 0), so time-pressure people could and did take
  longer than 10 seconds.
- The comprehension items (Un1, Un2), the motive (free text), the individualism-collectivism
  battery, experience, trust and the debriefing items: measures taken after the decision, not
  the experiment's outcome. The two comprehension items are the authors' exclusion check.

SAMPLE: the authors' primary analysis, exactly. Rand_Analysis.R, `Rand.Analysis(type='main',
exclude=0)`, which every lab and the meta-analysis ran: rm.missing (drop anyone whose
contribution is missing on the decision screen they reached) and rm.age (keep 18-34 by 2015
minus year of birth, which also drops anyone who gave no year; the protocol required "students
under the age of 35"). Nobody else is dropped: the protocol's primary analysis keeps people who
broke the time rule "in order to avoid selection effects", and keeps the experienced and the
non-comprehending (those are the secondary analyses). The people the R keeps who reached
neither decision screen (counted as delay with 0 by its rowSums) are checked to be none for
the five built labs, so the built sample is the authors' sample exactly. Kept: Hauser 166,
Neal 156, Salomon 198, Trueblood 143, Wills 147 (810 people, 810 rows).

PERSONA. The two the survey asked that describe the person:
- year_of_birth <- yearborn, a drop-down whose codes 1-80 the .qsf labels 1920-1999 (asserted
  code k -> 1919 + k), as answered. Not age: the survey ran Oct 2015-Apr 2016 and asked only the
  year; the authors' "2015 minus year" is their approximation, used for the exclusion only.
- gender <- gender, "What is your gender?", the .qsf's labels 1 Male, 2 Female, 3 Other (a real
  answer, kept).
Left out: "In which city and country did you grow up?" (free text, uncoded, often a town name);
"How many participants in the room do you know?" (about the session, not the person; the ML2
convention leaves out site too); the trust items and scales (answered after the decision, so
possibly moved by it). The lab is not a persona field and not a factor (not randomised; the
built labs share one wording); it is in each participant id ("Hauser:R_...").

INDEPENDENT REFERENCE. The authors' own R code (Scripts/Rand_Analysis.R, deposited in
Scripts.zip), run on the deposited CSVs, gives each lab's mean percentage contributed per arm
(time pressure, forced delay): Hauser 52.0774, 54.0945; Neal 74.2099, 69.2900; Salomon 62.9158,
63.1650; Trueblood 66.7367, 66.6029; Wills 48.3367, 49.7500; and Ns 84/82, 81/75, 98/100,
75/68, 75/72. The test recomputes all of them from the BUILT rows (contribution / 400 x 100)
and pins them to four decimals.

LICENCE. None stated on OSF scu2f or its components (read 28 Dec 2026). A missing licence does
not block a private build (rich, 9 Nov 2026).
"""

from __future__ import annotations

import argparse
import csv
import html
import io
import json
import re
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_scu2f"
RAW = REPO / "data" / "raw" / STUDY_ID
DATA = RAW / "data" / "Data"
QSF = RAW / "Rand_RRR_Qualtrics_150907.qsf"
QSF_OTHERS = [RAW / "Rand_RRR_Qualtrics_150821.qsf", RAW / "Rand_RRR_Qualtrics_150908.qsf"]
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"
DATA_FILE = f"{STUDY_ID}.csv"

LICENCE = (
    "None stated: OSF project scu2f and its components (Materials rftsp, Official Protocol "
    "ypd78, Data and Analyses 9tpgx) carry no licence (OSF, read 28 Dec 2026). A missing "
    "licence does not block a private build (rich, 9 Nov 2026)."
)
PAPER = (
    'Bouwmeester S, Verkoeijen PPJL, Aczel B, et al. (2017), "Registered Replication Report: '
    'Rand, Greene, and Nowak (2012)", Perspectives on Psychological Science 12(3):527-542, '
    "doi:10.1177/1745691617693624. OSF project scu2f (https://osf.io/scu2f/)."
)

# The five US labs, keyed by the deposit's file prefix, with what each lab page says.
US_LABS = {
    "Hauser": "Harvard University (lab page osf.io/3xv45: officially provided materials, "
    "no differences planned)",
    "Neal": "Arizona State University (lab page osf.io/xacg7; the CSV's second header row "
    "shows the fielded game and decision screens)",
    "Salomon": "University of Illinois (lab page osf.io/5t4wu: the provided Qualtrics script; "
    "the CSV's second header row shows the fielded screens)",
    "Trueblood": "Vanderbilt University (lab page osf.io/txumy: the provided Qualtrics scripts)",
    "Wills": "New York University (lab page osf.io/tgvum: the provided Qualtrics scripts)",
}
# Labs not built, with the reason (recorded in the notes and in docs/SKIPPED.md's source).
NOT_BUILT = {
    "Espin": "UK (Middlesex University London): contributions made in pounds (lab log), and "
    "the pound wording was not deposited",
    "Hernan": "UK (University of Nottingham): paid in GBP and 'the provided materials'; "
    "whether the screen said $ or GBP cannot be determined",
}
# Columns, 1-based as Rand_Analysis.R reads them, asserted against each file's header.
COLUMNS = {
    "V1": 1,
    "Q70_1": 18,
    "Q48": 19,
    "TPT_3": 22,
    "FDD_1": 24,
    "Q49": 25,
    "FDT_3": 28,
    "yearborn": 85,
    "gender": 86,
}
SLIDER_MAX = 400
AGE_RULE = (18, 34)  # Rand_Analysis.R rm.age: 2015 - (yearborn + 1919), kept 18-34
SURVEY_YEAR = 2015
ARM = {"time_pressure": 1, "forced_delay": 2}
GENDER = {1: "Male", 2: "Female", 3: "Other"}
_TYPO = {"\xa0": " ", "’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-"}


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------


@cache
def questions(path: Path = QSF) -> dict[str, dict[str, Any]]:
    """The .qsf's questions by export tag."""
    q = json.loads(path.read_text(encoding="utf-8"))
    out = {}
    for e in q["SurveyElements"]:
        if e["Element"] == "SQ":
            out[e["Payload"]["DataExportTag"]] = e["Payload"]
    return out


def plain(markup: str) -> list[str]:
    """HTML to paragraphs: a <div>/<p> ends a paragraph, <br> is a line break, tags dropped."""
    s = re.sub(r"<!--.*?-->", "", markup, flags=re.S)
    s = re.sub(r"<br\s*/?>\s*", "\x01", s, flags=re.I)
    s = re.sub(r"</?(div|p)\b[^>]*>", "\x02", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    paras = []
    for chunk in s.split("\x02"):
        lines = [re.sub(r"\s+", " ", x).strip() for x in chunk.split("\x01")]
        text = "\n".join(x for x in lines if x)
        if text:
            paras.append(text)
    return paras


def game_text() -> str:
    """Screen 2 (QID5, Intro2), every paragraph word-for-word."""
    paras = plain(questions()["Intro2"]["QuestionText"])
    assert paras[0].startswith("You have been randomly assigned to interact with 3"), paras[0]
    assert paras[-1].startswith("Once you and the other people have chosen"), paras[-1]
    assert len(paras) == 8, len(paras)
    return "\n\n".join(paras)


SLIDER_QUESTION = "Please use the slider to choose the amount of money you wish to contribute."


def decision_screen(tag: str) -> tuple[str, str]:
    """(the arm's instruction, the slider question) from a decision screen."""
    p = questions()[tag]
    assert p["QuestionType"] == "Slider", tag
    cfg = p["Configuration"]
    assert cfg["CSSliderMin"] == 0 and cfg["CSSliderMax"] == SLIDER_MAX, tag
    assert str(cfg["NumDecimals"]) == "0", tag
    paras = plain(p["QuestionText"])
    assert len(paras) == 2 and paras[1] == SLIDER_QUESTION, paras
    return paras[0], paras[1]


def arm_texts() -> dict[str, str]:
    tp, _ = decision_screen("Q70")
    fd, _ = decision_screen("FDD")
    assert tp.endswith("You must make your decision in less than 10 seconds!"), tp
    assert fd.startswith("Please carefully consider you decision."), fd  # source typo kept
    return {"time_pressure": tp, "forced_delay": fd}


def assert_qsf_versions_agree() -> None:
    """The three deposited .qsf files word their questions identically."""
    base = {k: (v.get("QuestionText"), v.get("Choices")) for k, v in questions().items()}
    for path in QSF_OTHERS:
        other = {k: (v.get("QuestionText"), v.get("Choices")) for k, v in questions(path).items()}
        assert other == base, path.name


def assert_persona_codes() -> None:
    q = questions()
    years = q["yearborn"]["Choices"]
    assert len(years) == 80 and q["yearborn"].get("RecodeValues") is None
    assert all(years[str(k)]["Display"] == str(1919 + k) for k in range(1, 81))
    g = q["gender"]
    assert g.get("RecodeValues") is None
    assert {int(k): v["Display"] for k, v in g["Choices"].items()} == GENDER


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


def read_lab(lab: str) -> pd.DataFrame:
    """A lab's CSV as deposited, as strings: header row kept, Qualtrics's second row dropped."""
    raw = (DATA / f"{lab}_PAEX_Rand_Data.csv").read_bytes()
    for enc in ("utf-8", "cp1252"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    rows = list(csv.reader(io.StringIO(text)))
    header, second, body = rows[0], rows[1], rows[2:]
    for col, pos in COLUMNS.items():
        assert header[pos - 1] == col, (lab, col, header[pos - 1])
    assert not any(second) or second[0] == "ResponseID", (lab, second[:3])
    return pd.DataFrame(body, columns=header)


def num(s: pd.Series) -> pd.Series:
    return pd.to_numeric(s.replace("", None), errors="coerce")


def authors_sample(lab: str) -> pd.DataFrame:
    """The lab's rows kept by Rand_Analysis.R's main analysis (rm.missing, then rm.age)."""
    df = read_lab(lab)
    tp, fd = num(df["Q70_1"]), num(df["FDD_1"])
    shown_tp, shown_fd = num(df["Q48"]), num(df["Q49"])
    assert not (tp.notna() & fd.notna()).any(), lab
    missing = (tp.isna() != shown_tp.isna()) | (fd.isna() != shown_fd.isna())
    df = df[~missing.values]
    year = num(df["yearborn"]) + 1919
    age = SURVEY_YEAR - year
    return df[age.between(*AGE_RULE).values].reset_index(drop=True)


def prep() -> pd.DataFrame:
    assert_persona_codes()
    out = []
    for lab in US_LABS:
        df = authors_sample(lab)
        tp, fd = num(df["Q70_1"]), num(df["FDD_1"])
        # Everyone the authors keep made exactly one decision (no rowSums-zero rows).
        assert (tp.notna() ^ fd.notna()).all(), lab
        contrib = tp.fillna(fd)
        assert contrib.between(0, SLIDER_MAX).all() and (contrib == contrib.round()).all(), lab
        g = num(df["gender"])
        assert g.dropna().isin(list(GENDER)).all(), lab
        assert df["V1"].is_unique and df["V1"].str.startswith("R_").all(), lab
        out.append(
            pd.DataFrame(
                {
                    "pid": lab + ":" + df["V1"],
                    "lab": lab,
                    "arm": [ARM["time_pressure"] if t else ARM["forced_delay"] for t in tp.notna()],
                    "contribution": contrib.astype(int).values,
                    "year_of_birth": (num(df["yearborn"]) + 1919).astype(int).astype(str).values,
                    "gender": [None if pd.isna(v) else GENDER[int(v)] for v in g],
                }
            )
        )
    data = pd.concat(out, ignore_index=True)
    assert data["pid"].is_unique
    return data


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------

TITLE = (
    "A one-shot public goods game with three others in the room: how much of $4 to put in a "
    "common project that is doubled and shared, decided in under 10 seconds or after waiting "
    "at least 10 (Registered Replication Report of Rand, Greene & Nowak 2012, five US labs)"
)
KEPT = {"Hauser": 166, "Neal": 156, "Salomon": 198, "Trueblood": 143, "Wills": 147}


def notes() -> str:
    built = "; ".join(f"{lab} ({where}): {KEPT[lab]}" for lab, where in US_LABS.items())
    skipped = "; ".join(f"{lab}: {why}" for lab, why in NOT_BUILT.items())
    return (
        f"{PAPER}\n\nGENERATED by scripts/gen_osf_scu2f.py; every judgement is in its "
        "docstring.\n\n"
        "Lab sessions, 2015-2016, students in groups of 12 or more, put in groups of four. "
        "Randomised by the Qualtrics BlockRandomizer: time pressure (decide in under 10 "
        "seconds) or forced delay (wait at least 10). The condition is the game screen "
        "(shared) and the arm's instruction, word-for-word from Rand_RRR_Qualtrics_150907.qsf "
        "(QID5; QID99 and QID57; the three deposited .qsf versions word them identically); "
        "the outcome is the same screen's slider question, answered 0 to 400 cents. "
        "Typography normalised; bold and underline lost; the typo 'consider you decision' "
        "kept; no words added. Not carried: screen 1 (the show-up fee, which labs reworded), "
        "the on-screen timers (a live number), and the measures taken after the decision.\n\n"
        "SITES. Built, the five US labs, which fielded the English dollar wording we hold: "
        f"{built} (810 people). Not built: {skipped}; and the fourteen labs outside the US "
        "and UK, which fielded translated or re-denominated screens that were not deposited.\n\n"
        "SAMPLE. The authors' primary analysis (Rand_Analysis.R, exclude=0): anyone missing "
        "a contribution on the screen they reached is dropped, and anyone outside 18-34 by "
        "2015 minus year of birth (or with no year). People who broke the time rule, the "
        "experienced and those who failed the comprehension items are kept, as the protocol's "
        "primary analysis keeps them.\n\n"
        "PERSONA. Year of birth (as answered) and gender (Male, Female, Other, the .qsf's "
        "labels). The lab is in each participant id."
    )


def recipe() -> dict[str, Any]:
    assert_qsf_versions_agree()
    texts = arm_texts()
    arms = [
        {
            "raw_values": {"arm": ARM[level]},
            "condition_num": i,
            "factors": {"decision_time": level},
            "text": texts[level],
        }
        for i, level in enumerate(ARM)
    ]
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
            "source_vars": ["arm"],
            "factors": ["decision_time"],
            "considered_and_rejected": {
                "lab": "The RRR site (the deposit's file, kept as `lab` and in the participant "
                "id). Not randomised; the five built labs fielded one wording.",
                "show_up_fee": "Screen 1's payment sentence, which labs reworded (Neal: "
                "credits); not part of the game and not one wording for everyone.",
            },
            "on_screen_construction": {
                "randomly assigned": "The game screen's own first sentence, word-for-word "
                "in both arms: 'You have been randomly assigned to interact with 3 of the other "
                "people in the room.' It describes the grouping every player was told about, "
                "not the time condition, which is the arm.",
            },
            "shared_context": game_text(),
            "arms": arms,
        },
        "outcomes": [
            {
                "var": "contribution",
                "task_num": 0,
                "question": SLIDER_QUESTION,
                "scale": {"min": 0, "max": SLIDER_MAX},
            }
        ],
        "response_recode": {k: k for k in range(SLIDER_MAX + 1)},
        "missing_codes": [],
        "persona_map": {"year_of_birth": "year_of_birth", "gender": "gender"},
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
        counts = data.groupby("lab").size().to_dict()
        assert counts == KEPT, counts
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
