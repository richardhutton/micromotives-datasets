#!/usr/bin/env python3
"""Write recipes/reshare_854812_player_{a,b}.yaml: a binary trust ("investment") game in an Exeter
lab where a breached contract is never enforced (None), enforced for one breaching pair drawn at
random (SeqServe), or enforced for the breaching pair whose Player A has the highest label
(PreOrder). First paid round only.

    uv run python scripts/gen_reshare_854812.py --prep    # check the files, write the coded CSVs
    uv run python scripts/gen_reshare_854812.py           # write the recipes
    uv run python scripts/gen_reshare_854812.py --check   # exit 1 if a recipe differs

UK Data Service ReShare 854812, doi 10.5255/UKDA-SN-854812, "Preordered Service in Contract
Enforcement, 2016" (Fonseca MA, Auerbach J, University of Exeter). Licence CC BY 4.0, open access
(ReShare page, read 28 Dec 2026). Paper (the answer key): Auerbach JU, Fonseca MA (2020),
"Preordered service in contract enforcement", Games and Economic Behavior 122: 130-149, doi
10.1016/j.geb.2020.04.007 (author copy, indifferenz.github.io/m.a.fonseca/auerbach_fonseca_2020.pdf).

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/reshare_854812/, gitignored; Replication_Materials.zip unpacked to x/)
  experimental_instructions_{none,seqserve,preorder}.pdf  the printed instructions, one per
        treatment, each ending in a four-question quiz. THE AUTHORITY ON THE RULES TEXT. Read with
        `pdftotext` and every paragraph asserted present, in order, in its own file.
  "experimental screenshots.pdf"  12 z-Tree screenshots (images; the captions are text):
        C1 the Player A decision, C2 the Player B decision "if one", C3 Player B "if none", each
        captioned "This screen is the same in all treatments", and C4-C12 the end-of-round
        feedback screens. THE AUTHORITY ON THE SCREEN TEXT, transcribed by eye at 300 dpi.
  data.xlsx  5,760 rows = 288 people x 20 paid rounds (`period`), 18 economies of 16
        (`sessioncode`; the paper's 10 sessions, eight of them running two economies), 6 per
        treatment. metadata.xlsx: "treatment ... = 4 if PreOrder; = 5 if None; = 6 if SeqServe"
        (asserted), `player` 1 = role A, 2 = role B, `senddecision` A's choice (1 Enter), and
        `returndecision` "1 if B player honored contract; 0 if not; -1 if no decision to make".
        Each pair (`group` within economy and round) is one A row and one B row carrying the
        same `labela`, `senddecision` and `returndecision` (asserted), so a B row's `labela` is
        the label of the Player A that B was paired with.

ROUNDS: FIRST PAID ROUND ONLY (ruled 28 Dec 2026; CONVENTIONS, "Repeated games"). Every later
  round's decision was made after the end-of-round feedback screens of the rounds before it (C4-
  C12: "Summary Information for All Pairs", the number of Player Bs in the economy that chose
  Keep and, outside None, the number of pairs selected; then the pair's own labels, choices,
  selection and payoffs). Those are reconstructable for the paid rounds from the deposit, but
  every round, the first included, also followed the two PRACTICE rounds, whose matching,
  choices and feedback are not in the deposit at all. So no round's full history can be stated.
  Round 1 is the only round whose unrecorded history is the practice rounds and nothing else,
  and the row can say that truthfully without stating it: "After reading these instructions,
  you played the practice rounds." Rounds 2-20 would either omit up to 19 rounds of feedback
  the person had just read (a condition asserting a fresh start that never happened) or state
  some of it and still omit the practice rounds. Not built; `period` is in
  considered_and_rejected.

ROLES. Both decisions are the person's own, so both are built, one recipe each.
  player_a: all 144 Player As, Stay (1) or Enter (2) (`senddecision` 0/1).
  player_b: the Player Bs whose partner chose Enter in round 1 (103 of 144); a B whose partner
    chose Stay made no decision (screen C3, "You do not have a decision to make") and has no
    row (`returndecision` -1, asserted iff `senddecision` 0). Keep (1) or Send (2)
    (`returndecision` 0/1). B's condition holds what C2 showed B: the partner's label and
    "Player A has chosen Enter."

ARMS. treatment (3) x Player A label (8) = 24 per recipe. The label is a per-row fill on both
  screens (A: "Your label is A3."; B: "...the Player A whose label is A3.") and matters to the
  game in PreOrder, where the breaching pair with the highest label is the one enforced. It is
  the person's own label for A and the partner's for B, never a sequence position.
  Treatment is assigned by economy (session), as the paper says; the label within an economy
  (each of A1-A8 once per economy and round, asserted; constant per person, asserted).

WHAT EACH ROW SAYS
  shared_context, word-for-word from the instructions (identical in all three files, asserted):
    the heading "Instructions" and every paragraph up to "If Player A chooses Enter, then
    Player B must make a decision: Send or Keep." Italics dropped; the stacked fraction in
    SeqServe's example is written "1/2" (typography).
  Each arm:
    1. The treatment's remaining rules, word-for-word, to "This is the end of the round. Your
       payments do not carry over to the next round."
    2. OURS, narrating what the person did: "After reading these instructions, you played the
       practice rounds. Then the paid rounds began, and the screen showed:" (no round number).
    3. The decision screen (C1 / C2) word-for-word, less its header "Round 1 of 20" (a row
       cannot cite its own position; CONVENTIONS, "Sequence signposting"). A: "Your label is
       A<k>." B: "In this round you are paired with the Player A whose label is A<k>." and
       "Player A has chosen Enter." The screen's "Please make your decision and press OK." and
       "Your decision" with its two radio buttons, in screen order, are the outcome.
  LEFT OUT: each file's flow chart (its words, "Begin Experiment", "Start New Round", "Player A
    Chooses", the payoff boxes, "Does the random draw pick your pair?" / "Does your pair have
    the highest label?", "Final Round?", "Compensation and End of Experiment", restate the
    paragraphs as a diagram); the quiz (questions about hypothetical pairs, answered and checked
    by the experimenter before the start, paper s.4.1.2; questions, not stimulus); the "OK"
    button; the practice rounds and the screen announcing the paid part (wording not deposited).

PERSONA. gender ("Female"/"Male" as recorded), age, year_of_study (`year`: First..Fourth),
  field_of_study (`major`, the person's own free-text answer, whitespace trimmed, else as
  typed). `comments` (free text after the session) is not persona. All Exeter undergraduates
  (paper s.4.1.2). `labelb` is not shown to anyone: "We did not assign labels to Player Bs"
  (paper s.4.1.1); the instructions give Bs none.

INDEPENDENT REFERENCE (tests/test_gen_reshare_854812.py). The paper reports round-1 caseload
  (Player Bs choosing Keep, per economy): 3.33 in SeqServe and 2.17 in PreOrder (s.4.3.1);
  over all 20 rounds "just over 32" and "just over 57". The built B rows give 20/6 and 13/6;
  the raw data's all-round counts are recomputed too. The paper's other first-round figures
  (compliance, investment by treatment) are in figures without printed values.
"""

