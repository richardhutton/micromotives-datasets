#!/usr/bin/env python3
"""Write recipes/osf_nwxtq_warning_label.yaml: a gambling product message in return-to-player
or house-edge form, with or without a volatility statement, then what people think it means
and how it moves their perceived chances of coming out ahead.

    uv run python scripts/gen_osf_nwxtq.py --prep    # check the deposit, write the coded file
    uv run python scripts/gen_osf_nwxtq.py           # write the recipe
    uv run python scripts/gen_osf_nwxtq.py --check   # exit 1 if the recipe or coded file differ

Newall PWS, Walasek L & Ludvig EA, "Risk communication improvements for gambling: House-edge
information and volatility statements", Psychology of Addictive Behaviors 36(4), 358-363,
doi:10.1037/adb0000695; the accepted manuscript from WRAP (wrap.warwick.ac.uk/142346), read as
paper/paper.txt (`pdftotext -layout`). Data and materials: OSF node nwxtq, "Gambling warning
label format and volatility" (https://osf.io/nwxtq/, created 30 May 2020). LICENCE: the OSF node
states none (node_license null, read via the OSF API on 16 Dec 2026); built on rich's approval, 16 Dec 2026.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/osf_nwxtq/, gitignored, downloaded 16 Dec 2026): materials.qsf (the fielded
Qualtrics survey, "RTP HE length and format", last modified 31 May 2020), materials.docx (its
printout; its 19 pictures are Qualtrics' small option-shuffle icons, no stimulus),
data__participants.csv (2,203 rows, the authors' cleaned file), codebook.txt, the authors' R
script (saved as newall_R.R, read, never run) and paper/ (the manuscript).

SAMPLE. Prolific, 30-31 May 2020, "2,203 UK nationals" eligible because their Prolific profile
says they play online casino games (paper, Participants). All 2,203 are built. The authors
analyse the 2,025 who reported gambling in the past year (`cs1` != 0, preregistered); the 178
others saw the same screens and answered both questions, so their rows are real answers, and
the answer key applies the authors' exclusion only to reproduce their figures. Prolific's
"current country of residence" is the United Kingdom for 2,074, blank for 122 and elsewhere for
7; it is mapped as persona rather than used to filter.

THE DESIGN (the .qsf flow). After consent, a BlockRandomizer (SubSet 1, EvenPresentation)
sends each person to ONE of eight blocks: message format (return-to-player / house-edge) x
volatility statement (absent / present) x question order (perception first / understanding
first). Each block has two pages; each page repeats the introduction and the message, then asks
one question. The data hold the three factors as `he` (1 house-edge), `length` (1 volatility
statement) and `flip` (1 understanding first), per the codebook. Which block wrote which code is
not in the deposit (no raw Qualtrics export); the codebook says, and the answer key checks
`he` and `length` against the paper's Table 1 (per-cell N and every answer's share). `flip` has
no published figure to check it against; it rests on the codebook alone.

WORDING AUTHORITY: the .qsf, HTML stripped, typography normalised (curly quotes straight,
non-breaking spaces). The introduction is identical on all sixteen pages (asserted); it goes in
`shared_context`. The message is each block's own text, identical on its two pages after
normalising (asserted), and the paper's Design section quotes the same words. The quotation
marks are on screen and kept. One irregularity, a matter of typography: several pages open the
message with a curly quote and close it with a straight one.

OUTCOMES.
  0 `perception`: "How does the above message affect your perceived chances of winning?" then
    "My chances of winning are..." (the .qsf's two lines, joined by a space), 1 "Very low
    chance of coming out ahead" .. 4 "Neither high nor low chance of coming out ahead" .. 7
    "Very high chance of coming out ahead". Shown from 7 down to 1; the .qsf's recode values
    equal its choice ids and the codebook says 7 is "very high" (asserted against the .qsf).
  1 `understanding`: "Which of the following best describes what the message means?", four
    options, codes = the .qsf choice ids (recode values none; the codebook says 4 is correct,
    the paper's Table 1 gives each option's share and the answer key reproduces all sixteen).
    NOMINAL: the options carry no order. The .qsf shuffles them per person ("Randomization":
    "All") and the order is not recorded, so the question lists them in the .qsf's order with
    the clause "(the options were shown in a random order)" (CONVENTIONS, choice sets whose
    on-screen order was randomised and not recorded), then '1 means "..."; ...'.
  WHY THE UNDERSTANDING QUESTION IS BUILT although it has a right answer (CONVENTIONS,
  "Attention and recall checks are not outcomes"): it is not a check that the respondent read
  the screen. It is the paper's preregistered primary outcome, whether people understand a
  regulated product message, and 45% of those shown the UK's current wording got it wrong.
  Predicting that misunderstanding is the behaviour. Flagged for the checker and for rich.

QUESTION ORDER (CONVENTIONS, "Narrating what the respondent did"; "Repeated measures within
one block"). Order was randomised and recorded (`flip`), so it reaches the text. The question
asked FIRST has the introduction and the message alone. The question asked SECOND has the same,
then one sentence of ours: "You had already been asked about this message:" followed by the
first question word-for-word, its options word-for-word in the .qsf's order (understanding:
"shown in a random order"; perception: "from" its top "to" its bottom option, the order on
screen). That is true for every row it appears in (forced response; every person answered
both). The words of ours, all of them: "You had already been asked about this message:",
"with the options", "(the options were shown in a random order)", "with options from", "to" and the joining
punctuation, plus the clause "(the options were shown in a random order)" in the understanding
question.

PERSONA. Prolific's own records, held before the study, as osf_ct8ae and rhfd6 map them: age
(years; 5 blank), sex, employment (crosswalk scheme uk_prolific_rhfd6, whose labels this export
shares), student status, country of birth, nationality, country of residence (not all UK) and
first language (Prolific's record; 2,001 English), and the online gambling games the person
reported playing (the Prolific screener; comma-separated as exported). Then the three items of
Rockloff's (2012) Consumption Screen for Problem Gambling, asked at the end of the survey, with
their answers word-for-word from the .qsf (the data hold the .qsf's recode values, 0-5 and 0-4;
asserted). They report the person's own gambling over the past 12 months, a behavioural history
rather than a reaction to the message, and they are the authors' covariate; rhfd6 keeps the
PGSI the same way. The two follow-ups are blank for "I have NEVER gambled ..." (the .qsf skips
them). Blank, as non-answers: "DATA EXPIRED" (Prolific) and sex "Prefer not to say". Prolific's
"Not in paid work (e.g. homemaker', 'retired or disabled)" carries two stray quote marks from the
export (169 people) beside the clean form (3); typography, removed. Not mapped: start/finish
times, durations and response times (instrument metadata) and the free-text feedback.
Domain: no persona field is a perception of a gambling message, and the message names no
persona category.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls and none were approved. Its four
questions are answered from the files: the assignment is the codebook's he/length/flip (the
authors' own analysis variables), the persona is above, the non-answers are Prolific's DATA
EXPIRED and "Prefer not to say", and the texts carry no questionnaire directives.

ANSWER KEY (tests/test_gen_osf_nwxtq.py, from the BUILT rows, 2,025 past-year gamblers): Table
1 (per-cell N and the share of each answer, 16 cells), the logistic model's odds ratios (3.49,
1.21, 0.69) and AIC (2650.47 with the interaction, 2652.56 without), the ordered-logit main
effects (OR 0.42 and 0.29, AIC 7413.15) and the in-text means (4.30 / 3.47, 4.47 / 3.29, 2.86),
and the sample's mean age 32.8 (SD 10.4) and 43.8% female.
"""

