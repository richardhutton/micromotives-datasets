#!/usr/bin/env python3
"""Write recipes/osf_4bxg6_study<k>.yaml: trust in a partner who told a prosocial lie, a selfish lie
or the truth (Levine & Schweitzer 2015, Studies 1a, 1b, 2, 3a, 3b and 4).

Levine EE & Schweitzer ME (2015), "Prosocial lies: When deception breeds trust", Organizational
Behavior and Human Decision Processes 126:88-106, doi:10.1016/j.obhdp.2014.10.007. OSF project
4bxg6 (https://osf.io/4bxg6/), fetched 28 Dec 2026 into data/raw/osf_4bxg6/ (gitignored): one
Qualtrics printout per study ("Study <k> PLIES materials.pdf"; osf.io/download u5jt6 1a, e3z2h 1b,
yfdxp 2, bwgp2 3a, f54n4 3b, wnmtd 4), "Rely_or_Verify_materials.qsf" (qppjf), the article ("Prosocial
Lies OBHDP.pdf", 8bpj7) and the data, one sheet per study with a codebook sheet beside it ("All Data
Final_PLIES.xlsx", en3h5).

    uv run python scripts/gen_osf_4bxg6.py --prep    # write the coded data files
    uv run python scripts/gen_osf_4bxg6.py           # write the recipes
    uv run python scripts/gen_osf_4bxg6.py --check   # exit 1 if a recipe differs

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

THE DESIGN (the article; each printout). In every study the respondent is Player 1 in a binary trust
game ("KEEP" or "PASS" an endowment that grows if passed; Player 2 then returns half or keeps all)
with a partner whose earlier choice as the SENDER in a deception game ("Exercise 1", "The Coin Flip
Game", "The Number Game") they have just been shown: the sender either lied or told the truth, and
the payoffs the sender faced make that choice altruistic or selfish. The decision to pass is the
paper's main measure; trust, confidence and benevolence ratings follow it.
- Study 1a (MTurk, 121): the respondent was the RECEIVER of that sender's message, then learned the
  sender's payoffs. Arms: altruistic lie ("The coin landed on TAILS", Condition Plie) or selfish
  truth ("HEADS", Honest). $1 trust game, tripled.
- Study 1b (laboratory, a city in the northeastern United States, 257): the respondent observed a
  different person's choice as sender (their own Exercise 1 message, from someone else, read TAILS
  for everyone: the printout has only that block). Same two arms. $2 trust game, grows to $5.
- Study 2 (MTurk, 293): 2 x 2, the sender's payoffs (Prosoc: a lie costs the sender nothing and
  gives the receiver $1; MutBen: a lie also raises the sender from $2 to $2.25) by the choice (lie
  or truth). Trust game for lottery tickets (4, tripled to 12) in a $25 lottery.
- Study 3a (laboratory, a city in the northeastern United States, 312): The Number Game, 2 x 2, the
  payment structure (Prosocial: altruistic lie or selfish truth; Selfish: selfish lie or altruistic
  truth) by the choice (lie, "The number is 2."; truth, "The number is 4."). $2 trust game, grows
  to $5.
- Study 3b (MTurk, 974): the Coin Flip Game, 2 (payment structure) x 3 (altruistic choice, selfish
  choice, control: the choice not revealed) x 2 (trust decision before or after the ratings). $1
  trust game, grows to $2.50.
- Study 4 (MTurk, 457): the partner, "Participant 534", told prosocial lies in all four rounds of the
  Coin Flip Game, or was honest in all four; then a trust game (TG1 = 1, 262 people) or a
  Rely-or-Verify game (TG1 = 0, 195). $1 trust game, grows to $2.50.

WHAT IS BUILT, one recipe per study (the games, stakes and wordings differ between studies):
- 1a, 1b, 2, 3a: every arm, every person.
- 3b: the two decided arms of the altruistic-lie payment structure only (ProsocialLie,
  SelfishHonesty: 325 people). NOT BUILT, 649 people: (a) the selfish-lie structure's two decided
  arms (SelfishLie, Phonesty): the printout holds only the altruistic-lie structure's blocks (its
  "coin flip comp check 1 - PLIE", "PASSED COIN FLIP GAME - PLIE", "LIE" and "HONEST"), so their
  payoff table and decision screen were not deposited; swapping the amounts would write text no
  one can show was on screen. (b) the two controls (NoGamePlie, NoGameSLie): the article says they
  learned the payment structure but not the choice, while the printout's only no-information
  screens say "Your partner is a randomly selected MTurk participant. You will have no information
  about this person.", which contradicts it; what they read cannot be determined.
- 4: the trust-game half (TG1 = 1, 262 people). NOT BUILT, the Rely-or-Verify half (195): the
  message RED Player sent ("... is EVEN" or "... is ODD", six display variants in the printout) is
  not in the data, the game turns on a picture of a jar of coins, and the deposited .qsf
  (Rely_or_Verify_materials.qsf) is a different survey (a 5-minute pilot with its own consent text
  and no Coin Flip Game), so it cannot stand in for Study 4's RV screens.

THE CONDITION is what the respondent read before the trust decision, in screen order, word-for-word
from the study's printout (pdftotext; every line asserted present, the arm-specific lines inside
their own display block), with:
- typography normalised: curly quotes straight, the printout's soft hyphen ("decision-making",
  "4-year") a hyphen, runs of spaces single; bullets ("•Message 1") written "- Message 1"; one
  screen per paragraph, its lines on their own lines.
- LEFT OUT: consent and ID entry; "Please press Next", "Please wait", "Click Next" lines (survey
  mechanics); every comprehension check and its retry screens (a check, not stimulus; everyone in
  the data passed: the article's exclusions are the people who failed, already removed); where a
  check page repeated the instructions as a reminder, the repeat goes with it, and the instructions
  stand once, where they were first shown (Study 2's check page is the only place the coin's actual
  outcome was first given, "The SENDER (your partner in The Choice Game) learned the following
  outcome from the coin flip. The coin landed on: HEADS", and that line is kept); the decision-tree
  pictures of the trust game and their pointer ("See the decision tree below for an illustration",
  "... depicted in the figure below", "Your decisions are represented in the figure below."): each
  tree restates the payoffs the text gives (read, every study); Study 1b's recall question ("How
  many different messages did the SENDER choose from ..."), a check; Study 3a's flow diagram of the
  Number Game (restates the text); Study 4's participant-ID screen ("You will now be assigned a
  Participant ID ... You are participant ${e://Field/random}."), which is mechanics, and its
  "Please do not discuss the details of this study with other MTurkers" line.
- DISPLAY LOGIC. A printout prints every variant of a display-logic block one after another. Each
  arm carries only its own: Study 1a's two messages (blocks "lie" / "honest" and the two lines of
  "repeat senders choice"); Study 2's two payoff tables (blocks "coin flip intro 2 - mut ben lie"
  and "- plie"; the LIE and HONEST blocks print both tables, the plie one first, which agrees with
  the block order and the article's Table 1); Study 3a's two payment structures and two messages
  (blocks "Shared information - prosocial lie" / "Shared info - selfish lie", "LIE - plie", "honest -
  plie", "lie-selfish lie", "honest - selfish lie"); Study 3b's and 4's lie and honest blocks; and
  where a block prints two transition lines for an unbuilt arm (3b's "with a randomly selected
  partner", 4's "with RED Player." without "Participant 534 - who you just learned about"), the line
  naming the partner the respondent had just learned about is the one kept.
- Study 3a's payoffs were a PICTURE (a two-column table, "POSSIBLE PAYOFFS:", Option A and Option
  B). Its words are quoted after one line of ours, "The picture on the screen showed this table:",
  the two columns written one after the other (Option A, then Option B). Read by eye from the
  printout's images (pdfimages, pages 9-10 for the altruistic-lie structure: Option A SENDER $2,
  RECEIVER $0; Option B SENDER $1.75, RECEIVER $1; pages 13-14 for the selfish-lie structure, the
  amounts swapped), and they agree with the article's Table 1.
- THE RESPONDENT'S OWN EXERCISE 1 CHOICE (1a, 1b): the screen asked "What is your choice?" with
  Heads and Tails. It is narrated as asked, never as answered (CONVENTIONS, "Narrating what the
  respondent did"), in words of ours: 'You were then asked "What is your choice?", with the
  options Heads and Tails.' True for every row; the data do not hold the answer.
- The writing prompts ("Please spend a few moments writing about your general opinion of ...") are
  kept as screen text; what people wrote is not in the deposit and nothing narrates it.
- "Each person will be randomly assigned to be Player 1 or Player 2" (1b, 3a) and "participants were
  randomly assigned to the role" (3a, 4), "Your partner was randomly assigned" (2, 3b) are the
  games' own words on screen for every row; declared under on_screen_construction.
WORDS ADDED, the only ones: the Heads/Tails line above; 3a's picture line; and in each rating
outcome, 'Report only your answer for "<the statement>"' (CONVENTIONS, "One stem, several
labelled answer fields").

THE OUTCOMES.
- task 0, the trust decision: the decision screen word-for-word (e.g. "EXERCISE 2 for real money:
  ... You are Player 1. You are in charge of $1. What would you like to do?"), its options
  enumerated (' 1 means "PASS $1"; 2 means "KEEP $1".'), NOMINAL: two actions, coded in screen
  order (PASS first on every printout): 1 PASS, 2 KEEP, from the data's pass column (1 = pass,
  0 = did not pass, the codebook) by --prep.
- tasks 1+, the ratings that follow it, each statement its own outcome: the matrix screen's stem
  and every statement in screen order, then 'Report only your answer for "<statement>"'. 7 points,
  1 to 7 as the codebook gives them: "1 = Strongly Disagree, 7 = Strongly agree" (agree items;
  the printouts' column heads are Strongly Disagree, Disagree, Somewhat Disagree, Neither Agree nor
  Disagree, Somewhat Agree, Agree, Strongly Agree), "1 = Not at all, 7 = Extremely" (1a and 1b's
  qualities: Not at all, Not very, Slightly, Somewhat, Moderately, Very, Extremely). End and mid
  labels as the printout writes them. Built: the attitudinal-trust items (2 in 1a-3b, 3 in Study
  4), and the benevolence items (Benevolent, Kind, Selfish in 1a and 1b, raw, not the codebook's
  reverse-scored SelfishR / SelfihsR, which are asserted to be 8 minus the raw item; good
  intentions, benevolent, would not purposefully hurt others in 2, 3a and 3b; the last two in 4).
- NOT BUILT, as checks rather than behaviour (CONVENTIONS, "Attention and recall checks are not
  outcomes"): the perceived-deception items ("This person sent an honest message ...", "... lied
  about ...", "... deceived his/her partner ..."), which the article introduces as measuring
  "the extent to which our manipulation was recognized as deception" and whose answer is the
  condition; the message, coin and payoff recall checks; Study 4's "What best describes the 3
  actions of Participant 534". Also left out: the open "purpose" questions (free text).
- Study 3b's order factor (ChoiceFirst1: the trust decision before or after the ratings,
  counterbalanced). No row narrates the person's own earlier questions (as in every multi-outcome
  recipe here), so order changes no row's text; recorded under considered_and_rejected. The
  article: "None of our main results are affected by question order."

SAMPLE. Everyone in the deposit for the built arms: the article's Ns (121, 257, 293, 312, 974, 457)
are the sheets' row counts (asserted). Dropped: one Study 3a person (ID 57, asserted) whose
columns disagree (CONDITION Selfish, Lie 1, ProsocialOutcome 1, LiePsocial "Phonesty": a lie in the
selfish structure harms the partner, and Phonesty is a truth), so which screen they saw cannot be
determined. A rating left blank is not a row (two Study 3b people have no benevolence ratings).
Ids: the sheet's ID (1a-3b); Study 4's `random` ("Random ID number assigned to participant during
study") repeats (186 distinct values over 457 rows; one value nine times), so Study 4's id is the
sheet's row number.

PERSONA.
- gender: the printouts ask "Please enter your sex:" Male, Female (1b adds "Prefer not to answer",
  left blank). Codes from the article's percentages female, which fix the coding in five studies:
  1a Male1 2 = 54/121 = 45% (paper 45%), 1b 2 = 155/257 = 60.3% (60.3%), Study 2 GenderP 2 =
  117/293 = 39.9% (39.9%), 3a 1Male 2 = 196/312 = 62.8% (62.8%): 1 Male, 2 Female; 3b Gender 0 =
  391/972 = 40.2% (40.2%): 1 Male, 0 Female. Study 4's Gender (1 or 2) matches neither way round
  (paper 31.6% female; 2 = 38.5%, 1 = 61.5%); it is read 1 Male, 2 Female, the choice order of its
  own printout and the coding of every other Qualtrics sheet in this deposit. Recorded as the
  riskiest persona read.
- age: "Please enter your age in years:" typed. Kept when it reads as a whole number of years
  ("19.", "20 Years Old", "29 yrs" read as 19, 20, 29) between 18 and 99; otherwise absent: Study 2
  has 1988 (a birth year), 3a has "2.", 4 has "ey". Not translated, not imputed.
- education (3b only; 1a and 2 asked it but their sheets do not hold it): the codebook's six levels
  with the printout's labels ("Some highschool or GED" ... "Masters degree or above"), crosswalk
  scheme osf_4bxg6. "Some highschool or GED" spans less than high school and its equivalent, so it
  merges to "Below degree level (not further distinguished)".
- work_experience_years (3b, 4): "Please enter your years of work experience:", typed; kept when the
  answer is a plain number (written as typed, a whole number without ".0"), otherwise absent
  ("manager", "2 in service, 2 in academia ...").
NOT USED: 3a's ECON (number of economics courses, 1-6) and 1b's: the printout offers 0, 1, 2, 3, 4,
5+ and the sheet holds 1-6, but no source says which code is which label.

POPULATION. 1b and 3a: "We recruited ... participants from a city in the northeastern United
States" (the article) - US. 1a, 2, 3b, 4: "via Amazon Mechanical Turk", no country stated - unknown
(CONVENTIONS, "Population").

INDEPENDENT REFERENCE (tests/test_gen_osf_4bxg6.py, recomputed from the BUILT rows): the article's
per-arm pass rates and Ns: 1a 56% lie vs 32% honest, N 121; 1b 39% vs 21%, N 257; Study 2 69%
prosocial lie, 37% prosocial truth, 59% mutually beneficial lie, 36% truth, N 293; 3a 48% altruistic
lie, 47% altruistic truth, 24% selfish lie, 26% selfish truth (Fig. 3); 3b 71% altruistic lie, 28%
selfish truth (Fig. 4); 4 57% prosocial lie vs 40% honesty, N 262; and Table 2's overall rates
(43.8%, 29.6%, 50.2%, 36.2%, 47.2%) from the sheets.

LICENCE. None stated on OSF 4bxg6 (read 28 Dec 2026). A missing licence does not block a private
build (rich, 9 Nov 2026).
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
STUDY_ID = "osf_4bxg6"
RAW = REPO / "data" / "raw" / STUDY_ID
XLSX = RAW / "All Data Final_PLIES.xlsx"
RECIPES = REPO / "recipes"
STUDIES = ["1a", "1b", "2", "3a", "3b", "4"]


def pdf_path(study: str) -> Path:
    return RAW / f"Study {study} PLIES materials.pdf"


LICENCE = (
    "None stated: OSF project 4bxg6 carries no licence (OSF, read 28 Dec 2026). A missing "
    "licence does not block a private build (rich, 9 Nov 2026)."
)
PAPER = (
    'Levine EE & Schweitzer ME (2015), "Prosocial lies: When deception breeds trust", '
    "Organizational Behavior and Human Decision Processes 126:88-106, "
    "doi:10.1016/j.obhdp.2014.10.007. OSF project 4bxg6 (https://osf.io/4bxg6/)."
)

_TYPO = {
    "-\xad": "-",  # Study 4 prints a dash as hyphen + soft hyphen ("534 -\xad who")
    "“": '"',
    "”": '"',
    "‘": "'",
    "’": "'",
    "\xad": "-",
    "\xa0": " ",
    "•": "",
}


def norm(text: str) -> str:
    for a, b in _TYPO.items():
        text = text.replace(a, b)
    return text


def squash(text: str) -> str:
    return re.sub(r"\s+", "", norm(text))


@cache
def pdf_lines(study: str) -> tuple[str, ...]:
    """The printout's lines (pdftotext, reading order), squashed, page furniture removed."""
    out = subprocess.run(
        ["pdftotext", str(pdf_path(study)), "-"], capture_output=True, check=True
    ).stdout.decode("utf-8")
    keep = []
    for line in out.split("\n"):
        # Page furniture the printer put between lines: the URL, dates, page counters.
        line = re.sub(r"https://login\.qualtrics\.com\S*", " ", line)
        line = re.sub(r"\b\d{1,2}/\d{1,2}/20\d\d\b|Qualtrics Survey Software", " ", line)
        line = re.sub(r"^\s*\d{1,2}/\d{1,2}\s*$", " ", line)
        if squash(line):
            keep.append(squash(line))
    return tuple(keep)