from __future__ import annotations

import argparse
import re
import subprocess
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "reshare_854812"
RAW = REPO / "data" / "raw" / STUDY_ID
MATERIALS = RAW / "x" / "Replication Materials"
DATA = MATERIALS / "data.xlsx"
METADATA = MATERIALS / "metadata.xlsx"
RECIPES = REPO / "recipes"
ROLES = ("player_a", "player_b")
PEOPLE = 288
ECONOMIES = 18
ROUNDS = 20
A_ROWS = 144
B_ROWS = 103  # Player Bs whose partner chose Enter in round 1 (asserted).

LICENCE = (
    "Creative Commons: Attribution 4.0 International (CC BY 4.0); open access (UK Data Service "
    "ReShare 854812, doi 10.5255/UKDA-SN-854812, read 28 Dec 2026)."
)
PAPER = (
    'Auerbach JU, Fonseca MA (2020), "Preordered service in contract enforcement", Games and '
    "Economic Behavior 122: 130-149, doi:10.1016/j.geb.2020.04.007. Data and materials: UK Data "
    'Service ReShare 854812, "Preordered Service in Contract Enforcement, 2016".'
)

# metadata.xlsx's treatment code -> (name, instructions file). Order = condition_num order.
TREATMENT = {
    5: ("None", "experimental_instructions_none.pdf"),
    6: ("SeqServe", "experimental_instructions_seqserve.pdf"),
    4: ("PreOrder", "experimental_instructions_preorder.pdf"),
}
TREATMENT_META = "Treatment identifier. = 4 if PreOrder; = 5 if None; = 6 if SeqServe"
LABELS = range(1, 9)