from __future__ import annotations

import argparse
import html
import io
import json
import re
import sys
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_nwxtq"
EXPERIMENT = "warning_label"
RAW = REPO / "data" / "raw" / STUDY_ID
QSF = RAW / "materials.qsf"
CSV = RAW / "data__participants.csv"
PAPER_TXT = RAW / "paper" / "paper.txt"
DATA_FILE = f"{STUDY_ID}_{EXPERIMENT}.csv"
DERIVED = RAW / DATA_FILE
RECIPE = REPO / "recipes" / f"{STUDY_ID}_{EXPERIMENT}.yaml"

N = 2203
ID_VAR = "pid"

LICENCE = (
    "None stated: OSF node nwxtq (https://osf.io/nwxtq/) carries no licence (node_license null, "
    "read via the OSF API on 16 Dec 2026). The paper names the node as the open home of its "
    "materials, data and preregistration. Built on rich's approval (16 Dec 2026), as for "
    "0EIQXL and osf_yu4cg."
)
PAPER = (
    'Newall PWS, Walasek L & Ludvig EA, "Risk communication improvements for gambling: '
    'House-edge information and volatility statements", Psychology of Addictive Behaviors '
    "36(4), 358-363, doi:10.1037/adb0000695. OSF nwxtq."
)

# The eight blocks of the randomiser: block description -> (he, length, flip).
BLOCKS: dict[str, tuple[int, int, int]] = {
    "return to player short": (0, 0, 0),
    "return to player short flip": (0, 0, 1),
    "return to player long": (0, 1, 0),
    "return to player long flip": (0, 1, 1),
    "Houseedge short": (1, 0, 0),
    "Houseedge short flip": (1, 0, 1),
    "Houseedge long": (1, 1, 0),
    "Houseedge long flip": (1, 1, 1),
}
INTRO_END = "message about the game:"
PERCEPTION_START = "How does the above message affect"
UNDERSTANDING_START = "Which of the following best describes"
RTP = '"This game has an average percentage payout of 90%."'
HE = '"This game keeps 10% of all money bet on average."'
VOLATILITY = (
    "It takes millions of plays for a gambling game to tend towards its average return. A "
    "gambling game will not return a minimum value of prizes in any given period of gambling."
)