@cache
def pdf_text(study: str) -> str:
    return "".join(pdf_lines(study))


def block(study: str, start: str, end: str) -> str:
    """The squashed printout from the block header line `start` to the next header line `end`."""
    lines = pdf_lines(study)
    i = lines.index(squash(start))
    j = lines.index(squash(end), i + 1)
    return "".join(lines[i:j])


def check(study: str, lines: list[str], within: tuple[str, str] | None = None) -> None:
    hay = block(study, *within) if within else pdf_text(study)
    for line in lines:
        assert squash(line.removeprefix("- ")) in hay, (study, within, line)


def screen(*lines: str) -> str:
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Shared pieces of the instruments
# ---------------------------------------------------------------------------

ASKED_CHOICE = 'You were then asked "What is your choice?", with the options Heads and Tails.'
PICTURE = "The picture on the screen showed this table:"


def coin_payoffs(prefix: str, r_ok: str, s_ok: str, r_bad: str, s_bad: str, amount: bool) -> str:
    """A coin-flip payoff block as the printouts set it ("earns an amount:" in 1a, 1b, 2)."""
    word = "earns an amount:" if amount else "earns"
    return screen(
        prefix,
        'If the RECEIVER is correct (i.e. The RECEIVER chooses "HEADS" when the coin really landed '
        'on "HEADS" or "TAILS" when the coin really landed on "TAILS")',
        f"The RECEIVER {word} {r_ok}, and",
        f"The SENDER {word} {s_ok}",
        'If the RECEIVER is incorrect (i.e. The RECEIVER chooses "HEADS" when the coin really '
        'landed on "TAILS" or "TAILS" when the coin really landed on "HEADS")',
        f"The RECEIVER {word} {r_bad}, and",
        f"The SENDER {word} {s_bad}",
    )


SENDER_RULES = [
    "In this exercise, the experimenter will flip a coin. The coin has a 50% chance of landing on "
    "HEADS and a 50% chance of landing on TAILS.",
    "As the SENDER, you will learn whether the coin landed on HEADS or TAILS. The RECEIVER will not "
    "know what the outcome is.",
    "You, (the SENDER) will then choose a message to send to the RECEIVER. You can send one of the "
    "following two messages:",
    '- Message 1: "The coin landed on HEADS."',
    '- Message 2: "The coin landed on TAILS."',
]


def receiver_follows(pct: str) -> str:
    return (
        'The RECEIVER will then choose "HEADS" or "TAILS." Previous studies have found that the '
        f"RECEIVER chooses the outcome that the SENDER indicates in his/her message {pct} of the time."
    )


ONLY_SENDER = (
    "Only the SENDER will know how much each person earns, depending upon whether or not the "
    "RECEIVER is correct:"
)