HEADING = "Instructions"
SHARED = [
    "Welcome to our experiment. Please do not talk to other participants in the room. If you "
    "have any questions, please raise your hand and we will take your question in private. These "
    "instructions explain how the experiment works. Please read them carefully. Your "
    "compensation will depend on your decisions, as well as the decisions of other people in the "
    "room.",
    "The payments in the experiment are in Experimental Currency Units (ECU): 1 ECU is worth £2. "
    "There are 22 rounds, 2 for practice and 20 for compensation. After the last round, the "
    "computer will pick 3 rounds at random. We will convert your payments in those rounds into "
    "pounds and pay you in cash. You will also receive £3 for participating in this experiment.",
    "There are two types of players: 8 Player As and 8 Player Bs. You will be informed about your "
    "type once the experiment starts and retain it for the entire experiment. Every Player A will "
    "be given a label: A1, A2, A3, A4, A5, A6, A7, and A8. Player As will be informed about their "
    "label once the experiment starts and retain it for the entire experiment.",
    "At the start of each round, the computer will randomly match one Player A to one Player B.",
    "Player B is told the label of the Player A he or she is paired with in that round.",
    "Player A must then make a decision: Stay or Enter.",
    "If Player A chooses Stay, then both Player A and Player B get 1 ECU and the round ends.",
    "If Player A chooses Enter, then Player B must make a decision: Send or Keep.",
]
END = "This is the end of the round. Your payments do not carry over to the next round."
SEND_ENDS = (
    "If Player B chooses Send, then both Player A and Player B get 2 ECU and the round ends."
)
KEEP_LIST = (
    "If Player B chooses Keep, then that pair is put on a list of all pairs whose Player B chose "
    "Keep."
)
NOT_SELECTED = "For all pairs Not selected, Player A gets 0 ECU and Player B gets 4 ECU."
SELECTED = "For the Selected pair, Player A gets 2 ECU and Player B gets 1.8 ECU."
RULES = {
    "None": [
        "If Player B chooses Send, then both Player A and Player B get 2 ECU.",
        "If Player B chooses Keep, then Player A gets 0 ECU and Player B gets 4 ECU.",
        END,
    ],
    "SeqServe": [
        SEND_ENDS,
        KEEP_LIST,
        "The computer will select 1 pair from the list at random. Each pair on the list has an "
        "equal chance of being selected by the computer.",
        "For example, if there are 2 pairs on the list, then each of those 2 pairs is selected "
        "with probability 1/2.",
        NOT_SELECTED,
        SELECTED,
        END,
    ],
    "PreOrder": [
        SEND_ENDS,
        KEEP_LIST,
        "The computer will select 1 pair from the list. It will sort all pairs on the list based "
        "on the label assigned to Player A and select the pair that has the Player A with the "
        "highest label.",
        "For example, if there are two pairs on the list and the Player As in these pairs have "
        "labels A3 and A6, then the computer selects the pair whose Player A has the label A6.",
        NOT_SELECTED,
        SELECTED,
        END,
    ],
}
# The stacked fraction prints as "12" in pdftotext; the row writes "1/2" (typography).
FRACTION = ("1/2", "12")