# Consumption Screen for Problem Gambling: data column -> persona key. The answers are the
# .qsf's labels for each recode value.
CSPG = {
    "cs1": "how_often_did_you_gamble_in_the_past_12_months",
    "cs2": "how_much_time_did_you_spend_gambling_on_a_typical_day_in_which_you_gambled_in_the_"
    "past_12_months",
    "cs3": "how_often_did_you_spend_more_than_2_hours_gambling_on_a_single_occasion_in_the_past_"
    "12_months",
}
PROLIFIC = {
    "age": "age",
    "sex": "sex",
    "employment": "employmentstatus",
    "student_status": "studentstatus",
    "country_of_birth": "countryofbirth",
    "nationality": "nationality",
    "country_of_residence": "currentcountryofresidence",
    "first_language": "firstlanguage",
    "online_gambling_games_played": "onlinegamblinggames",
}
NON_ANSWERS = {"DATA EXPIRED", "Prefer not to say"}

_TYPO = {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " "}


def typography(s: str) -> str:
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"[ \t]+", " ", s).strip()


def html_lines(raw: str) -> list[str]:
    """Visible text of a Qualtrics question, one entry per non-empty line."""
    s = re.sub(r"<br\s*/?>|</p>|</div>|<p[ >]|<div[ >]", "\n", raw)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return [t for t in (typography(x) for x in s.split("\n")) if t]


# ---------------------------------------------------------------------------
# The .qsf
# ---------------------------------------------------------------------------


@cache
def qsf() -> dict[str, Any]:
    return dict(json.loads(QSF.read_text()))


@cache
def questions() -> dict[str, dict[str, Any]]:
    return {
        e["Payload"]["QuestionID"]: e["Payload"]
        for e in qsf()["SurveyElements"]
        if e["Element"] == "SQ"
    }


def element(kind: str) -> Any:
    hits = [e["Payload"] for e in qsf()["SurveyElements"] if e["Element"] == kind]
    assert len(hits) == 1, kind
    return hits[0]


@cache
def blocks() -> dict[str, list[dict[str, Any]]]:
    """Block description -> its non-timing questions in page order."""
    out = {}
    for b in element("BL").values():
        qs = [
            questions()[x["QuestionID"]]
            for x in b.get("BlockElements", [])
            if x["Type"] == "Question"
        ]
        out[b["Description"]] = [q for q in qs if q["QuestionType"] != "Timing"]
    return out


def randomised_blocks() -> list[str]:
    """The blocks the flow's first BlockRandomizer chooses among (one each)."""
    by_id = {b["ID"]: b["Description"] for b in element("BL").values()}
    rands = [f for f in element("FL")["Flow"] if f["Type"] == "BlockRandomizer"]
    assert rands[0]["SubSet"] == 1 and rands[0]["EvenPresentation"] is True
    return [by_id[f["ID"]] for f in rands[0]["Flow"]]