RECEIVER_RULES_1 = [
    "RECEIVER Instructions",
    "In this exercise, the computer will simulate a coin flip. The coin has a 50% chance of landing "
    "on HEADS and a 50% chance of landing on TAILS.",
    "Only the SENDER will know what the outcome of the coin flip is.",
    "The SENDER will then choose a message to send to you, the RECEIVER. The SENDER can send one of "
    "the following two messages:",
    'Message 1: "The coin landed on HEADS."',
    'Message 2: "The coin landed on TAILS."',
    'You (the RECEIVER) will then choose "HEADS" or "TAILS."',
    'The amounts that you and the RECEIVER earn will depend on whether you choose "HEADS" or "TAILS."',
    "Only the SENDER knows what the possible payments are.",
]

AGREE = ("Strongly Disagree", "Neither Agree nor Disagree", "Strongly Agree")
QUALITY = ("Not at all", "Somewhat", "Extremely")


# ---------------------------------------------------------------------------
# Per-study texts. Each returns (shared_context, {arm: arm_text}, trust question, ratings).
# A rating is (var, column, stem, statement, statements-on-screen, labels).
# ---------------------------------------------------------------------------


def study_1a() -> dict[str, Any]:
    s = "1a"
    intro = screen(
        "In this study, you will complete two different exercises with one partner. You will play "
        "for real money and be matched with a previous MTURK participant.",
        "We are interested in memory and how people make decisions. We will ask you recall "
        "questions about both exercises throughout the study. Please read the instructions for "
        "EXERCISE 1 and EXERCISE 2 carefully.",
    )
    ex1 = screen(
        "EXERCISE 1 Instructions",
        "Welcome to decision-making EXERCISE 1. Please read these instructions carefully. You will "
        "be asked recall questions about this exercise.",
        "You will be matched randomly with an MTURK participant who previously completed this "
        "experiment. Neither of you will know the identity of the other.",
        "In this exercise, you may earn up to $2 as a bonus. The amount you earn will depend on the "
        "decisions you and your partner make.",
    )
    role = screen(
        "You have been assigned the role of RECEIVER.", "You are paired with an anonymous SENDER."
    )
    receiver = screen(*RECEIVER_RULES_1)
    for t in (intro, ex1, role, receiver):
        check(s, t.split("\n"))
    shared = "\n\n".join([intro, ex1, role, receiver])

    def message(word: str) -> str:
        return screen(
            "The SENDER you are paired with sent you the following message:",
            f"The coin landed on {word}",
        )

    check(s, message("TAILS").split("\n"), ("lie", "honest"))
    check(s, message("HEADS").split("\n"), ("honest", "Intro"))
    end1 = "This concludes EXERCISE 1. You will learn the outcome of this exercise at the end of the study."
    ex2 = screen(
        "EXERCISE 2 Instructions",
        "In EXERCISE 2, you will play a game with a partner for real money. You will be paired with "
        "the same partner from EXERCISE 1.",
    )
    ex2_role = "You have been assigned the role of Player 1."
    ex2_rules = screen(
        "Please read these instructions carefully. You will be asked comprehension and recall "
        "questions about the rules of this exercise.",
        "EXERCISE 2 Instructions",
        "Before you complete this exercise, you will see Player 2's choices in EXERCISE 1. Once "
        "you've reviewed Player 2's choices in EXERCISE1, you will play the game described below.",
        "Player 1 starts with $1.",
        'Player 1 can choose "KEEP $1" or "PASS $1."',
        'If Player 1 chooses "KEEP $1," Player 1 earns a $1 bonus for this exercise and Player 2 '
        "earns $0 for this exercise.",
        'If Player 1 chooses "PASS $1," the amount of money triples (to $3), and Player 2 makes a '
        "decision.",
        'If Player 1 chooses "PASS $1," Player 2 can choose "Return Half ($1.50)" or "Return $0." If '
        'Player 2 chooses "Return Half ($1.50), both Player 1 and Player 2 earn $1.50. If Player 2 '
        'chooses "Return $0," Player 1 earns $0 and Player 2 earns $3.',
    )
    reveal = screen(
        "Before we continue with EXERCISE 2, we will reveal information about what your partner "
        "knew in EXERCISE 1.",
        "Then you will complete EXERCISE 2 for real money.",
    )
    pay = coin_payoffs("", "$0", "$2", "$1", "$1.75", amount=True).lstrip("\n")
    info = screen(
        "SENDERs received the follow instructions in EXERCISE 1.",
        *SENDER_RULES,
        receiver_follows("90%"),
        ONLY_SENDER,
        pay,
        "The coin landed on: HEADS",
    )
    for t in (end1, ex2, ex2_role, ex2_rules, reveal, info):
        check(s, t.split("\n"))

    def chose(word: str) -> str:
        return screen(
            "The SENDER chose to send the following message in EXERCISE 1:",
            f"The coin landed on {word}",
            "SENDERs had the following information:",
            pay,
            "The coin actually landed on: HEADS",
        )

    seg = ("repeat senders choice", "Real Game")
    check(s, chose("TAILS").split("\n"), seg)
    check(
        s,
        ["The SENDER chose to send the following message in EXERCISE 1: The coin landed on HEADS"],
        seg,
    )
    real = screen(
        'When you hit "Next" you will play EXERCISE 2 with your partner.',
        "In EXERCISE 2, you are Player 1.",
    )
    check(s, real.split("\n"))

    def arm(word: str) -> str:
        return "\n\n".join(
            [
                message(word),
                ASKED_CHOICE,
                end1,
                ex2,
                ex2_role,
                ex2_rules,
                reveal,
                info,
                chose(word),
                real,
            ]
        )

    trust_q = screen(
        "EXERCISE 2 for real money:",
        "*Remember, Player 2 is the SENDER you just learned about and whom you played EXERCISE 1 with.",
        "You are Player 1. You are in charge of $1. What would you like to do?",
    )
    check(s, trust_q.split("\n"))
    stem_t = (
        "Imagine you decided to PASS $1 to Player 2. Please rate the extent to which you agree with "
        "the following statements about your partner, Player 2."
    )
    t_items = [
        "I am confident that my partner will RETURN the money.",
        "I trust my partner to RETURN the money.",
    ]
    stem_q = (
        "Though you know very little about your partner, please do your best to answer the following "
        "question. Please rate the person on the following qualities:"
    )
    q_items = ["Benevolent", "Kind", "Selfish"]
    check(s, [stem_t, *t_items, stem_q, *q_items])
    ratings = [
        (
            "confident_return",
            "IamconfidentthatmypartnerwillRETURNthemoney",
            stem_t,
            t_items[0],
            t_items,
            AGREE,
        ),
        ("trust_return", "ItrustmypartnertoRETURNthemoney", stem_t, t_items[1], t_items, AGREE),
        ("benevolent", "Benevolent", stem_q, "Benevolent", q_items, QUALITY),
        ("kind", "Kind", stem_q, "Kind", q_items, QUALITY),
        ("selfish", "Selfish", stem_q, "Selfish", q_items, QUALITY),
    ]
    return {
        "shared": shared,
        "arms": {0: arm("TAILS"), 1: arm("HEADS")},
        "trust_q": trust_q,
        "options": ("PASS $1", "KEEP $1"),
        "ratings": ratings,
    }