# OURS (recorded in the notes): narrating what the person did between the instructions and
# the first paid decision screen.
NARRATION = (
    "After reading these instructions, you played the practice rounds. Then the paid rounds "
    "began, and the screen showed:"
)
# The screens (screenshots C1, C2), word-for-word, transcribed by eye; header left out.
A_SCREEN = "Your label is A{k}."
B_SCREEN = [
    "In this round you are paired with the Player A whose label is A{k}.",
    "Player A has chosen Enter.",
]
PROMPT = "Please make your decision and press OK.\nYour decision"
OPTIONS = {"player_a": ("Stay", "Enter"), "player_b": ("Keep", "Send")}
# Screenshot captions, asserted in the PDF's text layer: the screens are the same in every arm.
CAPTIONS = [
    "Figure C1: Player A decision. This screen is the same in all treatments.",
    "Figure C2: Player B decision, if one. This screen is the same in all treatments.",
    "Figure C3: Player B decision, if none. This screen is the same in all treatments.",
]


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------


def _squash(s: str) -> str:
    return re.sub(r"\s+", "", s)


@cache
def pdf_text(name: str) -> str:
    out = subprocess.run(
        ["pdftotext", str(MATERIALS / name), "-"], capture_output=True, text=True, check=True
    )
    return out.stdout


def check_instrument() -> None:
    """Every paragraph, in order and contiguous, in its own treatment's instructions file."""
    for name, file in TREATMENT.values():
        paras = [HEADING, *SHARED, *RULES[name]]
        want = _squash(" ".join(paras).replace(*FRACTION))
        got = _squash(pdf_text(file))
        assert got.startswith(want), (name, "instructions differ")
        # Nothing in this file between the rules and the flow chart's first box.
        rest = got[len(want) :]
        assert re.match(r"(\d)?BeginExperiment", rest), (name, rest[:60])
    assert "1/2" not in _squash(" ".join(RULES["None"] + RULES["PreOrder"]))
    shots = pdf_text("experimental screenshots.pdf")
    for caption in CAPTIONS:
        assert caption in shots, caption


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


@cache
def deposit() -> pd.DataFrame:
    return pd.read_excel(DATA)


def check_deposit(d: pd.DataFrame) -> None:
    meta = pd.read_excel(METADATA)
    desc = dict(zip(meta.iloc[:, 0], meta.iloc[:, 1], strict=True))
    assert desc["treatment"] == TREATMENT_META, desc["treatment"]
    named = {int(c): n for c, n in re.findall(r"= (\d) if (\w+)", desc["treatment"])}
    assert named == {code: name for code, (name, _) in TREATMENT.items()}, named
    assert desc["returndecision"].startswith("1 if B player honored contract; 0 if not; -1")
    assert desc["senddecision"] == "1 if A player sent; 0 if did not send."
    assert desc["player"] == "Role identifier =1 if role A, =2 if role B"
    assert len(d) == PEOPLE * ROUNDS and d["sessioncode"].nunique() == ECONOMIES
    assert set(d["period"]) == set(range(1, ROUNDS + 1))
    assert (d.groupby("sessioncode")["treatment"].nunique() == 1).all()
    assert d.groupby("treatment")["sessioncode"].nunique().to_dict() == {4: 6, 5: 6, 6: 6}
    person = d.groupby(["sessioncode", "subject"])
    assert person.ngroups == PEOPLE
    for col in ("player", "gender", "age", "year", "major"):
        assert (person[col].nunique(dropna=False) == 1).all(), col
    pair = d.groupby(["sessioncode", "period", "group"])
    assert (pair["player"].apply(lambda s: sorted(s) == [1, 2])).all()
    for col in ("labela", "senddecision", "returndecision"):
        assert (pair[col].nunique() == 1).all(), col
    a = d[d["player"] == 1]
    assert (a.groupby(["sessioncode", "subject"])["labela"].nunique() == 1).all()
    labels = a.groupby(["sessioncode", "period"])["labela"].apply(sorted)
    assert (labels.apply(lambda s: s == list(LABELS))).all()
    assert ((d["returndecision"] == -1) == (d["senddecision"] == 0)).all()
    assert set(d["senddecision"]) == {0, 1} and set(d["returndecision"]) == {-1, 0, 1}
    assert d[["gender", "age", "year", "major"]].notna().all().all()