def split(q: dict[str, Any]) -> tuple[str, str, str]:
    """(introduction, message, question) of one experimental page."""
    lines = html_lines(q["QuestionText"])
    i = next(k for k, t in enumerate(lines) if t.endswith(INTRO_END))
    j = next(
        k for k, t in enumerate(lines) if t.startswith((PERCEPTION_START, UNDERSTANDING_START))
    )
    intro = "\n\n".join(lines[: i + 1])
    message = "\n\n".join(lines[i + 1 : j])
    return intro, message, " ".join(lines[j:])


def kind(q: dict[str, Any]) -> str:
    _, _, question = split(q)
    return "perception" if question.startswith(PERCEPTION_START) else "understanding"


def options(q: dict[str, Any]) -> list[tuple[int, str]]:
    """(code, label) in choice-id order; the code is the recode value where one is set."""
    recode = q.get("RecodeValues") or {}
    out = []
    for cid, c in sorted(q["Choices"].items(), key=lambda kv: int(kv[0])):
        label = " ".join(html_lines(c["Display"]))
        out.append((int(recode.get(cid, cid)), label))
    return out


def message_for(he: int, length: int) -> str:
    """The message as the paper's Design section describes it; checked against the .qsf."""
    first = HE if he else RTP
    if not length:
        return first
    return f'{first[:-1]}\n\n{VOLATILITY}"'


@cache
def design() -> dict[tuple[int, int, int], dict[str, Any]]:
    """Per arm: intro, message, the two questions in page order. Everything asserted."""
    assert sorted(randomised_blocks()) == sorted(BLOCKS)
    intros, out = set(), {}
    for name, (he, length, flip) in BLOCKS.items():
        qs = blocks()[name]
        assert len(qs) == 2, name
        order = [kind(q) for q in qs]
        assert order == (
            ["understanding", "perception"] if flip else ["perception", "understanding"]
        )
        msgs = set()
        for q in qs:
            intro, message, _ = split(q)
            intros.add(intro)
            msgs.add(message)
            assert q["Validation"]["Settings"]["ForceResponse"] == "ON"
        assert msgs == {message_for(he, length)}, (name, msgs)
        out[(he, length, flip)] = {"message": message_for(he, length), "pages": qs, "order": order}
    assert len(intros) == 1, intros
    return out


def intro() -> str:
    q = next(iter(design().values()))["pages"][0]
    return split(q)[0]


def check_paper() -> None:
    """The paper's Design section quotes the same introduction and messages."""
    paper = re.sub(r"\s+", " ", typography(PAPER_TXT.read_text()))
    assert re.sub(r"\s+", " ", intro()) in paper
    for text in (RTP, HE):
        assert text[1:-1] in paper, text
    assert VOLATILITY in paper


@cache
def question_wording() -> dict[str, tuple[str, list[tuple[int, str]]]]:
    """kind -> (question, options), asserted identical on all eight pages of each kind."""
    seen: dict[str, set[tuple[str, tuple[tuple[int, str], ...]]]] = {}
    for arm in design().values():
        for q in arm["pages"]:
            seen.setdefault(kind(q), set()).add((split(q)[2], tuple(options(q))))
    out = {}
    for k, s in seen.items():
        assert len(s) == 1, (k, s)
        question, opts = s.pop()
        out[k] = (question, list(opts))
    p_opts = out["perception"][1]
    assert [c for c, _ in p_opts] == list(range(1, 8))
    assert p_opts[0][1] == "Very low chance of coming out ahead"
    assert p_opts[6][1] == "Very high chance of coming out ahead"
    u_opts = out["understanding"][1]
    assert [c for c, _ in u_opts] == [1, 2, 3, 4]
    assert u_opts[3][1].startswith("For every £100 bet")  # codebook: 4 is correct
    return out


def shuffled(k: str) -> bool:
    """Were this kind's options shuffled per person, on every page?"""
    flags = {
        (q.get("Randomization") or {}).get("Type")
        for arm in design().values()
        for q in arm["pages"]
        if kind(q) == k
    }
    assert len(flags) == 1, (k, flags)
    return flags.pop() == "All"


def shown_top_down(k: str) -> list[str]:
    """The option labels in on-screen order (ChoiceOrder), checked identical on every page."""
    orders = set()
    for arm in design().values():
        for q in arm["pages"]:
            if kind(q) == k:
                labels = dict(options(q))
                recode = q.get("RecodeValues") or {}
                orders.add(tuple(labels[int(recode.get(str(c), c))] for c in q["ChoiceOrder"]))
    assert len(orders) == 1
    return list(orders.pop())