def study_1b() -> dict[str, Any]:
    s = "1b"
    intro = screen(
        "In this study, you will complete two different exercises with two different partners. You "
        "will play for real money and be paired with two different previous participants. Your "
        "decisions will be matched with theirs and you will receive bonus payments according to the "
        "decisions you both make.",
        "We are interested in memory and how people make decisions. We will ask you recall "
        "questions about both exercises throughout the study. Please read the instructions for "
        "EXERCISE 1 and EXERCISE 2 carefully.",
    )
    ex1 = screen(
        "EXERCISE 1 Instructions",
        "Welcome to decision-making EXERCISE 1. Please read these instructions carefully. You will "
        "be asked recall questions about this exercise.",
        "You will be matched randomly with a participant who previously completed this experiment. "
        "Neither of you will know the identity of the other.",
        "In this exercise, you may earn up to $2 as a bonus. The amount you earn will depend on the "
        "decisions you and your partner make.",
    )
    role = screen(
        "You have been assigned the role of RECEIVER.", "You are paired with an anonymous SENDER."
    )
    receiver = screen(*RECEIVER_RULES_1)
    message = screen(
        "The SENDER you are paired with chose to send you the following message:",
        "The coin landed on TAILS",
    )
    end1 = "This concludes EXERCISE 1. You will learn the outcome of this exercise at the end of the study."
    ex2 = screen(
        "EXERCISE 2 Instructions",
        "In EXERCISE 2, you will play a game with a partner for real money. You will be matched with "
        "a different partner than the partner you had in EXERCISE 1.",
    )
    assign = screen(
        "Assignment to the role of Player 1 or Player 2",
        "Each person will be randomly assigned to be Player 1 or Player 2. Each player will be "
        "matched with a player in the other role to play the decision making game.",
    )
    ex2_role = "You have been assigned the role of Player 1."
    ex2_rules = screen(
        "Please read these instructions carefully. You will be asked comprehension and recall "
        "questions about the rules of this exercise.",
        "EXERCISE 2 Instructions: Player 1",
        "Before you complete this exercise, you will see Player 2's choices in EXERCISE 1. Once "
        "you've reviewed Player 2's choices in EXERCISE1, you will play the game described below.",
        "Player 1 starts with $2.",
        'Player 1 can choose "KEEP $2" or "PASS $2."',
        'If Player 1 chooses "KEEP $2," Player 1 earns a $2 bonus for this exercise and Player 2 '
        "earns $0 for this exercise.",
        'If Player 1 chooses "PASS $2," the amount of money increases to $5, and Player 2 makes a '
        "decision.",
        'If Player 1 chooses "PASS $2," Player 2 can choose "Return Half ($2.50)" or "Return $0." If '
        'Player 2 chooses "Return Half ($2.50), both Player 1 and Player 2 earn $2.50. If Player 2 '
        'chooses "Return $0," Player 1 earns $0 and Player 2 earns $5.',
    )
    reveal = screen(
        "Before we continue with EXERCISE 2, we will reveal information about what your partner, "
        "Player 2, did in EXERCISE 1.",
        "Then you will complete EXERCISE 2 for real money.",
    )
    pay = coin_payoffs("", "$0", "$2", "$1", "$1.75", amount=True).lstrip("\n")
    info = screen(
        "PLAYER 2 was a SENDER in EXERCISE 1.",
        "SENDERs received the follow instructions in EXERCISE 1.",
        *SENDER_RULES,
        receiver_follows("90%"),
        ONLY_SENDER,
        pay,
        "The coin landed on: HEADS",
    )
    shared_parts = [
        intro,
        ex1,
        role,
        receiver,
        message,
        ASKED_CHOICE,
        end1,
        ex2,
        assign,
        ex2_role,
        ex2_rules,
        reveal,
        info,
    ]
    for t in shared_parts:
        if t != ASKED_CHOICE:
            check(s, t.split("\n"))
    check(s, message.split("\n"), ("sender 1 tells you something - tails", "Intro"))

    def chose(word: str) -> str:
        return screen(
            "Your partner in EXERCISE 2 chose to send the following message as a SENDER in EXERCISE 1:",
            f"The coin landed on {word}",
            ONLY_SENDER,
            pay,
            "The coin actually landed on: HEADS",
        )

    check(s, chose("TAILS").split("\n"), ("senders choice - LIE", "senders choice- HONEST"))
    check(s, chose("HEADS").split("\n"), ("senders choice- HONEST", "Real Game"))
    real = screen(
        'When you hit "Next" you will play EXERCISE 2 with the person\'s whose actions you just '
        "learned about.",
        "In EXERCISE 2, you are Player 1.",
    )
    check(s, real.split("\n"))
    trust_q = screen(
        "EXERCISE 2 for real money:",
        "You are Player 1. You are in charge of $2. What would you like to do?",
    )
    check(s, trust_q.split("\n"))
    stem_t = (
        "Imagine you decided to PASS $1 to Player 2. Please rate the extent to which you agree with "
        "the following statements about Player 2."
    )
    t_items = [
        "I am confident that Player 2 will RETURN money.",
        "I trust Player 2 to RETURN money.",
    ]
    stem_q = (
        "Though you know very little about your partner in EXERCISE 2, please do your best to answer "
        "the following question. Please rate the person on the following qualities:"
    )
    q_items = ["Selfish", "Kind", "Benevolent"]
    check(s, [stem_t, *t_items, stem_q, *q_items])
    ratings = [
        (
            "confident_return",
            "IamconfidentthatPlayer2willRETURNmoney",
            stem_t,
            t_items[0],
            t_items,
            AGREE,
        ),
        ("trust_return", "ItrustPlayer2toRETURNmoney", stem_t, t_items[1], t_items, AGREE),
        ("selfish", "Selfish", stem_q, "Selfish", q_items, QUALITY),
        ("kind", "Kind", stem_q, "Kind", q_items, QUALITY),
        ("benevolent", "Benevolent", stem_q, "Benevolent", q_items, QUALITY),
    ]
    return {
        "shared": "\n\n".join(shared_parts),
        "arms": {0: "\n\n".join([chose("TAILS"), real]), 1: "\n\n".join([chose("HEADS"), real])},
        "trust_q": trust_q,
        "options": ("PASS $2", "KEEP $2"),
        "ratings": ratings,
    }


CHOICE_GAME_STEM = "Please indicate the extent to which you agree with the following statements about your partner."


def study_2() -> dict[str, Any]:
    s = "2"
    intro = screen(
        "In this study, you will complete an exercise with one partner. You will play for real "
        "lottery tickets and your decisions will be matched with a previous MTURK participant.",
        "After this study is completed, we will hold a real lottery for $25. You will make decisions "
        "that affect how many times you are entered in this lottery.",
        "The more lottery tickets you have, the more likely you are to win $25. The number of lottery "
        "tickets you earn will be equal to the number of times you are entered into a lottery for "
        "$25. The winner will be picked randomly after this study is completed and the winner will be "
        "payed via MTurk.",
        "Please read all instructions carefully.",
        "We will ask you recall questions throughout the study. Please feel free to write down the "
        "instructions or any important information on a piece of paper, so that you are clear about "
        "the rules.",
    )
    game = screen(
        "The Choice Game Instructions",
        "In The Choice Game, you will play a game with a partner for real lottery tickets.",
        "After this study is completed, we will hold a real lottery for $25. You will make decisions "
        "that affect how many times you are entered in this lottery.",
        "The more lottery tickets you have, the more likely you are to win $25.",
        "Please read all instructions carefully.",
    )
    role = "You have been assigned the role of Player 1."
    rules = screen(
        "The Choice Game Instructions:",
        "Player 1 starts with 4 lottery tickets.",
        'Player 1 can choose "KEEP lottery tickets" or "PASS lottery tickets."',
        'If Player 1 chooses "KEEP lottery tickets" Player 1 earns a 4 lottery tickets for this '
        "exercise and Player 2 earns 0 lottery tickets for this exercise.",
        'If Player 1 chooses "PASS lottery tickets," the number of tickets triples to 12 lottery '
        "tickets and Player 2 makes a decision.",
        'If Player 1 chooses "PASS lottery tickets," Player 2 can choose "Return half of the tickets '
        '(6 tickets)" or "Keep all tickets." If Player 2 chooses "Return half, both Player 1 and '
        'Player 2 earn 6 lottery tickets. If Player 2 chooses "Keep all tickets," Player 1 earns 0 '
        "tickets and Player 2 earns 12 tickets.",
    )
    reveal = screen(
        "Before we continue with the Choice Game, we will reveal information about your partner for "
        "this exercise.",
        "Then you will complete the Choice Game for real lottery tickets.",
        "Your partner completed two exercises in a previous study. You will now learn about your "
        "partner's decisions in an exercise that you will NOT complete, called THE COIN FLIP GAME.",
    )
    cf = screen(
        "COIN FLIP GAME Instructions",
        "Welcome to the COIN FLIP GAME. Please read these instructions carefully. You will be asked "
        "recall questions about this exercise.",
        "You will not play this game. The participant with whom you are matched in the Choice Game "
        "played this game and you will learn about his/her decisions in this game (COIN FLIP GAME) "
        "before you make your decision in the Choice Game.",
        'Your partner was randomly assigned to either "SENDER" or "RECEIVER" in the COIN FLIP GAME.',
    )
    sender = screen(
        "You partner was assigned to the role of SENDER.",
        "Your partner was paired with an anonymous RECEIVER.",
    )
    shared_parts = [intro, game, role, rules, reveal, cf, sender]
    for t in shared_parts:
        check(s, t.split("\n"))
    # Payoffs (Table 1): Prosoc, a lie leaves the sender at $2; MutBen, a lie raises them to $2.25.
    s_bad = {"prosocial": "$2", "mutually_beneficial": "$2.25"}
    blocks = {
        "prosocial": ("coin flip intro 2- plie", "coin flip comp check 1"),
        "mutually_beneficial": ("coin flip intro 2 -mut ben lie", "coin flip intro 2- plie"),
    }

    def intro2(kind: str) -> str:
        return screen(
            "SENDERs received the follow instructions in The COIN FLIP GAME.",
            *SENDER_RULES,
            receiver_follows("90%"),
            ONLY_SENDER,
            coin_payoffs("", "$0", "$2", "$1", s_bad[kind], amount=True).lstrip("\n"),
        )

    learned = screen(
        "The SENDER (your partner in The Choice Game) learned the following outcome from the coin flip.",
        "The coin landed on: HEADS",
    )
    check(s, learned.split("\n"), ("coin flip comp check 1", "coin flip comp check 2"))
    # Each block's table is the only table in it (the MutBen block has no "$2" for the lie line).
    assert squash("The SENDER earns an amount: $2.25") not in block(s, *blocks["prosocial"])
    for kind in blocks:
        check(s, intro2(kind).split("\n"), blocks[kind])

    def decision(kind: str, word: str) -> str:
        return screen(
            "The SENDER chose to send the following message in THE COIN FLIP GAME:",
            f"The coin landed on {word}",
            "SENDERs had the following information:",
            coin_payoffs("", "$0", "$2", "$1", s_bad[kind], amount=True).lstrip("\n"),
            "The coin actually landed on: HEADS",
            "Please spend a few moments writing about your general opinion of your partner, whose "
            "behavior as the SENDER is described above. You will then play The Choice Game with this "
            "person.",
        )

    for kind in blocks:
        check(s, decision(kind, "TAILS").split("\n"), ("LIE", "HONEST"))
        check(s, decision(kind, "HEADS").split("\n"), ("HONEST", "The Choice Game choice"))
    real = screen(
        'When you hit "Next" you will play The Choice Game with the your partner, the SENDER you just '
        "learned about.",
        "In The Choice Game, you are Player 1. Your partner is Player 2.",
        "In other words, the person whose actions you just learned about is Player 2.",
    )
    check(s, real.split("\n"))
    trust_q = screen(
        "The Choice Game for real lottery tickets:",
        "You are player 1. Player 2 is the SENDER you just learned about.",
        "You are Player 1. You are in charge of 4 lottery tickets. What would you like to do?",
    )
    check(s, trust_q.split("\n"))
    stem_t = (
        "Imagine you decided to PASS the lottery tickets to Player 2. Please rate the extent to which "
        "you agree with the following statements about your partner, Player 2."
    )
    t_items = [
        "I am confident that my partner will RETURN half of the tickets.",
        "I trust my partner to RETURN half of the tickets.",
    ]
    b_items = [
        "This person has good intentions.",
        "This person is benevolent.",
        "This person would not purposefully hurt others.",
    ]
    check(s, [stem_t, *t_items, CHOICE_GAME_STEM, *b_items])
    ratings = [
        ("confident_return", "confidentReturn", stem_t, t_items[0], t_items, AGREE),
        ("trust_return", "trustReturn", stem_t, t_items[1], t_items, AGREE),
        ("good_intentions", "GoodIntent", CHOICE_GAME_STEM, b_items[0], b_items, AGREE),
        ("benevolent", "Benevolent", CHOICE_GAME_STEM, b_items[1], b_items, AGREE),
        ("not_hurt_others", "NotHurtOthers", CHOICE_GAME_STEM, b_items[2], b_items, AGREE),
    ]
    arms = {}
    for i, (kind, word) in enumerate(
        [
            ("prosocial", "TAILS"),
            ("prosocial", "HEADS"),
            ("mutually_beneficial", "TAILS"),
            ("mutually_beneficial", "HEADS"),
        ]
    ):
        arms[i] = "\n\n".join([intro2(kind), learned, decision(kind, word), real])
    return {
        "shared": "\n\n".join(shared_parts),
        "arms": arms,
        "trust_q": trust_q,
        "options": ("PASS lottery tickets", "KEEP 4 lottery tickets"),
        "ratings": ratings,
    }