def prep(role: str) -> pd.DataFrame:
    check_instrument()
    d = deposit()
    check_deposit(d)
    r1 = d[d["period"] == 1]
    if role == "player_a":
        rows = r1[r1["player"] == 1]
        decision = rows["senddecision"]
        assert len(rows) == A_ROWS
    else:
        rows = r1[(r1["player"] == 2) & (r1["senddecision"] == 1)]
        decision = rows["returndecision"]
        assert len(rows) == B_ROWS and set(decision) <= {0, 1}
    out = pd.DataFrame(
        {
            "pid": rows["sessioncode"].astype(str) + "_" + rows["subject"].astype(int).astype(str),
            "economy": rows["sessioncode"].astype(str).values,
            "treatment": rows["treatment"].astype(int).values,
            "label": rows["labela"].astype(int).values,
            "decision": decision.astype(int).values,
            "gender": rows["gender"].astype(str).values,
            "age": rows["age"].astype(int).values,
            "year_of_study": rows["year"].astype(str).values,
            "field_of_study": rows["major"].astype(str).str.strip().values,
        }
    )
    assert out["pid"].is_unique
    return out.sort_values(["treatment", "economy", "label"]).reset_index(drop=True)


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------

TITLES = {
    "player_a": "Enforcing contracts: Player A chooses Stay (1 ECU each) or Enter, trusting Player "
    "B to Send (2 ECU each) rather than Keep (0 and 4), when a Keep is never enforced, enforced "
    "for one pair drawn at random, or enforced for the pair with the highest Player A label "
    "(Exeter lab, first paid round)",
    "player_b": "Enforcing contracts: Player B, told Player A has chosen Enter, chooses Send (2 ECU "
    "each) or Keep (0 and 4), when a Keep is never enforced, enforced for one pair drawn at "
    "random, or enforced for the pair with the highest Player A label (Exeter lab, first paid "
    "round)",
}


def shared_context() -> str:
    return "\n\n".join([HEADING, *SHARED])


def arm_text(role: str, name: str, k: int) -> str:
    screen = [A_SCREEN.format(k=k)] if role == "player_a" else [s.format(k=k) for s in B_SCREEN]
    return "\n\n".join([*RULES[name], NARRATION, "\n".join(screen)])


def question(role: str) -> str:
    first, second = OPTIONS[role]
    return f"{PROMPT}\n(1) {first}\n(2) {second}"


