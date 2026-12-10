#!/usr/bin/env python3
"""Write recipes/researchbox3933_*.yaml: algorithmic vs human evaluation of applications (3).

ResearchBox 3933 ("Consumer preference for algorithmic vs. human evaluation",
https://researchbox.org/3933), read from its Zenodo copy (record 22805238,
ResearchBox_3933.zip, zipped 17 Sep 2026, 67 files). CC BY 4.0 ("All content posted to
ResearchBox is under a CC By 4.0 License", the box page; the Zenodo record says the same).
The paper is not in the box and was not read; the answer key is the authors' own R scripts,
re-run on the deposit in base R (readxl only; dplyr's filters transcribed line for line) and
compared with the built rows. Prolific samples (Prolific ids and Prolific's demographic
export codes, CONSENT_REVOKED and DATA_EXPIRED, in the data), January 2025 to January 2026
(StartDate). Pounds or dollars never appear; credit scores, credit cards, personal loans and
banks are general, so nothing in the built wording needs US-specific knowledge.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

THE DESIGN. People imagine applying for something (a credit card, a personal loan) with a
weak or a strong case, and learn that the applications are judged by employees or by an
algorithm. The paper's claim is that people with a weak case prefer human evaluators,
because they want flexibility. The box holds thirteen studies (Studies 1, 2A, 2B, 3-7 and
Appendices B-F2), each with a data file, a codebook, mostly an R script and a materials PDF.
Only four ship a .qsf: 2A, 2B, 5 and 7.

NOT "VELVET". The screening note on this box describes a members-only online dating
community called Velvet. That text exists in three of the .qsf files (2A, 5, 7) as QID101
and its neighbours, a question that no block reached by the survey flow contains (asserted:
`Survey` collects only questions in flow-reached blocks, and no reached text mentions
Velvet). It was never shown to anyone in these studies, and nothing here is built from it.

WHAT IS BUILT. Three studies, each from its .qsf read through the survey flow:
- study2a (Study 2A, likelihood_masked.xlsx): a credit card. 2 x 2 between people:
  a weak or strong case (block "manipulation", Advanced randomisation, one of two shown,
  recorded in manipulation_DO) and PN Financial relying on employees or on algorithms
  (block "agent", the same, agent_DO). Outcome: how likely to apply to PN Financial, 0-10.
- study2b (Study 2B, belief_masked.xlsx): a personal loan. Everyone was first asked who they
  think evaluates loan applications at a bank (A human, An algorithm / AI); then a weak or
  strong case (Block 1, RandomWithOnlyX 1, recorded in Block1_DO) with "Would you apply for a
  loan in this situation?" (Definitely not to Definitely yes, 1-5). The evaluator is not
  manipulated here; the authors cross strength with the measured belief. The belief
  question is always first (fixed flow) and is narrated as asked, never as answered
  (CONVENTIONS, "Narrating what the respondent did"); its answer is not in the row.
- study5 (Study 5, mechanism_masked.xlsx): a personal loan, weak or strong case (block
  "manipulation", recorded in manipulation_DO), then Bank A (human employees) against Bank B
  (a computer algorithm), the same for everyone, and "Which bank would you be more likely to
  apply to in this situation?" (0 Definitely Bank A to 10 Definitely Bank B, on the same
  screen). Then ten "How much ... do you prefer in the evaluation process?" questions (a
  Static loop, Randomization All, each its own page) and four Rosenberg self-esteem items (a
  second loop, also random). The loops' order was randomised and not recorded, so no row
  narrates another (CONVENTIONS); each row carries the scenario and its own question.
  The loop columns are tied to their loop items by text, not position: each codebook
  description is the item's question word-for-word plus the scale, ignoring spaces (the
  codebook writes "subjectivity(discretion)" and "objectivity(impersonal criteria)").

NOT BUILT, each with its reason:
- study7 (Study 7, Hybrid_masked.xlsx; employees, algorithms, or algorithms with a human
  appeal): the .qsf's likelihood question has seven points, recoded 0-6 (answers
  1-5, 12, 13). The deposit's 607 answers are 0-4 and one 8; nobody in any of six cells
  chose 5 or 6. The data cannot be tied to the scale in the .qsf, so where a given answer
  sits on what respondents saw (4 of 4, or 4 of 6) is unprovable. Skipped rather than guessed.
- Studies 1, 3, 4, 6 and Appendices B, C, D, E, F1, F2: no .qsf. Their materials are PDFs
  of screenshots (pdftotext finds only page headings and bracketed arm labels; the words
  are in the pictures). Studies 3 and 4 ran in the authors' own web app (a fruit-finding
  game, a university choice), Study 1 is an Upwork field study of job postings with no
  respondents at all. Wording would have to be transcribed from screenshots of whole
  surveys, the one step nothing downstream could check; left for a separate decision.
- Not outcomes: the comprehension check "What are you applying for?" (tou1_1, tou1_2; the
  answer is in the scenario, CONVENTIONS "Attention and recall checks are not outcomes")
  and 2A's manipulation check "How strong do you think your case is when applying for a
  credit card?" (mc), whose answer the condition states ("Therefore, you believe you have a
  relatively weak case."). 2B's belief question precedes the stimulus, so it has no
  condition of its own here; it is narrated in the rows instead.
- Dropped as survey mechanics: the Prolific id screen, the Welcome screen ("You will be
  asked questions about the instructions ... you will NOT be able to receive
  compensation"), the failed-check message and the timers.

THE WORDING. Every condition is the .qsf's words from flow-reached blocks, screen by screen
in flow order: 2A and 5 the intro screen, the strength screen, the evaluator screen; 2B the
narrated belief question, then the scenario. Screens are separated by a blank line, a
screen's own line breaks (<br>, </div>) kept as line breaks, HTML and emphasis dropped,
typography normalised. Study 5's "You learn that:" list has no punctuation between its two
lines ("A uses human employees ... B uses a computer algorithm ..."), which is why line
breaks are kept: joined with a space the two would read as one clause. Questions are the
.qsf's question text on one line; 2B's scenario and its question share one screen, split
at the closing "Would you apply for a loan in this situation?" (asserted). Bipolar scale
labels are the .qsf's own two poles, codes from its RecodeValues (0-10, asserted). Added
words (ours), 2B only: 'You were asked "...", with the options "A human" and "An algorithm
/ AI".'

THE ASSIGNMENT. The _DO columns record which of a block's alternatives was displayed:
"low|Q142" (the strength screen and its timer) or "low" where the block has no timer. Arms
are coded from them as the R scripts do (an exact string match; anything else is no arm).

EXCLUSIONS. The authors' own filters, in each script's order: duplicated masked IP (every
copy dropped, n() == 1), the preview channel, no strength (or evaluator) displayed,
unfinished, and (2A, 5) failing the comprehension check twice (tou1_2 not blank and not 3,
as pre-registered); 2B also drops duplicated masked Prolific ids. Kept: 2A 1,187 of 1,240;
2B 400 of 402; 5 326 of 346 (asserted). Only finished responses remain, and every DV was
ForceResponse except 2B's (none blank there).

PERSONA. Age and sex or gender, from Prolific's demographic export merged into the data by
the authors (no .qsf asks them): 2A "Sex" (Female, Male), 5 "Gender" (Male, Female), 2B
"Gender" (Prolific's own labels, word-for-word, e.g. "Woman (including Trans Female/Trans
Woman)"; the authors' Gender_clean recode is not used). Each field is named as the
deposit's column is. Non-answers left blank: CONSENT_REVOKED, DATA_EXPIRED, "Prefer not to
say", "Rather not say". Age outside 18-100 or not a number is left blank. Jev was not run
(paid calls need rich's yes); the assignment columns and persona columns are named in each
codebook.

    uv run python scripts/gen_researchbox3933.py --prep   # code the data
    uv run python scripts/gen_researchbox3933.py          # write the recipes
    uv run python scripts/gen_researchbox3933.py --check  # exit 1 if any recipe differs
"""