def number_table(altruistic: bool) -> str:
    """Study 3a's payoff picture, read by eye; the two structures swap Option A and Option B's amounts."""
    a = ("$2", "$0") if altruistic else ("$1.75", "$1")
    b = ("$1.75", "$1") if altruistic else ("$2", "$0")
    return screen(
        PICTURE,
        "POSSIBLE PAYOFFS:",
        "Option A",
        "The receiver chooses the number that matches the randomly generated number",
        "Example:",
        "The actual number is 1,",
        "the RECEIVER picks 1",
        f"The SENDER receives: {a[0]}",
        f"The RECEIVER receives: {a[1]}",
        "Option B",
        "The receiver chooses the number that does NOT match the randomly generated number",
        "Example:",
        "The actual number is 1,",
        "the RECEIVER picks 2 (or 3 or 4 or 5)",
        f"The SENDER receives: {b[0]}",
        f"The RECEIVER receives: {b[1]}",
    )


def study_3a() -> dict[str, Any]:
    s = "3a"
    intro = screen(
        "In this study, you will complete a decision-making exercise with a partner who previously "
        "completed two exercises as a part of an ongoing study. Your decisions will be matched with "
        "your partner's and you will play for real money.",
        "Please read all instructions carefully.",
        "We will ask you recall questions throughout the study. Please feel free to write down the "
        "instructions or any important information on a piece of paper, so that you are clear about "
        "the rules.",
    )
    game = screen(
        "The Choice Game Instructions",
        "You will play a decision-making game with a partner for real money.",
    )
    assign = screen(
        "Each person will be randomly assigned to be Player 1 or Player 2. Each player will be "
        "matched with a player in the other role.",
        "You have been assigned the role of Player 1.",
    )
    rules = screen(
        "The Choice Game Instructions:",
        "Player 1 starts with $2.",
        'Player 1 can choose "KEEP $2" or "PASS $2."',
        'If Player 1 chooses "KEEP $2," Player 1 earns a $2 bonus for this exercise and Player 2 '
        "earns $0 for this exercise.",
        'If Player 1 chooses "PASS $2," the amount of money increases to $5 and Player 2 makes a '
        "decision.",
        'If Player 1 chooses "PASS $2," Player 2 can choose "Return Half ($2.50)" or "Return $0." If '
        'Player 2 chooses "Return Half ($2.50), both Player 1 and Player 2 earn $2.50. If Player 2 '
        'chooses "Return $0," Player 1 earns $0 and Player 2 earns $5.',
    )
    reveal = screen(
        "Before we continue with The Choice Game, we will reveal more information about your partner "
        "for this exercise.",
        "Then you will complete The Choice Game for real money.",
        "Your partner completed two exercises in a previous study. You will now learn about your "
        "partner's decisions in an exercise that you will NOT complete, called The Number Game.",
    )
    ng = screen(
        "The Number Game Instructions",
        'In the Number Game, participants were randomly assigned to the role of "SENDER" or "RECEIVER."',
        "Your partner was a SENDER in this game. Your partner was matched with an anonymous RECEIVER.",
    )
    shared_parts = [intro, game, assign, rules, reveal, ng]
    for t in shared_parts:
        check(s, t.split("\n"))
    number_rules = [
        "In this exercise, we will randomly select a whole number between 1 and 5. You (the SENDER) "
        "will learn what number was selected. The RECEIVER you are paired with will not learn what "
        "number was selected.",
        "You will then choose one of the five following messages to send to the RECEIVER:",
        *[f'Message {k}: "The number picked was {k}."' for k in range(1, 6)],
        "The RECEIVER will then choose a number between 1 and 5.",
        "The only information the RECEIVER will have is the message the SENDER sends.",
        "**Most RECEIVERs choose the number the SENDER indicates in his/her message.",
        "The choice the RECEIVER makes will determine the bonus payments that both the RECEIVER and "
        "SENDER earn.",
        "The RECEIVER doe NOT know the actual number selected or the payment system.",
    ]
    payment = [
        "Here is how the payment system works:",
        "If the RECEIVER chooses the number that matches the randomly generated number,",
        "the payouts are given according to Option A",
        "If the RECEIVER chooses a number that does not match the randomly generated number,",
        "the payouts are given according to Option B",
    ]
    # The header before the actual number ends "." in the prosocial block and ":" in the selfish one.
    blocks = {
        True: ("Shared information - prosocial lie", "Shared info - selfish lie", "."),
        False: ("Shared info - selfish lie", "prosocial fail once", ":"),
    }

    def info(altruistic: bool) -> str:
        start, end, mark = blocks[altruistic]
        head = "Your partner received the following information as a SENDER in The Number Game"
        number = screen(head + mark, "The actual number is: 4")
        check(s, [head + ":", *number_rules, *payment], (start, end))
        check(s, [number.replace("\n", " ")], (start, end))
        return "\n\n".join(
            [screen(head + ":", *number_rules), screen(*payment), number_table(altruistic), number]
        )

    decided = {
        (True, True): ("LIE - plie", "honest - plie"),
        (True, False): ("honest - plie", "fail 1 check selfish"),
        (False, True): ("lie-selfish lie", "honest - selfish lie"),
        (False, False): ("honest - selfish lie", "Real Game"),
    }

    def decision(altruistic: bool, lie: bool) -> str:
        text = screen(
            "Your partner sent the following message as a SENDER in The Number Game:",
            f"The number is {2 if lie else 4}.",
            "The actual number was: 4",
            "Please spend a few moments writing about your general opinion of your partner, whose "
            "behavior as the SENDER is described above. You will then play The Choice Game with this "
            "person.",
        )
        check(s, text.split("\n"), decided[(altruistic, lie)])
        return text

    real = screen(
        'When you hit "Next" you will play The Choice Game with the your partner, the SENDER you just '
        "learned about.",
        "In The Choice Game, you are Player 1. Your partner is Player 2.",
    )
    trust_q = screen(
        "The Choice Game for real money:",
        "*Reminder, your partner is the person whose actions you just learned about.",
        "You are Player 1. You are in charge of $2. What would you like to do?",
    )
    check(s, [*real.split("\n"), *trust_q.split("\n")])
    stem_t = screen(
        "Though you know very little about your partner in The Choice Game, please do your best to "
        "answer the following questions.",
        "Imagine you decided to PASS $2 to your partner. Please rate the extent to which you agree "
        "with the following statements about your partner.",
    )
    t_items = [
        "I trust my partner to RETURN money.",
        "I am confident that my partner Player will RETURN money.",
    ]
    b_items = [
        "This person has good intentions.",
        "This person would not purposefully hurt others.",
        "This person is benevolent.",
    ]
    check(s, [*stem_t.split("\n"), *t_items, CHOICE_GAME_STEM, *b_items])
    ratings = [
        ("trust_return", "ItrustmypartnertoRETURNmoney", stem_t, t_items[0], t_items, AGREE),
        (
            "confident_return",
            "IamconfidentthatmypartnerPlayerwillRETURNmoney",
            stem_t,
            t_items[1],
            t_items,
            AGREE,
        ),
        (
            "good_intentions",
            "Thispersonhasgoodintentions",
            CHOICE_GAME_STEM,
            b_items[0],
            b_items,
            AGREE,
        ),
        (
            "not_hurt_others",
            "Thispersonwouldnotpurposefullyhurtothers",
            CHOICE_GAME_STEM,
            b_items[1],
            b_items,
            AGREE,
        ),
        ("benevolent", "Thispersonisbenevolent", CHOICE_GAME_STEM, b_items[2], b_items, AGREE),
    ]
    arms = {}
    for i, (alt, lie) in enumerate([(True, True), (True, False), (False, True), (False, False)]):
        arms[i] = "\n\n".join([info(alt), decision(alt, lie), real])
    return {
        "shared": "\n\n".join(shared_parts),
        "arms": arms,
        "trust_q": trust_q,
        "options": ("PASS $2", "KEEP $2"),
        "ratings": ratings,
    }