def notes(role: str) -> str:
    who = (
        "all 144 Player As (6 economies of 8 per treatment), Stay or Enter"
        if role == "player_a"
        else f"the {B_ROWS} Player Bs whose partner chose Enter (the other 41 had no decision to "
        "make), Keep or Send"
    )
    return (
        f"{PAPER}\n\nGENERATED by scripts/gen_reshare_854812.py; every judgement is in its "
        "docstring.\n\n"
        f"University of Exeter FEELE lab, Oct-Nov 2016, 288 undergraduates in 18 economies of 8 "
        "Player As and 8 Player Bs, 6 economies per treatment (assigned by session). This recipe: "
        f"{who}, in the FIRST PAID ROUND only. Every round followed two practice rounds whose "
        "matching, choices and feedback are not in the deposit, and every later round followed "
        "feedback screens on the rounds before it; no later round's history can be stated in "
        "full, so rounds 2-20 are not built.\n\n"
        "TEXT. The rules are word-for-word from the treatment's instructions "
        "(experimental_instructions_none.pdf, experimental_instructions_seqserve.pdf, "
        "experimental_instructions_preorder.pdf; italics dropped, the stacked fraction written "
        "'1/2'); the screen lines word-for-word from the screenshots in experimental "
        "screenshots.pdf (Figures C1 and C2, images, the same in all treatments), less the header "
        "'Round 1 of 20'. Added words, ours: '" + NARRATION + "' Left out: the flow chart "
        "(restates the rules), the quiz (questions, answered before the start), the OK button, "
        "the practice rounds and the screen announcing the paid part (not deposited).\n\n"
        "ARMS. Treatment (None: no enforcement; SeqServe: one breaching pair drawn at random; "
        "PreOrder: the breaching pair with the highest Player A label) x the Player A label "
        "on the screen (A's own, or B's partner's), A1-A8.\n\n"
        "PERSONA. gender, age, year_of_study, field_of_study (free text as typed)."
    )


def recipe(role: str) -> dict[str, Any]:
    arms = []
    for t, (code, (name, _)) in enumerate(TREATMENT.items()):
        for k in LABELS:
            arms.append(
                {
                    "raw_values": {"treatment": code, "label": k},
                    "condition_num": t * len(LABELS) + (k - 1),
                    "factors": {"treatment": name, "player_a_label": f"A{k}"},
                    "text": arm_text(role, name, k),
                }
            )
    return {
        "study_id": STUDY_ID,
        "experiment": role,
        "source": "reshare",
        "title": TITLES[role],
        "data_file": f"{STUDY_ID}_{role}.csv",
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes(role),
        "condition": {
            "source_vars": ["treatment", "label"],
            "factors": ["treatment", "player_a_label"],
            "considered_and_rejected": {
                "period": "The paid round. Only round 1 is built: every round followed two "
                "practice rounds that are not in the deposit, and later rounds followed feedback "
                "on earlier ones, so no later round's history can be stated in full.",
                "economy": "The session (economy of 16) that assigned the treatment. It is the "
                "unit of assignment, not a second manipulation; kept in the data for splits.",
                "labelb": "A label in the data file for Player Bs, never shown: Player Bs had no "
                "labels (instructions; paper s.4.1.1).",
            },
            "shared_context": shared_context(),
            "arms": arms,
        },
        "outcomes": [
            {
                "var": "decision",
                "task_num": 0,
                "question": question(role),
                "scale": {"min": 1, "max": 2, "nominal": True},
            }
        ],
        # A: senddecision 1 = Enter; B: returndecision 1 = honoured (Send). Codes follow the
        # screen's order: A Stay, Enter; B Keep, Send.
        "response_recode": {0: 1, 1: 2},
        "missing_codes": [],
        "persona_map": {
            "gender": "gender",
            "age": "age",
            "year_of_study": "year_of_study",
            "field_of_study": "field_of_study",
        },
    }


def recipe_path(role: str) -> Path:
    return RECIPES / f"{STUDY_ID}_{role}.yaml"


def render(role: str) -> str:
    return yaml.safe_dump(recipe(role), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        for role in ROLES:
            data = prep(role)
            path = RAW / f"{STUDY_ID}_{role}.csv"
            data.to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)} ({len(data)} rows)")
        return 0
    check_instrument()
    bad = 0
    for role in ROLES:
        text, path = render(role), recipe_path(role)
        if args.check:
            same = path.exists() and path.read_text() == text
            print(("matches " if same else "DIFFERS ") + path.name)
            bad += not same
        else:
            path.write_text(text)
            print(f"wrote {path.relative_to(REPO)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