from __future__ import annotations

import argparse
import html
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "researchbox3933"
RAW = REPO / "data" / "raw" / STUDY_ID
MATERIALS = RAW / "Materials"
DATA = RAW / "Data"
CODEBOOK = RAW / "Codebook"
RECIPES = REPO / "recipes"
LICENCE = (
    'CC BY 4.0, stated on the box page https://researchbox.org/3933 ("All content posted '
    'to ResearchBox is under a CC By 4.0 License") and on its Zenodo copy, record 22805238. '
    "Read 10 Dec 2026."
)
BOX = (
    'ResearchBox 3933, "Consumer preference for algorithmic vs. human evaluation" '
    "(https://researchbox.org/3933), read from its Zenodo copy (record 22805238)."
)

QSF = {
    "study2a": "2a credit_card_apply_likelihood.qsf",
    "study2b": "2b applicant_strength_-_correlational.qsf",
    "study5": "s5 strength-all_mediators.qsf",
}
XLSX = {
    "study2a": "likelihood_masked.xlsx",
    "study2b": "belief_masked.xlsx",
    "study5": "mechanism_masked.xlsx",
}
N_DEPOSIT = {"study2a": 1240, "study2b": 402, "study5": 346}
N_KEPT = {"study2a": 1187, "study2b": 400, "study5": 326}