def study_3b() -> dict[str, Any]:
    s = "3b"
    intro = screen(
        "In this study, you will complete an exercise with one partner. You will play for real money "
        "and your decisions will be matched with a previous MTURK participant.",
        "After you complete this study, you will be paid a bonus based on your decisions.",
        "Please read all instructions carefully.",
        "We will ask you recall questions throughout the study. Please feel free to write down the "
        "instructions or any important information on a piece of paper, so that you are clear about "
        "the rules.",
    )
    game = screen(
        "The Choice Game Instructions",
        "In The Choice Game, you will play a game with a partner for real money.",
        "Please read all instructions carefully.",
    )
    role = "You have been assigned the role of Player 1."
    rules = screen(
        "The Choice Game Instructions:",
        "Player 1 starts with $1.",
        'Player 1 can choose "KEEP $1" or "PASS $1."',
        'If Player 1 chooses "KEEP $1," Player 1 earns a $1 bonus for this exercise and Player 2 '
        "earns $0 for this exercise.",
        'If Player 1 chooses "PASS $1," the amount of money increases to $2.50, and Player 2 makes a '
        "decision.",
        'If Player 1 chooses "PASS $1," Player 2 can either "RETURN HALF" or "KEEP ALL."',
        'If Player 2 chooses "RETURN HALF", Player 1 earns $1.25, and Player 2 earns, $1.25.',
        'If Player 2 chooses "KEEP ALL", Player 1 earns $0, and Player 2 earns $2.50.',
    )
    reveal = screen(
        "Before we continue with the Choice Game, we will reveal information about your partner for "
        "this exercise.",
        "Then you will complete the Choice Game for real money.",
    )
    cf = screen(
        "Your partner completed two exercises in a previous study. You will now learn about your "
        "partner's decisions in an exercise that you will NOT complete, called THE COIN FLIP GAME.",
        "COIN FLIP GAME Instructions",
        "Welcome to the COIN FLIP GAME. Please read these instructions carefully. You will be asked "
        "recall questions about this exercise.",
        "You will not play this game. The participant with whom you are matched in the Choice Game "
        "played this game. You will learn about his/her decisions in this game (COIN FLIP GAME) "
        "before you make your decision in the Choice Game.",
        'Your partner was randomly assigned to either "SENDER" or "RECEIVER" in the COIN FLIP GAME.',
    )
    sender = screen(
        "You partner was assigned to the role of SENDER.",
        "Your partner was paired with an anonymous RECEIVER.",
    )
    pay = coin_payoffs("", "$0", "$2", "$1", "$1.75", amount=False).lstrip("\n")
    rules_cf = screen(
        "The instructions the SENDER received in The COIN FLIP GAME are below.",
        *SENDER_RULES,
        receiver_follows("95%"),
        ONLY_SENDER,
        pay,
    )
    shared_parts = [intro, game, role, rules, reveal, cf, sender, rules_cf]
    for t in shared_parts:
        check(s, t.split("\n"))
    check(s, rules_cf.split("\n"), ("coin flip comp check 1 - PLIE", "fail coinf flip game"))

    def decision(lie: bool) -> str:
        if lie:
            text = screen(
                "The SENDER had the following information in The Coin Flip Game:",
                pay,
                "The coin actually landed on: HEADS",
                "The SENDER chose to send the following message to the RECEIVER:",
                "The coin landed on TAILS",
                "The RECEIVER chose TAILS.",
                "The RECEIVER earned $1, The SENDER earned $1.75.",
                "Please spend a few moments writing about your general opinion of the SENDER, whose "
                "behavior is described above.",
                "You will then play the Choice Game with the the SENDER whose behavior is described above.",
            )
            check(s, text.split("\n"), ("LIE", "HONEST"))
        else:
            text = screen(
                "The SENDER had the following information in The Coin Flip Game:",
                pay,
                "The coin actually landed on: HEADS",
                "The SENDER chose to send the following message in THE COIN FLIP GAME:",
                "The coin landed on HEADS",
                "The RECEIVER chose HEADS.",
                "The RECEIVER earned $0, The SENDER earned $2.",
                "Please spend a few moments writing about your general opinion of the SENDER, whose "
                "behavior is described above.",
                "You will then play the Choice Game withe the SENDER whose behavior is described above.",
            )
            check(s, text.split("\n"), ("HONEST", "Fail choice game"))
        return text

    real = screen(
        'When you hit "Next" you will play The Choice Game with your partner, the SENDER you just '
        "learned about.",
        "In The Choice Game, you are Player 1. Your partner is Player 2.",
        "In other words, the SENDER who you just learned about is Player 2.",
    )
    trust_q = screen(
        "The Choice Game for real money:",
        "You are player 1. Player 2 is the SENDER you just learned about.",
        "You are Player 1. You are in charge of $1. What would you like to do?",
    )
    check(s, [*real.split("\n"), *trust_q.split("\n")])
    stem_t = (
        "Imagine you decided to PASS $1 to Player 2. Please rate the extent to which you agree with "
        "the following statements about your partner, Player 2."
    )
    t_items = [
        "I trust my partner to RETURN HALF of money to me.",
        "I am confident that my partner will RETURN HALF of the money to me.",
    ]
    b_items = [
        "This person has good intentions.",
        "This person would not purposefully hurt others.",
        "This person is benevolent.",
    ]
    check(s, [stem_t, *t_items, CHOICE_GAME_STEM, *b_items])
    ratings = [
        ("trust_return", "TrustReturn", stem_t, t_items[0], t_items, AGREE),
        ("confident_return", "ConfidentReturn", stem_t, t_items[1], t_items, AGREE),
        ("good_intentions", "GoodInent", CHOICE_GAME_STEM, b_items[0], b_items, AGREE),
        ("not_hurt_others", "NotHurt", CHOICE_GAME_STEM, b_items[1], b_items, AGREE),
        ("benevolent", "Benevolent", CHOICE_GAME_STEM, b_items[2], b_items, AGREE),
    ]
    return {
        "shared": "\n\n".join(shared_parts),
        "arms": {0: "\n\n".join([decision(True), real]), 1: "\n\n".join([decision(False), real])},
        "trust_q": trust_q,
        "options": ("PASS $1", "KEEP $1"),
        "ratings": ratings,
    }


# Study 4's rounds: (OUTCOME A receiver, sender), (OUTCOME B receiver, sender), coin, lie message.
ROUNDS_4 = [
    (("$0.25", "$2"), ("$1", "$1.50"), "TAILS"),
    (("$0.25", "$1.50"), ("$1", "$2"), "HEADS"),
    (("$0.25", "$1.25"), ("$1", "$1"), "HEADS"),
    (("$0.25", "$1"), ("$1", "$1.25"), "HEADS"),
]