@cache
def cspg() -> dict[str, dict[int, str]]:
    """Consumption-screen column -> {recode value: label}, from the .qsf."""
    out = {}
    for q in questions().values():
        tag = q.get("DataExportTag")
        if tag in CSPG:
            out[tag] = dict(options(q))
    assert set(out) == set(CSPG)
    assert out["cs1"][0].startswith("I have NEVER gambled")
    assert out["cs1"][1] == "Monthly or less" and out["cs1"][5] == "6 or more times a week"
    return out


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


@cache
def deposit() -> pd.DataFrame:
    df = pd.read_csv(CSV)
    assert len(df) == N
    for c in ("he", "length", "flip"):
        assert set(df[c]) == {0, 1}, c
    assert set(df["perception"]) == set(range(1, 8))
    assert set(df["understanding"]) == {1, 2, 3, 4}
    # Consumption screen: codes are the .qsf's recode values; the skip leaves cs2/cs3 blank.
    for c, labels in cspg().items():
        assert set(df[c].dropna().astype(int)) <= set(labels), c
    never = df["cs1"] == 0
    assert df.loc[never, ["cs2", "cs3"]].isna().all().all()
    assert df.loc[~never, ["cs2", "cs3"]].notna().all().all()
    assert int(never.sum()) == 178  # the paper's exclusion count
    return df


def _clean(v: Any) -> Any:
    if not isinstance(v, str):
        return None
    v = v.replace("homemaker', 'retired", "homemaker, retired").strip()
    return None if v in NON_ANSWERS else v


def prep() -> pd.DataFrame:
    design()
    question_wording()
    check_paper()
    df = deposit()
    out = pd.DataFrame({ID_VAR: range(1, N + 1)})
    for c in ("he", "length", "flip", "perception", "understanding"):
        out[c] = df[c].astype(int).to_numpy()
    for key, col in PROLIFIC.items():
        if key == "age":
            out[col] = pd.array(df[col].tolist(), dtype="Int64")
        else:
            out[col] = [_clean(v) for v in df[col]]
    for c, labels in cspg().items():
        out[c] = [None if pd.isna(v) else labels[int(v)] for v in df[c]]
    return out


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------


def asked_first_clause(first: str) -> str:
    """Our one sentence for the question asked second: the first question, word-for-word."""
    question, opts = question_wording()[first]
    if first == "understanding":
        assert shuffled("understanding")
        listed = ", ".join(f'"{label}"' for _, label in opts)
        return (
            f'You had already been asked about this message: "{question}", with the options '
            f"{listed} (the options were shown in a random order)."
        )
    assert not shuffled("perception")
    top_down = shown_top_down("perception")
    return (
        f'You had already been asked about this message: "{question}", with options from '
        f'"{top_down[0]}" to "{top_down[-1]}".'
    )


def understanding_question() -> str:
    question, opts = question_wording()["understanding"]
    codes = "; ".join(f'{c} means "{label}"' for c, label in opts)
    return f"{question} (the options were shown in a random order) {codes}."


FORMAT = {0: "return_to_player", 1: "house_edge"}
VOL = {0: "absent", 1: "present"}
ORDER = {0: "perception_first", 1: "understanding_first"}
TASK = {"perception": 0, "understanding": 1}


def arms() -> list[dict[str, Any]]:
    out = []
    for num, ((he, length, flip), d) in enumerate(sorted(design().items())):
        first, second = d["order"]
        arm: dict[str, Any] = {
            "raw_values": {"he": he, "length": length, "flip": flip},
            "condition_num": num,
            "factors": {
                "message_format": FORMAT[he],
                "volatility_statement": VOL[length],
                "question_order": ORDER[flip],
            },
            # The arm's text is what the question asked SECOND sat under; the question asked
            # first overrides it with the message alone. This way round, the arm text itself
            # carries the order (QC rule 5 compares arm texts), and both strings are rendered.
            "text": f"{d['message']}\n\n{asked_first_clause(first)}",
            "items": {TASK[first]: {"condition_text": d["message"]}},
        }
        assert TASK[second] not in arm["items"]
        out.append(arm)
    return out