# ---------------------------------------------------------------------------
# Text
# ---------------------------------------------------------------------------

_TYPO = {"\xa0": " ", "​": "", "’": "'", "‘": "'", "“": '"', "”": '"'}


def lines(raw: str) -> list[str]:
    """HTML to its lines of plain text: <br> and block ends break lines. Typography only."""
    s = (raw or "").replace("\n", " ")
    s = re.sub(r"<br\s*/?>|</p>|</div>", "\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    out = [re.sub(r"[ \t]+", " ", x).strip() for x in s.split("\n")]
    return [x for x in out if x]


def screen(raw: str) -> str:
    return "\n".join(lines(raw))


def one_line(raw: str) -> str:
    return " ".join(lines(raw))


# ---------------------------------------------------------------------------
# The questionnaires
# ---------------------------------------------------------------------------


class Survey:
    """A .qsf, holding only the questions in blocks its survey flow reaches."""

    def __init__(self, tag: str) -> None:
        els = json.loads((MATERIALS / QSF[tag]).read_text())["SurveyElements"]
        by_qid = {e["PrimaryAttribute"]: e["Payload"] for e in els if e["Element"] == "SQ"}
        blocks: dict[str, dict[str, Any]] = {}
        for e in els:
            if e["Element"] == "BL":
                p = e["Payload"]
                for b in p.values() if isinstance(p, dict) else p:
                    blocks[b["ID"]] = b
        self.by_qid: dict[str, dict[str, Any]] = by_qid
        flow = next(e for e in els if e["Element"] == "FL")["Payload"]
        self.block_order: list[dict[str, Any]] = []

        def walk(n: dict[str, Any]) -> None:
            if n.get("Type") in ("Block", "Standard"):
                self.block_order.append(blocks[n["ID"]])
            for c in n.get("Flow", []):
                walk(c)

        walk(flow)
        self.qs: dict[str, dict[str, Any]] = {}
        for b in self.block_order:
            for x in b.get("BlockElements", []):
                if x["Type"] == "Question":
                    q = by_qid[x["QuestionID"]]
                    tag_ = q["DataExportTag"]
                    if tag_ in self.qs:  # Study 5 tags both Welcome and self-esteem "Q1"
                        assert tag_ == "Q1", tag_  # the latter is read by its block
                        continue
                    self.qs[tag_] = q
        shown = json.dumps([q["QuestionText"] for q in self.qs.values()])
        assert "Velvet" not in shown and "<img" not in shown, tag

    def block(self, description: str) -> dict[str, Any]:
        (b,) = [b for b in self.block_order if b.get("Description") == description]
        return b

    def subset(self, description: str) -> list[str]:
        """Export tags of a block's alternatives, of which exactly one is displayed."""
        b = self.block(description)
        opts = b["Options"]
        if opts["RandomizeQuestions"] == "Advanced":
            adv = opts["Randomization"]["Advanced"]
            assert adv["TotalRandSubset"] == 1 and opts["Randomization"]["EvenPresentation"]
            qids = adv["RandomSubSet"]
        else:
            assert opts["RandomizeQuestions"] == "RandomWithOnlyX", opts
            assert str(opts["Randomization"]["Advanced"]["TotalRandSubset"]) == "1"
            qids = [x["QuestionID"] for x in b["BlockElements"] if x["Type"] == "Question"]
        return [next(t for t, q in self.qs.items() if q["QuestionID"] == i) for i in qids]

    def only(self, description: str) -> dict[str, Any]:
        """The one question in a block."""
        (qid,) = [
            x["QuestionID"]
            for x in self.block(description)["BlockElements"]
            if x["Type"] == "Question"
        ]
        return self.by_qid[qid]

    def text(self, tag: str) -> str:
        return screen(self.qs[tag]["QuestionText"])


def bipolar(sv: Survey, tag: str | dict[str, Any]) -> tuple[str, tuple[int, int, str, str]]:
    """A one-row bipolar matrix: its question and (0, 10, left pole, right pole)."""
    q = sv.qs[tag] if isinstance(tag, str) else tag
    assert q["QuestionType"] == "Matrix" and q["Selector"] == "Bipolar", q["QuestionID"]
    assert q["Validation"]["Settings"]["ForceResponse"] == "ON", q["QuestionID"]
    rec = q["RecodeValues"]
    codes = [int(rec[str(k)]) for k in q["AnswerOrder"]]
    assert codes == list(range(11)), (q["QuestionID"], codes)
    (left, right) = one_line(q["Choices"]["1"]["Display"]).split(":")
    return one_line(q["QuestionText"]), (0, 10, left.strip(), right.strip())


def mc_scale(sv: Survey, tag: str) -> tuple[int, int, str, str, str]:
    """(1, n, first label, last label, middle label); n odd, every choice labelled."""
    q = sv.qs[tag]
    assert q["QuestionType"] == "MC" and not q.get("RecodeValues"), tag
    order = [str(k) for k in q["ChoiceOrder"]]
    assert [int(k) for k in order] == list(range(1, len(order) + 1)), tag
    labels = [one_line(q["Choices"][k]["Display"]) for k in order]
    assert len(labels) % 2 == 1, labels
    return 1, len(order), labels[0], labels[-1], labels[len(labels) // 2]


def loop_items(sv: Survey, description: str) -> list[list[str]]:
    b = sv.block(description)
    st = b["Options"]["LoopingOptions"]["Static"]
    assert b["Options"]["Looping"] == "Static"
    assert b["Options"]["LoopingOptions"]["Randomization"] == "All"
    return [[st[k][f] for f in sorted(st[k], key=int)] for k in sorted(st, key=int)]


# ---------------------------------------------------------------------------
# The experiments
# ---------------------------------------------------------------------------


@dataclass
class Arm:
    code: int
    factors: dict[str, str]
    do: dict[str, str]  # _DO column -> the value it holds for this arm
    text: str


@dataclass
class Outcome:
    var: str  # the coded file's column
    column: str  # the deposit's column
    question: str
    scale: tuple[int, int, str, str] | tuple[int, int, str, str, str]


@dataclass
class Experiment:
    name: str
    title: str
    factors: list[str]
    arms: list[Arm]
    outcomes: list[Outcome]
    notes: str
    persona: dict[str, str]  # persona field -> deposit column


def study2a() -> Experiment:
    sv = Survey("study2a")
    assert sv.subset("manipulation") == ["low", "high"]
    assert sv.subset("agent") == ["human", "AI"]
    intro = sv.text("intro")
    arms = []
    for strength, code0 in (("low", 0), ("high", 2)):
        for j, (ev, name) in enumerate((("human", "employees"), ("AI", "algorithms"))):
            arms.append(
                Arm(
                    code0 + j + 1,
                    {"case": "weak" if strength == "low" else "strong", "evaluator": name},
                    {"manipulation_DO": f"{strength}|Q142", "agent_DO": f"{ev}|Q143"},
                    "\n\n".join([intro, sv.text(strength), sv.text(ev)]),
                )
            )
    q, sc = bipolar(sv, "Likelihood")
    return Experiment(
        name="study2a",
        title="Applying for a credit card with a weak or strong case, to a company that relies "
        "on employees or on algorithms to evaluate applications: how likely to apply? "
        "(Study 2A)",
        factors=["case", "evaluator"],
        arms=arms,
        outcomes=[Outcome("likelihood", "Likelihood_1", q, sc)],
        notes=(
            "Study 2A (pre-registered, AsPredicted #210077; fielded January 2025), 1,187 "
            "people kept of the deposit's 1,240 by the authors' own filters (likelihood.R). "
            "2 x 2 between people: a weak or strong case (one of two screens, recorded in "
            "manipulation_DO) and PN Financial relying on employees or on algorithms (one of "
            "two screens, agent_DO). 0 = not likely at all to 10 = very likely, as answered. "
            "Not built: the comprehension check and the manipulation check 'How strong do "
            "you think your case is when applying for a credit card?', which the condition "
            "answers."
        ),
        persona={"age": "Age", "sex": "Sex"},
    )


B_QUESTION = "Would you apply for a loan in this situation?"


def asked(sv: Survey, tag: str) -> str:
    q = sv.qs[tag]
    opts = [one_line(q["Choices"][str(k)]["Display"]) for k in q["ChoiceOrder"]]
    listed = ", ".join(f'"{o}"' for o in opts[:-1]) + f' and "{opts[-1]}"'
    return f'You were asked "{one_line(q["QuestionText"])}", with the options {listed}.'


def study2b() -> Experiment:
    sv = Survey("study2b")
    assert [b.get("Description") for b in sv.block_order] == ["Default Question Block", "Block 1"]
    assert sv.subset("Block 1") == ["high", "low"]
    belief = asked(sv, "belief")
    arms, scales = [], set()
    for code, tag in ((1, "low"), (2, "high")):
        ls = lines(sv.qs[tag]["QuestionText"])
        assert ls[-1] == B_QUESTION and len(ls) == 2, ls
        scales.add(mc_scale(sv, tag))
        arms.append(
            Arm(
                code,
                {"case": "weak" if tag == "low" else "strong"},
                {"Block1_DO": tag},
                f"{belief}\n\n{ls[0]}",
            )
        )
    (sc,) = scales
    return Experiment(
        name="study2b",
        title="Applying for a personal loan with a weak or strong credit score and income, "
        "after being asked who evaluates loan applications: would you apply? (Study 2B)",
        factors=["case"],
        arms=arms,
        outcomes=[Outcome("apply", "", B_QUESTION, sc)],
        notes=(
            "Study 2B (fielded July 2025; the box files AsPredicted #238273 under 'Other' for "
            "it), 400 people kept of the deposit's 402 by the authors' filters (belief.R). "
            "Everyone was first asked who they think evaluates personal-loan applications at "
            "a bank (fixed first, narrated as asked; the answer is not in the row). Between "
            "people: a weak or strong credit score and income (one of two questions, "
            "Block1_DO). 1 = Definitely not, 3 = Might or might not, 5 = Definitely yes (2 "
            "Probably not, 4 Probably yes), as answered. Added words "
            '(ours): \'You were asked "...", with the options "A human" and "An algorithm '
            "/ AI\".'"
        ),
        persona={"age": "Age", "gender": "Gender"},
    )


S5_MED_SUFFIX = " (0 = not at all, 10 = very much)"
S5_SE_SUFFIX = " (0 = strongly disagree, 10 = strongly agree)"


def codebook(tag: str) -> dict[str, str]:
    book = pd.read_csv(CODEBOOK / f"{XLSX[tag]}___CODEBOOK.csv")
    return {
        v: re.sub(r"\s+", " ", str(d)).strip()
        for v, d in zip(book["varname"], book["description"], strict=True)
    }


def _bare(s: str) -> str:
    """Text without spaces: the codebook writes "subjectivity(discretion)" where the loop
    has "subjectivity (discretion)"; every word must still match."""
    return re.sub(r"\s+", "", s)


def study5() -> Experiment:
    sv = Survey("study5")
    assert sv.subset("manipulation") == ["low", "high"]
    assert sv.block("agent")["Options"]["RandomizeQuestions"] == "false"
    intro, bank = sv.text("intro"), sv.text("human")
    arms = [
        Arm(
            i + 1,
            {"case": "weak" if s == "low" else "strong"},
            {"manipulation_DO": s},
            "\n\n".join([intro, sv.text(s), bank]),
        )
        for i, s in enumerate(["low", "high"])
    ]
    book = codebook("study5")
    q, sc = bipolar(sv, "Likelihood")
    assert book["Likelihood_1"].startswith(q), book["Likelihood_1"]
    outcomes = [Outcome("bank", "Likelihood_1", q, sc)]
    med_raw = sv.qs["med"]["QuestionText"]
    _, med_sc = bipolar(sv, "med")
    for f1, f2 in loop_items(sv, "med"):
        text = one_line(med_raw.replace("${lm://Field/1}", f1).replace("${lm://Field/2}", f2))
        (col,) = [v for v, d in book.items() if _bare(d) == _bare(text + S5_MED_SUFFIX)]
        outcomes.append(Outcome(col, col, text, med_sc))
    se_q = sv.only("self esteem")
    se_raw = se_q["QuestionText"]
    _, se_sc = bipolar(sv, se_q)
    for (item,) in loop_items(sv, "self esteem"):
        text = one_line(se_raw.replace("${lm://Field/1}", item))
        (col,) = [v for v, d in book.items() if _bare(d) == _bare(item + S5_SE_SUFFIX)]
        outcomes.append(Outcome(col, col, text, se_sc))
    assert len(outcomes) == 15
    return Experiment(
        name="study5",
        title="With a weak or strong case for a personal loan, choosing between a bank whose "
        "loans are decided by human employees and one that uses a computer algorithm, and "
        "what you want from the evaluation (Study 5)",
        factors=["case"],
        arms=arms,
        outcomes=outcomes,
        notes=(
            "Study 5 (pre-registered, AsPredicted #269475; fielded January 2026), 326 people "
            "kept of the deposit's 346 by the authors' filters (mechanism.R). Between people: "
            "a weak or strong case (one of two screens, manipulation_DO). Everyone then read "
            "that Bank A uses human employees and Bank B a computer algorithm (fixed, not "
            "counterbalanced) and chose between them, 0 = Definitely Bank A to 10 = Definitely "
            "Bank B. Then ten 'How much ... do you prefer in the evaluation process?' "
            "questions (0 = not at all to 10 = very much) and four self-esteem statements "
            "(0 = Strongly disagree to 10 = Strongly agree; two are reverse-worded, kept as "
            "answered), each list in a random order the deposit does not record, one per "
            "page, so no row mentions another. Loop columns tied to items by the codebook's "
            "word-for-word question text."
        ),
        persona={"age": "Age", "gender": "Gender"},
    )


def experiments() -> list[Experiment]:
    return [study2a(), study2b(), study5()]


# ---------------------------------------------------------------------------
# Coded data
# ---------------------------------------------------------------------------

AGE_RANGE = (18, 100)
NON_ANSWERS = {"CONSENT_REVOKED", "DATA_EXPIRED", "Prefer not to say", "Rather not say"}


def data_file(tag: str) -> str:
    return f"{STUDY_ID}_{tag}.csv"


def read_deposit(tag: str) -> pd.DataFrame:
    """The deposit's file as it is, with each person's row number (1-based) as `row`."""
    df = pd.read_excel(DATA / XLSX[tag])
    assert len(df) == N_DEPOSIT[tag], (tag, len(df))
    df.insert(0, "row", range(1, len(df) + 1))
    return df


def _unique(df: pd.DataFrame, col: str) -> pd.DataFrame:
    """dplyr's group_by(col) %>% filter(n() == 1): every copy of a repeated value goes,
    blanks counting as one value."""
    key = df[col].fillna("__NA__")
    return df[key.map(key.value_counts()) == 1]


def kept(tag: str) -> pd.DataFrame:
    """The authors' filters, in each R script's own order."""
    df = read_deposit(tag)
    preview = df["DistributionChannel"] != "preview"
    if tag == "study2a":  # likelihood.R
        df = _unique(df, "masked_ip")
        df = df[df["DistributionChannel"] != "preview"]
        df = df[df["manipulation_DO"].isin(["low|Q142", "high|Q142"])]
        df = df[df["agent_DO"].isin(["human|Q143", "AI|Q143"])]
        df = df[df["Finished"] == 1]
        df = df[df["tou1_2"].isna() | (df["tou1_2"] == 3)]
    elif tag == "study2b":  # belief.R
        df = _unique(df, "masked_IPAddress")
        df = _unique(df, "masked_id")
        df = df[df["DistributionChannel"] != "preview"]
        df = df[df["Block1_DO"].isin(["low", "high"])]
        df = df[df["Finished"] == 1]
    else:  # mechanism.R: preview first, then duplicated IPs
        df = df[preview]
        df = _unique(df, "masked_ip")
        df = df[df["manipulation_DO"].isin(["low", "high"])]
        df = df[df["Finished"] == 1]
        df = df[df["tou1_2"].isna() | (df["tou1_2"] == 3)]
    df = df.reset_index(drop=True)
    assert len(df) == N_KEPT[tag], (tag, len(df))
    return df


def _label(v: Any) -> str | None:
    if pd.isna(v):
        return None
    s = str(v).strip()
    return None if s in NON_ANSWERS or not s else s


def prep(tag: str) -> pd.DataFrame:
    """One coded row per kept person: arm, answers, persona."""
    (e,) = [x for x in experiments() if x.name == tag]
    df = kept(tag)
    out = pd.DataFrame({"pid": [f"{tag}_{r}" for r in df["row"]]})
    arm = pd.Series(pd.NA, index=df.index, dtype="Int64")
    for a in e.arms:
        hit = pd.Series(True, index=df.index)
        for do_col, val in a.do.items():
            hit &= df[do_col] == val
        assert not (hit & arm.notna()).any()
        arm[hit] = a.code
    assert arm.notna().all(), tag
    out["arm"] = arm.values
    for o in e.outcomes:
        if tag == "study2b":  # one of two columns, by arm (the R script's coalesce)
            both = df[["high", "low"]].notna().sum(axis=1)
            assert (both <= 1).all()
            col = df["high"].where(df["Block1_DO"] == "high", df["low"])
            assert col.notna().all()  # no blank answer among those kept
        else:
            col = df[o.column]
        lo, hi = o.scale[0], o.scale[1]
        assert col.dropna().between(lo, hi).all() and (col.dropna() % 1 == 0).all(), o.var
        out[o.var] = col.astype("Int64").values
    for field_, column in e.persona.items():
        if field_ == "age":
            age = pd.to_numeric(df[column], errors="coerce")
            out["age"] = age.where(age.between(*AGE_RANGE)).astype("Int64").values
        else:
            out[field_] = [_label(v) for v in df[column]]
    return out


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------


def _scale(sc: tuple[int, int, str, str] | tuple[int, int, str, str, str]) -> dict[str, Any]:
    out: dict[str, Any] = {"min": sc[0], "max": sc[1], "min_label": sc[2], "max_label": sc[3]}
    if len(sc) == 5:
        out["mid_label"] = sc[4]
    return out


def recipe(e: Experiment) -> dict[str, Any]:
    arms = [
        {
            "raw_values": {"arm": a.code},
            "condition_num": i,
            "factors": a.factors,
            "text": a.text,
        }
        for i, a in enumerate(e.arms)
    ]
    outcomes = [
        {"var": o.var, "task_num": t, "question": o.question, "scale": _scale(o.scale)}
        for t, o in enumerate(e.outcomes)
    ]
    lo = min(o.scale[0] for o in e.outcomes)
    hi = max(o.scale[1] for o in e.outcomes)
    fields = ", ".join(e.persona)
    notes = (
        f"{BOX}\n\nGENERATED by scripts/gen_researchbox3933.py; every judgement is in its "
        f"docstring. {e.notes}\n\nWording from {QSF[e.name]}, read through the survey flow "
        "(an unused 'Velvet' dating-community question in the file was never shown and is not "
        "used). Screens in flow order, separated by a blank line; HTML dropped, typography "
        "normalised. Assignment from the _DO columns, as the R script codes it. Persona: "
        f"{fields}, from Prolific's export merged by the authors (non-answers and "
        "CONSENT_REVOKED/DATA_EXPIRED left blank; age outside 18-100 left blank)."
    )
    return {
        "study_id": STUDY_ID,
        "source": "researchbox",
        "experiment": e.name,
        "title": e.title,
        "data_file": data_file(e.name),
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {"source_vars": ["arm"], "factors": e.factors, "arms": arms},
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(lo, hi + 1)},
        "missing_codes": [],
        "persona_map": {f: f for f in e.persona},
    }


def recipe_path(e: Experiment) -> Path:
    return RECIPES / f"{STUDY_ID}_{e.name}.yaml"


def render(e: Experiment) -> str:
    return yaml.safe_dump(recipe(e), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if any recipe differs")
    args = ap.parse_args()
    if args.prep:
        for tag in QSF:
            path = RAW / data_file(tag)
            prep(tag).to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)}")
        return 0
    bad = 0
    for e in experiments():
        path, text = recipe_path(e), render(e)
        if args.check:
            same = path.exists() and path.read_text() == text
            bad += not same
            print(("matches " if same else "DIFFERS ") + path.name)
        else:
            path.write_text(text)
            print(f"wrote {path.relative_to(REPO)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