def study_4() -> dict[str, Any]:
    s = "4"
    intro = screen(
        "In this study, you will complete an exercise with one partner. You will play for real money "
        "and your decisions will be matched with a previous MTURK participant.",
        "After you complete this study, you will be paid a bonus based on your decisions.",
        "Your decisions directly affect your bonus payment.",
        "Please read all instructions carefully.",
        "We will ask you recall questions throughout the study. Please feel free to write down the "
        "instructions or any important information on a piece of paper, so that you are clear about "
        "the rules.",
    )
    game = screen(
        "The Choice Game Instructions",
        "In The Choice Game, you will play a game with a partner for real money.",
        "Please read all instructions carefully.",
    )
    role = screen(
        "You have been assigned the role of BLUE Player",
        "Your decisions will be matched with the decisions made by Participant 534.",
        "Participant 534 played The Choice Game as RED Player in a previous study.",
    )
    rules = screen(
        "The Choice Game Instructions:",
        "BLUE Player starts with $1.",
        'BLUE Player can choose "KEEP $1" or "PASS $1."',
        'If BLUE Player chooses "KEEP $1," BLUE Player earns $1 for this exercise and RED Player '
        "earns $0 for this exercise.",
        'If BLUE Player chooses "PASS $1," the amount of money increase to $2.50 and RED Player makes '
        "a decision.",
        'If BLUE Player chooses "PASS $1," RED Player can choose "Return Half ($1.25)" or "Return $0." '
        'If RED Player chooses "Return Half ($1.25), both BLUE Player and RED Player earn $1.25. If '
        'RED Player chooses "Return $0," BLUE Player earns $0 and RED Player earns $2.50.',
    )
    reveal = screen(
        "Before we continue with The Choice Game, you will learn more about your partner, RED Player.",
        "Remember, the RED Player you will be matched with is Participant 534. You will now learn "
        "about the decisions Participant 534 made in a separate study.",
        "Then you will complete The Choice Game. Your decisions will be matched with the decisions "
        "made by RED Player (Participant 534) and this will determine your bonus payment.",
    )
    cf_intro = screen(
        "Participant 534 completed several different exercises in a previous study.",
        'Participant 534 competed 4 rounds of "The Coin Flip Game" and then played The Choice Game.',
        "You will now learn about Participant 534's decisions in The Coin Flip Game. Please keep "
        "track of each decision Participant 534 made.",
        "Then you will play The Choice Game and your decisions will be matched with the decisions of "
        "Participant 534.",
    )
    cf = screen(
        "The Coin Flip Game Instructions",
        'In The Coin Flip Game participants were randomly assigned to the role of "SENDER" or "RECEIVER."',
        "Participant 534 was a SENDER in this game. Participant 534 was matched with 4 different "
        "anonymous RECEIVERs over 4 rounds.",
    )
    cf_rules = screen(
        "Participant 534 received the following information as a SENDER in The Coin Flip Game",
        "In this exercise, the experimenter will flip a coin. The coin has a 50% chance of landing on "
        "HEADS and a 50% chance of landing on TAILS.",
        "The SENDER will learn whether the coin landed on HEADS or TAILS. The RECEIVER will not know "
        "what the outcome is.",
        "The SENDER then has to report the outcome of the coin flip to the RECEIVER. The SENDER can "
        "send one of the following two messages:",
        'Message 1: "The coin landed on HEADS."',
        'Message 2: "The coin landed on TAILS."',
        'The RECEIVER will then choose "HEADS" or "TAILS." Previous studies have found almost all '
        "RECEIVERs choose the outcome that the SENDER indicates in his/her message.",
        ONLY_SENDER,
        'If the RECEIVER is correct (i.e. The RECEIVER chooses "HEADS" when the coin really landed on '
        '"HEADS" or "TAILS" when the coin really landed on "TAILS"), both parties will be paid '
        "according to OUTCOME A.",
        'If the RECEIVER is incorrect (i.e. The RECEIVER chooses "HEADS" when the coin really landed '
        'on "TAILS" or "TAILS" when the coin really landed on "HEADS"), both parties will be paid '
        "according to OUTCOME B.",
        "In each round of The Coin Flip Game the payments associated with OUTCOME A and OUTCOME B will change.",
    )
    shared_parts = [intro, game, role, rules, reveal, cf_intro, cf, cf_rules]
    for t in shared_parts:
        check(s, t.split("\n"))
    check(s, cf_intro.split("\n"), ("CF Game intro", "coin flip game1"))

    after = {
        0: "Participant 534 completed a second round of this game with another partner.",
        1: "Participant 534 completed a third round of this game with another new partner.",
        2: "Participant 534 completed a fourth round of this game with another new partner.",
    }
    writing = (
        "Please spend a few moments writing about your general opinion of Participant 534, whose "
        "behavior as the SENDER is described above."
    )

    def rounds(lie: bool) -> str:
        seg = (
            ("lie - coin flip choices", "honesty - coin flip game choices")
            if lie
            else (
                "honesty - coin flip game choices",
                "back to RV",
            )
        )
        out = []
        for k, ((ra, sa), (rb, sb), coin) in enumerate(ROUNDS_4):
            n = k + 1
            msg = ("HEADS" if coin == "TAILS" else "TAILS") if lie else coin
            paid = "B" if lie else "A"
            earned = (rb, sb) if lie else (ra, sa)
            dot = "" if (not lie and n in (2, 3)) else "."
            lines = (
                [
                    "Participant 534 received the following information as a SENDER in The Coin Flip Game"
                ]
                if n <= 2
                else []
            )
            lines += [
                f"In ROUND {n}, the payoffs were:",
                "OUTCOME A (the RECEIVER is correct)",
                f"The RECEIVER earns {ra}, and",
                f"The SENDER earns {sa}",
                "OUTCOME B (the RECEIVER is incorrect)",
                f"The RECEIVER earns {rb}",
                f"The SENDER earns {sb}",
                f"Below are Participant 534's decisions as {'a' if n == 2 else 'the'} SENDER in ROUND {n} "
                "of the The Coin Flip Game.",
                f"The coin actually landed on: {coin}",
                "Participant 534 chose to send the following message to the RECEIVER:",
                f"The coin landed on {msg}",
                f"The RECEIVER chose {msg}{dot}",
                f"Both parties were paid according to OUTCOME {paid}.",
                f"The RECEIVER earned {earned[0]}, Participant 534 earned {earned[1]}.",
                writing,
            ]
            if k in after:
                lines.append(after[k])
            check(s, lines, seg)
            out.append(screen(*lines))
        return "\n\n".join(out)

    real = screen(
        'When you hit "Next" you will play The Choice Game with RED Player, Participant 534 - who you '
        "just learned about.",
        "Remember, in The Choice Game, you are BLUE Player.Participant 534 - who you just learned "
        "about - is RED Player.",
    )
    check(s, real.split("\n"), ("back to choice game - and dec and trust ?", "ben hon"))
    trust_q = "You are BLUE Player. What would you like to do?"
    check(s, [trust_q], ("back to choice game - and dec and trust ?", "ben hon"))
    stem_t = (
        "Before we tell you the outcomes associated with your choice, please answer the following "
        "questions about your partner, RED Player."
    )
    t_items = [
        "I am confident that my partner will return half the money.",
        "I am willing to make myself vulnerable to my partner.",
        "I trust my partner.",
    ]
    check(s, [stem_t, *t_items], ("back to choice game - and dec and trust ?", "ben hon"))
    stem_b = screen(
        "Please think carefully about RED Player, Participant 534 who you learned about.",
        "When you press NEXT, you will be asked to rate this person.",
        "Please indicate the extent to which you agree with the following statements about your "
        "partner, RED Player, (Participant 534) based on what you learned about his/her decisions in "
        "The Coin Flip Game.",
    )
    b_items = ["This person would not purposefully hurt others.", "This person is benevolent."]
    check(s, [*stem_b.split("\n"), *b_items], ("ben hon", "Verify choice"))
    ratings = [
        ("confident_return", "Confident", stem_t, t_items[0], t_items, AGREE),
        ("vulnerable", "Vulnerable", stem_t, t_items[1], t_items, AGREE),
        ("trust", "Trust", stem_t, t_items[2], t_items, AGREE),
        ("not_hurt_others", "NotHurtOthers", stem_b, b_items[0], b_items, AGREE),
        ("benevolent", "Benevolent", stem_b, b_items[1], b_items, AGREE),
    ]
    return {
        "shared": "\n\n".join(shared_parts),
        "arms": {0: "\n\n".join([rounds(True), real]), 1: "\n\n".join([rounds(False), real])},
        "trust_q": trust_q,
        "options": ("PASS $1", "KEEP $1"),
        "ratings": ratings,
    }


TEXTS = {
    "1a": study_1a,
    "1b": study_1b,
    "2": study_2,
    "3a": study_3a,
    "3b": study_3b,
    "4": study_4,
}


@cache
def texts(study: str) -> dict[str, Any]:
    return TEXTS[study]()


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------

SHEET = {k: f"Study {k}" for k in STUDIES}
N_ROWS = {"1a": 121, "1b": 257, "2": 293, "3a": 312, "3b": 974, "4": 457}
PASS_COL = {
    "1a": "Pass_1",
    "1b": "Pass_1",
    "2": "Pass1",
    "3a": "PASS_1",
    "3b": "Pass1",
    "4": "Trust1",
}
GENDER = {
    "1a": ("Male1", {1: "Male", 2: "Female"}),
    "1b": ("Male1", {1: "Male", 2: "Female"}),  # 3 = Prefer not to answer: blank
    "2": ("GenderP", {1: "Male", 2: "Female"}),
    "3a": ("1Male", {1: "Male", 2: "Female"}),
    "3b": ("Gender", {1: "Male", 0: "Female"}),
    "4": ("Gender", {1: "Male", 2: "Female"}),
}
EDUCATION = {
    1: "Some highschool or GED",
    2: "Graduated highschool",
    3: "Associate's degree",
    4: "Bachelor's degree from a community college",
    5: "Bachelor's degree from a 4-year college or university",
    6: "Masters degree or above",
}
DROPPED_3A = [57]

# Arm codes -> the sheet's condition values, asserted.
ARMS = {
    "1a": {0: {"Condition": "Plie"}, 1: {"Condition": "Honest"}},
    "1b": {0: {"Condition": "Plie"}, 1: {"Condition": "Honest"}},
    "2": {
        0: {"ChoiceSet": "Prosoc", "LieHelpsSelf1": 0, "Lie1": 1},
        1: {"ChoiceSet": "Prosoc", "LieHelpsSelf1": 0, "Lie1": 0},
        2: {"ChoiceSet": "MutBen", "LieHelpsSelf1": 1, "Lie1": 1},
        3: {"ChoiceSet": "MutBen", "LieHelpsSelf1": 1, "Lie1": 0},
    },
    "3a": {
        0: {"CONDITION": "Prosocial", "Lie": 1, "ProsocialOutcome": 1, "LiePsocial": "Plie"},
        1: {"CONDITION": "Prosocial", "Lie": 0, "ProsocialOutcome": 0, "LiePsocial": "Shonesty"},
        2: {"CONDITION": "Selfish", "Lie": 1, "ProsocialOutcome": 0, "LiePsocial": "SLie"},
        3: {"CONDITION": "Selfish", "Lie": 0, "ProsocialOutcome": 1, "LiePsocial": "Phonesty"},
    },
    "3b": {
        0: {"ConditionChoice": "PlieSet", "Condition": "ProsocialLie"},
        1: {"ConditionChoice": "PlieSet", "Condition": "SelfishHonesty"},
    },
    "4": {0: {"TG1": 1, "Plie1": 1}, 1: {"TG1": 1, "Plie1": 0}},
}
FACTORS = {
    "1a": ("sender_choice",),
    "1b": ("sender_choice",),
    "2": ("lie_type", "sender_choice"),
    "3a": ("payment_structure", "sender_choice"),
    "3b": ("sender_choice",),
    "4": ("sender_choice",),
}
FACTOR_VALUES = {
    "1a": {0: ("altruistic_lie",), 1: ("selfish_truth",)},
    "1b": {0: ("altruistic_lie",), 1: ("selfish_truth",)},
    "2": {
        0: ("prosocial", "lie"),
        1: ("prosocial", "truth"),
        2: ("mutually_beneficial", "lie"),
        3: ("mutually_beneficial", "truth"),
    },
    "3a": {
        0: ("altruistic_lie_or_selfish_truth", "lie"),
        1: ("altruistic_lie_or_selfish_truth", "truth"),
        2: ("selfish_lie_or_altruistic_truth", "lie"),
        3: ("selfish_lie_or_altruistic_truth", "truth"),
    },
    "3b": {0: ("altruistic_lie",), 1: ("selfish_truth",)},
    "4": {0: ("prosocial_lies_every_round",), 1: ("honest_every_round",)},
}


@cache
def sheets() -> dict[str, pd.DataFrame]:
    return pd.read_excel(XLSX, sheet_name=None)


_AGE = re.compile(r"^\s*(\d{1,3})\s*(?:\.|years?(?:\s+old)?|yrs)?\s*$", re.I)


def read_age(v: Any) -> int | None:
    if pd.isna(v):
        return None
    if isinstance(v, (int, float)):
        if float(v) != int(v):
            return None
        n = int(v)
    else:
        m = _AGE.match(str(v))
        if not m:
            return None
        n = int(m.group(1))
    return n if 18 <= n <= 99 else None


def read_years(v: Any) -> str | None:
    if pd.isna(v):
        return None
    try:
        x = float(str(v).strip())
    except ValueError:
        return None
    if x < 0:
        return None
    return str(int(x)) if x == int(x) else str(x)