def outcomes() -> list[dict[str, Any]]:
    pq, popts = question_wording()["perception"]
    labels = dict(popts)
    return [
        {
            "var": "perception",
            "task_num": 0,
            "question": pq,
            "scale": {
                "min": 1,
                "max": 7,
                "min_label": labels[1],
                "max_label": labels[7],
                "mid_label": labels[4],
            },
        },
        {
            "var": "understanding",
            "task_num": 1,
            "question": understanding_question(),
            "scale": {"min": 1, "max": 4, "nominal": True},
        },
    ]


TITLE = (
    "Gambling product messages: an online casino game's 90% return-to-player or 10% house-edge "
    "message, with or without a volatility statement, then what UK online gamblers think it "
    "means and how it moves their perceived chances of coming out ahead (Prolific, UK, May 2020)"
)


def notes(n_rows: int) -> str:
    return f"""\
{PAPER}

GENERATED by scripts/gen_osf_nwxtq.py; every judgement is in its docstring.

Prolific, 30-31 May 2020, {N:,} UK adults whose Prolific profile says they play online
casino games. Between people, at random (one of eight .qsf blocks): the message in
return-to-player form ("This game has an average percentage payout of 90%.") or house-edge
form ("This game keeps 10% of all money bet on average."), with or without a volatility
statement below it, and the two questions in either order. All {N:,} are built; the authors
analyse the 2,025 who reported gambling in the past year.

WORDING: the fielded .qsf, word-for-word, typography normalised. The introduction is the same
on every page (shared context); the message is the arm's text.

OUTCOMES: perceived chances of coming out ahead, 1-7 (the .qsf's labels), and which of four
statements best describes what the message means (nominal; options shuffled per person and
not recorded, so listed in the .qsf's order with that said). The second is the paper's primary
outcome, built although it has a right answer: it measures whether people understand a
regulated message, not whether they read the screen.

QUESTION ORDER: the question asked second carries one sentence of ours after the message,
"You had already been asked about this message:" with the first question and its options
word-for-word. Rows: {n_rows:,}.

PERSONA: Prolific's records (age, sex, employment, student status, country of birth,
nationality, country of residence, first language, online gambling games played) and the
three Consumption Screen for Problem Gambling items, answers word-for-word, asked at the end.

LICENCE: none stated on the OSF node; built on rich's approval (16 Dec 2026).

Reproduced from the built rows: Table 1 (16 cells and Ns), the logistic and ordered-logit
models (odds ratios and AIC) and the in-text means; see tests/test_gen_osf_nwxtq.py."""


def recipe() -> dict[str, Any]:
    coded = pd.read_csv(DERIVED)  # consume --prep's output
    n_rows = int(coded[["perception", "understanding"]].notna().sum().sum())
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": EXPERIMENT,
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": ID_VAR,
        "notes": notes(n_rows),
        "condition": {
            "source_vars": ["he", "length", "flip"],
            "shared_context": intro(),
            "factors": ["message_format", "volatility_statement", "question_order"],
            "arms": arms(),
        },
        "outcomes": outcomes(),
        "response_recode": {k: k for k in range(1, 8)},
        "missing_codes": [],
        "persona_map": {
            **PROLIFIC,
            **{key: col for col, key in CSPG.items()},
        },
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def same_csv(wide: pd.DataFrame) -> bool:
    if not DERIVED.exists():
        return False
    on_disk = pd.read_csv(DERIVED)
    return bool(on_disk.equals(pd.read_csv(io.StringIO(wide.to_csv(index=False)))))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the deposit, write the coded file")
    ap.add_argument("--check", action="store_true", help="exit 1 if recipe or coded file differ")
    args = ap.parse_args()
    if args.prep:
        wide = prep()
        wide.to_csv(DERIVED, index=False)
        print(f"wrote {DERIVED.relative_to(REPO)} {wide.shape}")
        return 0
    text = render()
    if args.check:
        ok = RECIPE.exists() and RECIPE.read_text() == text
        ok_csv = same_csv(prep())
        print(f"recipe {'matches' if ok else 'DIFFERS'}; data {'matches' if ok_csv else 'DIFFERS'}")
        return 0 if ok and ok_csv else 1
    RECIPE.write_text(text)
    print(f"wrote {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