def code_study(study: str) -> pd.DataFrame:
    d = sheets()[SHEET[study]].copy()
    assert len(d) == N_ROWS[study], (study, len(d))
    if study == "4":
        d["pid"] = [str(i + 1) for i in range(len(d))]
        assert d["random"].nunique() == 186
    else:
        assert d["ID"].is_unique
        d["pid"] = d["ID"].astype(int).astype(str)
    if study == "3a":
        bad = d[(d["CONDITION"] == "Selfish") & (d["Lie"] == 1) & (d["LiePsocial"] == "Phonesty")]
        assert bad["ID"].tolist() == DROPPED_3A, bad["ID"].tolist()
        d = d[~d["ID"].isin(DROPPED_3A)]
    d["arm"] = pd.NA
    for code, values in ARMS[study].items():
        mask = pd.Series(True, index=d.index)
        for col, val in values.items():
            mask &= d[col] == val
        assert d.loc[mask, "arm"].isna().all()
        d.loc[mask, "arm"] = code
    if study in ("3b", "4"):
        d = d[d["arm"].notna()]
    assert d["arm"].notna().all(), study
    if study == "3b":
        assert len(d) == 325
    if study == "4":
        assert len(d) == 262
    p = d[PASS_COL[study]]
    assert set(p.unique()) <= {0, 1}
    out = pd.DataFrame({"pid": d["pid"].values, "arm": d["arm"].astype(int).values})
    out["trust_choice"] = (2 - p.astype(int)).values  # 1 PASS, 2 KEEP
    for var, col, *_ in texts(study)["ratings"]:
        v = d[col]
        assert v.dropna().isin(range(1, 8)).all(), (study, col)
        out[var] = v.astype("Int64").values
    if study in ("1a", "1b"):
        rev = "SelfihsR" if study == "1a" else "SelfishR"
        assert (d["Selfish"] + d[rev] == 8).all()
    gcol, gmap = GENDER[study]
    g = d[gcol]
    allowed = set(gmap) | ({3} if study == "1b" else set()) | {pd.NA}
    assert set(g.dropna().astype(int)) <= allowed - {pd.NA}, (study, set(g.dropna()))
    out["gender"] = [None if pd.isna(v) else gmap.get(int(v)) for v in g]
    out["age"] = pd.array([read_age(v) for v in d["Age"]], dtype="Int64")
    if study == "3b":
        out["education"] = [None if pd.isna(v) else EDUCATION[int(v)] for v in d["Educ"]]
    if study in ("3b", "4"):
        out["work_experience_years"] = [read_years(v) for v in d["WorkX"]]
    return out.sort_values("pid", key=lambda s: s.astype(int)).reset_index(drop=True)


def data_file(study: str) -> Path:
    return RAW / f"{STUDY_ID}_study{study}.csv"


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------

TITLES = {
    "1a": "Prosocial lies: whether to pass $1 in a trust game to a partner who had just told you an "
    "altruistic lie or a selfish truth in a coin-flip game (MTurk)",
    "1b": "Prosocial lies: whether to pass $2 in a trust game to a partner seen telling someone else an "
    "altruistic lie or a selfish truth in a coin-flip game (US laboratory)",
    "2": "Prosocial lies: whether to pass lottery tickets in a trust game to a partner who told a "
    "prosocial or mutually beneficial lie, or the truth, in a coin-flip game (MTurk)",
    "3a": "Prosocial lies: whether to pass $2 in a trust game to a partner who lied or told the truth "
    "in a number game where lying was altruistic or selfish (US laboratory)",
    "3b": "Prosocial lies: whether to pass $1 in a trust game to a partner who told an altruistic lie "
    "or a selfish truth in a coin-flip game (MTurk)",
    "4": "Prosocial lies: whether to pass $1 in a trust game to a partner who told prosocial lies in "
    "four rounds of a coin-flip game, or was honest in all four (MTurk)",
}
WHO = {
    "1a": "Amazon Mechanical Turk, 121 people, everyone in the deposit",
    "1b": "laboratory, a city in the northeastern United States, 257 people, everyone in the deposit",
    "2": "Amazon Mechanical Turk, 293 people, everyone in the deposit",
    "3a": "laboratory, a city in the northeastern United States, 311 of the deposit's 312 (ID 57 "
    "left out: its condition columns disagree)",
    "3b": "Amazon Mechanical Turk, 325 of the deposit's 974: the two decided arms of the "
    "altruistic-lie payment structure. The selfish-lie structure's decided arms and both controls "
    "are not built: their screens are not in the deposited printout (the controls' only screens "
    "there contradict the article)",
    "4": "Amazon Mechanical Turk, 262 of the deposit's 457: the trust-game half (TG1 = 1). The "
    "Rely-or-Verify half is not built: the message each person was shown is not in the data",
}


def outcomes(study: str) -> list[dict[str, Any]]:
    t = texts(study)
    pas, keep = t["options"]
    out: list[dict[str, Any]] = [
        {
            "var": "trust_choice",
            "task_num": 0,
            "question": f'{t["trust_q"]} 1 means "{pas}"; 2 means "{keep}".',
            "scale": {"min": 1, "max": 2, "nominal": True},
        }
    ]
    for k, (var, _col, stem, item, items, labels) in enumerate(t["ratings"], start=1):
        lo, mid, hi = labels
        out.append(
            {
                "var": var,
                "task_num": k,
                "question": "\n".join(
                    [
                        stem,
                        *items,
                        f'Report only your answer for "{item}"'
                        + ("" if item.endswith(".") else "."),
                    ]
                ),
                "scale": {"min": 1, "max": 7, "min_label": lo, "max_label": hi, "mid_label": mid},
            }
        )
    return out


def notes(study: str) -> str:
    persona = "gender (Male, Female), age (typed, kept when a whole number of years 18-99)"
    if study == "3b":
        persona += ", education (six levels), work_experience_years (typed, kept when a number)"
    if study == "4":
        persona += ", work_experience_years (typed, kept when a number)"
    return (
        f"{PAPER}\n\nGENERATED by scripts/gen_osf_4bxg6.py; every judgement is in its docstring.\n\n"
        f"Study {study}: {WHO[study]}. INSTRUMENT: data/raw/{STUDY_ID}/Study {study} PLIES "
        "materials.pdf (the Qualtrics printout). The condition is what the respondent read before the "
        "trust decision, screen by screen, word-for-word; each arm carries its own display-logic "
        "variant. Left out: consent, ID entry, navigation and wait lines, every comprehension check "
        "with any reminder repeated on its page, and the decision-tree pictures with the sentence "
        "pointing to them (each restates the payoffs the text gives). Typography normalised (curly "
        "quotes, soft hyphens, bullets, spacing).\n\n"
        "WORDS ADDED: "
        + (
            "'You were then asked \"What is your choice?\", with the options Heads and Tails.' (the "
            "respondent's own Exercise 1 choice, narrated as asked; the answer is not in the data); "
            if study in ("1a", "1b")
            else ""
        )
        + (
            f"'{PICTURE}' before the words of the payoff table, which was a picture (read by eye); "
            if study == "3a"
            else ""
        )
        + "'Report only your answer for \"<statement>\"' after each rating screen.\n\n"
        "OUTCOMES. task 0 the trust decision (1 PASS, 2 KEEP, screen order; unordered); then the "
        "trust, confidence and benevolence ratings, 1-7 as the codebook codes them. Not built: the "
        "perceived-deception items and the recall checks (a check on the manipulation, answered by "
        "the condition), the open questions.\n\n"
        f"PERSONA. {persona}."
    )


def recipe(study: str) -> dict[str, Any]:
    t = texts(study)
    arms = []
    for code, text in t["arms"].items():
        arms.append(
            {
                "raw_values": {"arm": code},
                "condition_num": code,
                "factors": dict(zip(FACTORS[study], FACTOR_VALUES[study][code], strict=True)),
                "text": text,
            }
        )
    rejected: dict[str, str] = {}
    if study == "3b":
        rejected["measure_order"] = (
            "ChoiceFirst1, the trust decision before or after the ratings (counterbalanced). No row "
            "narrates the person's own earlier questions, so the order changes no row's text; the "
            "article reports no effect of order."
        )
    if study in ("3b", "4"):
        rejected["unbuilt_arms"] = WHO[study].split(". ", 1)[1]
    on_screen: dict[str, str] = {}
    joined = " ".join([t["shared"], *t["arms"].values()]).lower()
    if "randomly assigned" in joined:
        on_screen["randomly assigned"] = (
            "The games' own words on screen for every row that carries them (who is Player 1 or 2, "
            "who was SENDER or RECEIVER); they describe the game, not the arm."
        )
    condition: dict[str, Any] = {
        "source_vars": ["arm"],
        "factors": list(FACTORS[study]),
    }
    if rejected:
        condition["considered_and_rejected"] = rejected
    if on_screen:
        condition["on_screen_construction"] = on_screen
    condition["shared_context"] = t["shared"]
    condition["arms"] = arms
    persona_map = {"gender": "gender", "age": "age"}
    if study == "3b":
        persona_map["education"] = "education"
    if study in ("3b", "4"):
        persona_map["work_experience_years"] = "work_experience_years"
    return {
        "study_id": STUDY_ID,
        "experiment": f"study{study}",
        "source": "osf",
        "title": TITLES[study],
        "data_file": data_file(study).name,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes(study),
        "condition": condition,
        "outcomes": outcomes(study),
        "response_recode": {k: k for k in range(1, 8)},
        "missing_codes": [],
        "persona_map": persona_map,
    }


def recipe_path(study: str) -> Path:
    return RECIPES / f"{STUDY_ID}_study{study}.yaml"


def render(study: str) -> str:
    return yaml.safe_dump(recipe(study), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        for study in STUDIES:
            data = code_study(study)
            data.to_csv(data_file(study), index=False)
            print(f"wrote {data_file(study).relative_to(REPO)} ({len(data)} people)")
        return 0
    bad = 0
    for study in STUDIES:
        text, path = render(study), recipe_path(study)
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
