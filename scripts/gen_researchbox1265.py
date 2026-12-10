#!/usr/bin/env python3
"""Write recipes/researchbox1265_*.yaml: spend time to save money, or money to save time (12).

ResearchBox 1265, "Spend Time Save Money vs. Spend Money Save Time"
(https://researchbox.org/1265), mirrored on Zenodo as record 15039115, ResearchBox_1265.zip
(10.8 MB). CC BY 4.0 (the Zenodo record's licence, cc-by-4.0, and ResearchBox's terms for
every box). The paper: Trupia MG & Shaddy F, "No time to buy: Asking consumers to spend time
to save money is perceived as fairer than asking them to spend money to save time", Journal
of Consumer Psychology (2024), doi:10.1002/jcpy.1444, read from the copy UCLA Anderson
Review hosts (anderson-review.ucla.edu, J-Consum-Psychol-2024-Trupia.pdf); its Appendix S1
(Studies WA1-WA8) was not available. UCLA team (the consent screens name Franklin Shaddy and
UCLA). MTurk via CloudResearch (Studies 1-4, WA1, WA3, WA5, WA7, WA8), Prolific (Studies 5,
6, WA2), and UCLA students in a lab for a gift card (WA4; a BruinCard ID question), September
2022 to November 2023 (the data's StartDate). Dollars kept as the source has them.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

THE BOX. Fourteen sections: the paper's Studies 1-6 and supplemental Studies WA1-WA8. Each
has a Qualtrics survey PDF (Materials), an .xlsx data file, a codebook and an SPSS or Stata
script; no .qsf anywhere. The FILE names do not follow the paper's numbering (the paper's
Study 2 is "Study 5B", Study 3 is "Study 2", Study 4 is "Study 3", Study 5 is "Study 6",
Study 6 is "Study 5 - Moderation", WA4 is "Study 3 - Consequential", WA5 is "Study 8", WA7
is "Supplemental Study A5", WA8 is "Study 4"); the box's Table of Contents ties each file to
its section, and every recipe is named for the paper's section. In every study a person reads
about a firm that lets customers wait longer to pay less, or pay more to wait less, and rates
how fair it is (or chooses).

WHAT IS BUILT (recipe, the paper's study, the files):
- study1 (Study 1; Study 1A): "A company offers customers the option to [spend money to save
  time / spend time to save money]." Three ratings on the same screen: fair, acceptable,
  justifiable (1-7).
- study2 (Study 2; Study 5B): Lyft or Uber, at the airport, now lets customers wait 5 minutes
  more to save $5, or pay $5 more to save 5 minutes (2 x 2). Fairness (1-7) and a real choice
  between a $50 gift card for that company and a $20 Amazon gift card.
- study3 (Study 3; Study 2): sneakers, a restaurant or a salon (3 scenarios) offering the
  spend-time option, the spend-money option, or both as a numbered list ("baseline"), the
  list in either order; 12 arms between people. Fairness (1-7).
- study4 (Study 4; Study 3): an amusement park; spend time or spend money, and standing in line
  (high opportunity cost) or coming back later (low). Fairness (1-7).
- study5 (Study 5; Study 6): a ride-hailing company, spend time or spend money. Fairness, then
  (the next page, in random order, paper Table 5) the firm's motive (1-3) and eight items on
  customers' money and time: equality (1-7), spare money or time (-5 to +5), control (four
  agreement items, 1-7) and resource slack (1-10).
- study6 (Study 6; Study 5 - Moderation): the 24th Street Theatre, spend time or spend money,
  and either nothing more or a note that it is a not-for-profit (2 x 2). Fairness (1-7).
- wa1 (WA1; Pilot Study 1): a shoe company with two options, A and B, one spend-time and one
  spend-money, in either order; "Which option is most fair?" (1 Option A ... 7 Option B).
  Only the two SHOES arms (conditions 1 and 4): see NOT BUILT.
- wa2 (WA2; Pilot Study 2): a product, or a service; "Which of these options is fairer?",
  the two policies listed in the order each screen shows them.
- wa3 (WA3; Study 1B): Study 1's one sentence, then how the policy affects willingness to
  recommend, to purchase, and to pay (1 DECREASES ... 4 Neither ... 7 INCREASES).
- wa4 (WA4; Study 3 - Consequential): Uber and Lyft on ONE screen, one with each policy,
  four lists (which company has which policy, and which is described first); both fairness
  ratings and a real choice between a $50 Lyft and a $50 Uber gift card.
- wa5 (WA5; Study 8): sneakers; wait longer or take a lower-mileage version to pay $20 less,
  or pay $20 more to wait less or get a longer-lasting version (2 x 2). Fairness (1-7).
- wa7 (WA7; Supplemental Study A5): Study 3's sneakers; "You are planning to preorder ...
  Would you choose ...?" Yes or No.
- wa8 (WA8; Study 4): a tax preparation company, spend time or spend money, with or without
  "It is currently tax season, and accountants are very busy (i.e., working overtime)."
  Fairness (1-7).

NOT BUILT, AND WHY.
- WA6 (Dataset Retailers.xlsx): a coding of 105 retailers' websites by the authors. No
  respondents.
- WA1's salon and restaurant arms (conditions 2, 3, 5, 6; 214 rows): the columns cannot be
  tied to the screens. The survey PDF prints three blocks, "Product" (sneakers), "Service"
  (a salon) and "Hybrid" (a restaurant), with no export tags; the columns are p_, s_ and h_.
  The authors' Stata script labels conditions 2 and 5 (s_) "salon" and 3 and 6 (h_)
  "restaurant", as the block names suggest; the codebook says the opposite (s_ restaurant, h_
  salon, and condition 2 "restaurant"). The question wording is the same on every screen, so
  nothing in the data can decide it. The shoes arms (p_) are named alike in all three
  sources and are built.
- Pictures: none. Every stimulus in the box is words.
- Not outcomes: the comprehension checks ("In the previous scenario, which of the following
  was true?", Studies 1, 5, WA3; "Is the 24th Street Theatre a non-for-profit
  organization?", Study 6), whose answer is in the condition (CONVENTIONS, "Attention and
  recall checks are not outcomes"); the captcha, the numbers screen and the seven
  "Please respond truthfully" items; the pilots' political-leanings item (an instruction NOT
  to answer it); WA2's "Please briefly explain why you chose this option." (free text, and
  its screen narrates the person's own answer, "You chose: ${q://...}"); comments; the
  Timing questions (page timers, not shown).
- Dropped as survey mechanics: consent screens, "In this study, you will read a scenario and
  answer a few questions. That's it! ...", Study 2's "On the following page, you will read
  about a policy and evaluate it. ... You will also have a chance to win a gift card." (the
  choice question itself says one person will be chosen), WA4's "This study comprises
  several unrelated surveys" screens and its "Part 1: Consumer Survey" heading screen, and
  the completion codes.

THE WORDING. Read from each survey PDF's text layer (pdftotext), never typed: the page
footers ("Page 2 of 9") removed, lines joined with spaces, typography normalised (curly quotes
and apostrophes; Study 2's PDF prints "Uber's" with a straight apostrophe once and curly
elsewhere). Each element is cut out between its export tag and the next tag (or, in the three
PDFs with no tags, WA1, WA2 and Study 6, between its block heading and the question), and
every marker is asserted to occur exactly once. Where a fairness question's own element
carries the scenario (Studies 3, 4, 6, WA5, WA8), it is split at the question, asserted to
close the element. Where the scenario and the policy are separate elements on one screen
(Study 5, WA4) they are joined by a blank line. Scale end labels are the PDF's own ("1:Very
unfair", "Very unfair 1", "Option A is most fair"), with the number stripped; Study 5's -5 to
+5 items code -5 ... 5 as printed.

PARAGRAPHS (revised 10 Dec 2026 on the checker's finding; the first build ran each element
together as one paragraph). Paragraph breaks inside an element are read from the PDF's
geometry (pdftotext -bbox-layout; see _layout): a line ends its paragraph when the next
line's first word would have fitted after it, or, in the plain exports, when the next line
on the same page is set off by Qualtrics' paragraph spacing (a new pdftotext block). Neither
test is used to split across a page break unless the word would have fitted, so Study 2's
"(instead of 20 minutes) ..." continuing on the next page stays in its paragraph. A break
neither test shows is not made (the export tag printed before an element's first line can
hide one there). Every paragraph is asserted to be the PDF's own words, and a text that
occurs more than once (WA4's policies, in two lists each) must break the same way every time.
The checker's note that real breaks show as blank lines in pdftotext's plain output did not
hold for these PDFs (blank lines appear only around footers and option lists); the geometry
is what shows them. List items stay one per line: Study 3's baseline "1. Pay ..." / "2. Pay
..." and WA1's "Option A." / "Option B.", each asserted to begin a line in the PDF.

THE ASSIGNMENT. Each data file records the arm (condition, tradeoff_condition, Condition,
company), named in its codebook and used by the authors' scripts. Each arm also answers in
its own columns (Study 1's s_m_ / s_t_, Study 4's s_m_h_o ...), and for every kept person the
ONLY answered columns are their arm's (asserted, person by person): the recorded arm and the
answered screen agree. Study 3's tradeoff_condition does not say which baseline order a
person saw or which scenario; the answered column does (m_b_ lists the faster, dearer
option first, t_b_ the slower, cheaper one; each is the PDF's own tag), and it is asserted to
agree with tradeoff_condition. WA3's duplicate tags (rec and rec.0 ...) are tied to arms by
the authors' SPSS ("IF(condition="spend_time") recommend = rec.0") and by the codebook, and
asserted by the same agreement. Jev (scripts/recipe_prep.py) was NOT run: it is a paid call
with no approval, and it reads .sav/.dta, not .xlsx. Every assignment and persona column is
named in the codebooks.

CODES. Ratings are the codes the data holds (asserted within the PDF's printed codes). Choices
are coded in the order the screen lists the options, 1 first: Study 2 (1 the company's $50
card, 2 the $20 Amazon card; the data's 1/0), WA4 (1 Lyft, 2 Uber; the data's 1/0 mean "the
spend-time company", so the mapping flips with the list, codebook and PDF agree), WA7 (1 Yes,
2 No; the PDF codes Yes 1 in one arm and Yes 0 in the other), WA2 (1 the policy listed first
on that screen; the codebook's 1 is the spend-time policy, listed first for the product and
second for the service; the factor first_option says which is first). The PDF is a print
of the survey: it cannot show whether Qualtrics randomised the option order per person, and
the data records no order, so the listed order is the PDF's, not proven per person. WA1's
answers are stored as words at the ends and middle ("Option A
is most fair", "Options A and B are equally fair", "Option B is most fair") and digits
between; coded 1-7 as the codebook says, without the authors' reversal for conditions 4-6
(the row says which option is A). WA1's option_order names what Option A is, read from the
text and asserted: condition 1 ("Product TM First") offers the pay-$80-more option as A
(spend_money_first, the Stata's order 1, "pay to save time first"), condition 4 ("Product
MT First") the wait-to-pay-less option (spend_time_first). Fixed 10 Dec 2026 on the
checker's finding: the first build had the two names the wrong way round.

EXCLUSIONS. The authors' scripts, which apply each pre-registration: unfinished responses
out; the numbers screen not answered "THIRTY" ("TWENTY" in Study 3, WA5, WA7); any of the four
instructed items (bitten by a great white shark, No; are you a human, Yes; suffered a fatal
heart attack, No; been to the moon, No) answered wrongly, where asked; the comprehension check
answered wrongly (Studies 1, 5, WA3); the pilots' political-leanings item answered at all.
Study 6 keeps people who failed its non-profit check, as the paper's main analysis does
(pre-registered as a secondary analysis only). WA4 pre-registered none. Kept: study1 351,
study2 390, study3 976, study4 769, study5 358, study6 787, wa1 96 (shoes), wa2 152, wa3
327, wa4 198, wa5 799, wa7 200, wa8 764 (asserted; for Studies 1-6 these are the paper's Ns). Study 6
loses 16 of its 803 kept rows, who have no condition and no answer.

VERIFIED AGAINST. The paper, from the built rows (tests/test_gen_researchbox1265.py): every
N, % female, age mean and SD, and condition mean (and SD where printed) of Studies 1-6;
Study 1's t(349) = 3.26; Study 5's profit-seeking means (2.39, 2.64) and its control-over-time
difference (0.78, 0.54); WA7's 39% and 28% and its $168 and $166 revenue per customer.
Where the paper's figure is not a plain statistic of its own sample the test says so rather
than widening a tolerance: the age SDs are rounded twice (11.2247 printed 11.23); Study 3's
baseline mean (4.18) and Study 4's means are the ANOVA's estimated marginal means; Study 2's
"40%" and "26%" are COUNTS (40 of 196 and 26 of 194 chose the company's card; their odds
ratio is the text's 1.66); Study 6's 49% female is over the 803 its filters keep, 16 with no
condition (49.7% over the 787). WA1-WA5 and WA8: no printed figure held (Appendix S1 not
available); the authors' scripts are re-run on the raw deposit, independently of this file,
and agree with the built rows (WA4's N is the SPSS's 195; 3 of the 198 kept answered nothing).

PERSONA. Age (typed; outside 18-100 left blank, e.g. WA8's "1961" and WA5's "1") and gender,
labels from the PDF's choices: Male, Female, Other (codes 1-3 in each PDF and codebook; WA1's
data holds the words). No other demographics were asked.

    uv run python scripts/gen_researchbox1265.py --prep   # code the data
    uv run python scripts/gen_researchbox1265.py          # write the recipes
    uv run python scripts/gen_researchbox1265.py --check  # exit 1 if any recipe differs
"""

from __future__ import annotations

import argparse
import re
import subprocess
import xml.etree.ElementTree as ET
from collections.abc import Callable
from dataclasses import dataclass, field
from functools import cache
from itertools import pairwise
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "researchbox1265"
RAW = REPO / "data" / "raw" / STUDY_ID
BOX = RAW / "ResearchBox 1265"
MATERIALS = BOX / " Materials"
DATA = BOX / " Data"
RECIPES = REPO / "recipes"
LICENCE = (
    "CC BY 4.0: the Zenodo mirror's licence (record 15039115, cc-by-4.0) and ResearchBox's "
    'terms for every box ("All content posted to ResearchBox is under a CC By 4.0 License"). '
    "Read 10 Dec 2026."
)
PAPER = (
    'Trupia MG & Shaddy F, "No time to buy: Asking consumers to spend time to save money is '
    'perceived as fairer than asking them to spend money to save time", Journal of Consumer '
    'Psychology (2024), doi:10.1002/jcpy.1444. ResearchBox 1265, "Spend Time Save Money vs. '
    'Spend Money Save Time" (https://researchbox.org/1265; Zenodo record 15039115, '
    "ResearchBox_1265.zip)."
)

# ---------------------------------------------------------------------------
# The survey PDFs
# ---------------------------------------------------------------------------

_TYPO = {"\xa0": " ", "’": "'", "‘": "'", "“": '"', "”": '"', "\x0c": "", "—": "-", "–": "-"}
FOOTER = re.compile(r"^\s*Page \d+ of \d+\s*$")


class Pdf:
    """One survey PDF's text layer: its lines, and the lines joined into one string."""

    def __init__(self, name: str) -> None:
        self.path = MATERIALS / name
        out = subprocess.run(
            ["pdftotext", str(self.path), "-"], capture_output=True, text=True, check=True
        ).stdout
        for a, b in _TYPO.items():
            out = out.replace(a, b)
        self.lines = [ln.strip() for ln in out.splitlines() if ln.strip()]
        self.lines = [ln for ln in self.lines if not FOOTER.match(ln)]
        self.text = re.sub(r"\s+", " ", " ".join(self.lines)).strip()

    def once(self, marker: str) -> int:
        n = self.text.count(marker)
        assert n == 1, (self.path.name, marker, n)
        return self.text.index(marker)

    def between(self, start: str, end: str) -> str:
        """The text after `start` (dropped) up to `end` (dropped), both unique."""
        i = self.once(start) + len(start)
        j = self.once(end)
        assert j > i, (start, end)
        return self.text[i:j].strip()

    @property
    def layout(self) -> tuple[str, frozenset[int]]:
        """The text again, line by line from the coordinates, and where paragraphs start."""
        return _layout(self.path)

    def paragraphs(self, part: str) -> str:
        """`part` (flat, from `between`) with a blank line wherever a paragraph starts.

        `part` must occur in the layout text; if it occurs more than once (a policy
        repeated in another list), every occurrence must break in the same places.
        """
        flat, starts = self.layout
        found = [m.start() for m in re.finditer(re.escape(part), flat)]
        assert found, (self.path.name, part[:80])
        cuts = {tuple(s - o for s in sorted(starts) if o < s < o + len(part)) for o in found}
        assert len(cuts) == 1, (self.path.name, part[:80], cuts)
        out, last = [], 0
        for c in cuts.pop():
            assert part[c - 1] == " ", (part, c)
            out.append(part[last : c - 1])
            last = c
        out.append(part[last:])
        for para in out:  # every paragraph is the PDF's own words
            assert para and para in flat, para
        return "\n\n".join(out)

    def starts_line(self, marker: str) -> bool:
        return any(ln.startswith(marker) for ln in self.lines)

    def options(self, after: str, end: str) -> list[tuple[str, int]]:
        """A question's printed options, `o <label> (<code>)`, between two markers."""
        seg = self.between(after, end)
        return [(m.group(1).strip(), int(m.group(2))) for m in OPTION.finditer(seg)]


_XHTML = "{http://www.w3.org/1999/xhtml}"
SPACE = 3.0  # points: a space, at most (these PDFs' word gaps are 2.5-3)
SLACK = 2.0  # points: below the widest line, so a line that merely ran short is not a break


@cache
def _layout(path: Path) -> tuple[str, frozenset[int]]:
    """Every text line, in order (footers dropped), joined; where each paragraph starts.

    Read from pdftotext -bbox-layout's coordinates. A line ends its paragraph when either
    (a) the next line's first word would have fitted after it (its right edge, plus a space,
    plus that word's width, is short of the widest line less SLACK): a wrapped line had no
    room for it; or (b) in the plain Qualtrics exports (those that print "Start of Block:"),
    the next line on the same page is in a new pdftotext block, i.e. set off by the extra
    vertical space Qualtrics puts between paragraphs. (b) is not used across a page break,
    where every line starts a block, nor in the "Powered by Qualtrics" print previews (WA1,
    WA2, Study 6), whose blocks also split inside paragraphs. A break that neither shows is
    not made: such a line is joined, never split on a guess.
    """
    out = subprocess.run(
        ["pdftotext", "-bbox-layout", str(path), "-"], capture_output=True, text=True, check=True
    ).stdout
    root = ET.fromstring(re.sub(r"<!DOCTYPE[^>]*>", "", out))
    lines: list[tuple[str, float, float, tuple[int, int]]] = []  # text, right, first, block
    for pi, page in enumerate(root.iter(_XHTML + "page")):
        for bi, block in enumerate(page.iter(_XHTML + "block")):
            for ln in block.iter(_XHTML + "line"):
                words = list(ln.iter(_XHTML + "word"))
                text = " ".join(w.text or "" for w in words)
                for x, y in _TYPO.items():
                    text = text.replace(x, y)
                text = re.sub(r"\s+", " ", text).strip()
                if not text or FOOTER.match(text):
                    continue
                first = float(words[0].get("xMax", "0")) - float(words[0].get("xMin", "0"))
                lines.append((text, float(ln.get("xMax", "0")), first, (pi, bi)))
    flat = " ".join(t for t, _, _, _ in lines)
    export = "Start of Block:" in flat
    widest = max(x for _, x, _, _ in lines)
    starts, pos = [0], 0
    for (text, right, _, blk), (_, _, next_first, next_blk) in pairwise(lines):
        pos += len(text) + 1
        fits = right + SPACE + next_first < widest - SLACK
        gap = export and blk[0] == next_blk[0] and blk != next_blk
        if fits or gap:
            starts.append(pos)
    return flat, frozenset(starts)


OPTION = re.compile(r"(?<!\S)o ([^()]*?) \((-?\d+)\)")  # "o" alone: an option bullet


@cache
def pdf(name: str) -> Pdf:
    return Pdf(name)


def break_before(text: str, pdf_: Pdf, markers: list[str]) -> str:
    """A list item on its own line: each marker occurs once here and starts a line in the PDF.

    The item may already start a paragraph (its own block): a list keeps one line break.
    """
    for m in markers:
        assert text.count(m) == 1, (m, text)
        assert pdf_.starts_line(m), (pdf_.path.name, m)
        text = text.replace("\n\n" + m, "\n" + m).replace(" " + m, "\n" + m)
    return text


def split_question(element: str, question: str) -> str:
    """A question element that carries its scenario: the scenario, the question asserted last."""
    assert element.endswith(" " + question), (question, element[-80:])
    return element[: -len(question)].strip()


def ends(options: list[tuple[str, int]]) -> tuple[str, str, int, int]:
    """End labels of a printed scale, the number stripped ("1:Very unfair", "Very fair 7")."""
    (lo, a), (hi, b) = options[0], options[-1]

    def strip(label: str, code: int) -> str:
        label = re.sub(rf"^[+]?{code}:", "", label)
        label = re.sub(rf"\s*[+]?{code}$", "", label)
        return label.strip()

    return strip(lo, a), strip(hi, b), a, b


def scale(options: list[tuple[str, int]], mid: str | None = None) -> dict[str, Any]:
    lo, hi, a, b = ends(options)
    assert [c for _, c in options] == list(range(a, b + 1)), options
    out: dict[str, Any] = {"min": a, "max": b, "min_label": lo, "max_label": hi}
    if mid is not None:
        out["mid_label"] = mid
    return out


def seven(lo: str, hi: str) -> dict[str, Any]:
    return {"min": 1, "max": 7, "min_label": lo, "max_label": hi}


def nominal_question(question: str, options: list[str]) -> str:
    codes = "; ".join(f'{i} means "{o}"' for i, o in enumerate(options, 1))
    return f"{question} {codes}."


# ---------------------------------------------------------------------------
# Experiments
# ---------------------------------------------------------------------------


@dataclass
class Arm:
    code: int
    factors: dict[str, str]
    text: str
    cols: dict[str, str]  # outcome var -> the deposit's column for this arm
    recode: dict[str, dict[int, int]] = field(default_factory=dict)  # deposit code -> ours
    questions: dict[str, str] = field(default_factory=dict)  # per-arm wording


@dataclass
class Outcome:
    var: str
    question: str
    scale: dict[str, Any]


@dataclass
class Experiment:
    name: str
    paper: str  # "Study 1", "WA3"
    pdf: str
    xlsx: str
    title: str
    factors: list[str]
    arms: list[Arm]
    outcomes: list[Outcome]
    keep: Callable[[pd.DataFrame], pd.Series]
    arm_of: Callable[[pd.DataFrame], pd.Series]  # the recorded arm, as our code
    n: int
    notes: str
    extra_cols: list[str] = field(default_factory=list)  # other answer columns, never answered
    # Words of OURS appended (after a blank line) to the condition of every outcome after the
    # first: an earlier fixed screen narrated as asked, never as answered.
    narrate: str | None = None

    def all_cols(self) -> set[str]:
        return {c for a in self.arms for c in a.cols.values()} | set(self.extra_cols)


def instructed(df: pd.DataFrame) -> pd.Series:
    """The four instructed items the authors check, all answered correctly."""
    return (
        (df["att_check_4"] == 2)
        & (df["att_check_5"] == 1)
        & (df["att_check_6"] == 2)
        & (df["att_check_7"] == 2)
    )


FAIR = "How fair is this policy?"


def study1() -> Experiment:
    p = pdf("Study 1A - Qualtrics Survey.pdf")
    texts = {
        "spend_money": p.between("Q27 ", " s_m_fairness_1 "),
        "spend_time": p.between("Q1835 ", " s_t_fairness_1 "),
    }
    assert (
        texts["spend_time"] == "A company offers customers the option to spend time to save money."
    )
    qs = {}
    for k, nxt in (("1", "2"), ("2", "3")):
        q = p.between(f"s_m_fairness_{k} ", f" s_m_fairness_{nxt} ")
        assert q == p.between(f"s_t_fairness_{k} ", f" s_t_fairness_{nxt} ")
        qs[k] = q
    qs["3"] = p.between("s_m_fairness_3 ", " End of Block: spend_money")
    assert qs["3"] == p.between("s_t_fairness_3 ", " End of Block: spend_time")
    outcomes = []
    for k, var in (("1", "fair"), ("2", "acceptable"), ("3", "justifiable")):
        q = qs[k]
        question = q[: q.index("?") + 1]
        opts = [(m.group(1), int(m.group(2))) for m in OPTION.finditer(q)]
        outcomes.append(Outcome(var, question, scale(opts)))
    assert [o.question for o in outcomes] == [
        "How fair is this policy?",
        "How acceptable is this policy?",
        "How justifiable is this policy?",
    ]
    arms = [
        Arm(
            1,
            {"tradeoff": "spend_time"},
            texts["spend_time"],
            {o.var: f"s_t_fairness_{i}" for i, o in enumerate(outcomes, 1)},
        ),
        Arm(
            2,
            {"tradeoff": "spend_money"},
            texts["spend_money"],
            {o.var: f"s_m_fairness_{i}" for i, o in enumerate(outcomes, 1)},
        ),
    ]
    return Experiment(
        name="study1",
        paper="Study 1",
        pdf=p.path.name,
        xlsx="Study 1A - dataset.xlsx",
        title="A company offers customers the option to spend time to save money, or money to "
        "save time: how fair, acceptable and justifiable (Study 1)",
        factors=["tradeoff"],
        arms=arms,
        outcomes=outcomes,
        keep=lambda df: (
            (df["Finished"] == 1)
            & (df["numbers-entry"] == "THIRTY")
            & (
                ((df["condition"] == "spend_money") & (df["comprehension_check"] == 1))
                | ((df["condition"] == "spend_time") & (df["comprehension_check"] == 2))
            )
            & instructed(df)
        ),
        arm_of=lambda df: df["condition"].map({"spend_time": 1, "spend_money": 2}),
        n=351,
        notes="Study 1 (AsPredicted #140555), MTurk via CloudResearch, August 2023. Two arms "
        "between people, one sentence each, no numbers. Three ratings on the scenario's "
        "screen (fair, acceptable, justifiable; 1-7), one row each.",
    )


def study2() -> Experiment:
    p = pdf("Study 5B - Qualtrics Survey.pdf")
    arms, n = [], 0
    for co, name in (("lyft", "Lyft"), ("uber", "Uber")):
        for tr, tag, end in (
            ("spend_time", "t_m", f" End of Block: {co}_spend_time"),
            ("spend_money", "m_t", f" End of Block: {co}_spend_money"),
        ):
            n += 1
            text = p.between(f"{co}_{tag}_scenario ", f" {co}_{tag}_fairness ")
            assert text.startswith(f"{name} is a ride-hailing service"), text
            seg = p.between(f"{co}_{tag}_fairness ", f" {co}_{tag}_choice ")
            fair_q = seg[: seg.index(" o ")]
            assert fair_q == f"How fair is {name}'s new policy?", fair_q
            fair_opts = [(m.group(1), int(m.group(2))) for m in OPTION.finditer(seg)]
            cseg = p.between(f"{co}_{tag}_choice ", end)
            choice_q = cseg[: cseg.index(" o ")]
            copts = [(m.group(1), int(m.group(2))) for m in OPTION.finditer(cseg)]
            assert copts == [
                (f"I would prefer to receive a $50 {name} gift card", 1),
                ("I would prefer to receive a $20 Amazon gift card", 0),
            ], copts
            arms.append(
                Arm(
                    n,
                    {"tradeoff": tr, "company": co},
                    text,
                    {"fairness": f"{co}_{tag}_fairness", "choice": f"{co}_{tag}_choice"},
                    recode={"choice": {1: 1, 0: 2}},
                    questions={
                        "fairness": fair_q,
                        "choice": nominal_question(choice_q, [o for o, _ in copts]),
                    },
                )
            )
            assert scale(fair_opts) == seven("Very unfair", "Very fair")
    outcomes = [
        Outcome("fairness", arms[0].questions["fairness"], seven("Very unfair", "Very fair")),
        Outcome("choice", arms[0].questions["choice"], {"min": 1, "max": 2, "nominal": True}),
    ]
    by = {(a.factors["company"], a.factors["tradeoff"]): a.code for a in arms}
    return Experiment(
        name="study2",
        paper="Study 2",
        pdf=p.path.name,
        xlsx="Study 5B - dataset.xlsx",
        title="Lyft or Uber lets airport riders wait 5 minutes more to save $5, or pay $5 more "
        "to save 5 minutes: how fair, and a $50 card for it or a $20 Amazon card (Study 2)",
        factors=["tradeoff", "company"],
        arms=arms,
        outcomes=outcomes,
        keep=lambda df: (df["Finished"] == 1) & (df["numbers_entry"] == "THIRTY") & instructed(df),
        arm_of=lambda df: pd.Series(
            [by.get((c, t)) for c, t in zip(df["company"], df["condition"], strict=True)],
            index=df.index,
        ),
        n=390,
        notes="Study 2 (AsPredicted #140314), MTurk via CloudResearch, August 2023. 2 x 2 "
        "between people: Lyft or Uber, and its new spend-time or spend-money airport policy. "
        "Fairness (1-7), then on the same screen a real choice (one person was paid): 1 the "
        "company's $50 gift card, 2 a $20 Amazon gift card (the data's 1 and 0). Each arm's "
        "questions name its company, as the screen did.",
    )


SCEN3 = {"sneakers": "sneakers", "restaurant": "rest", "salon": "salon"}


def study3() -> Experiment:
    p = pdf("Study 2 - Qualtrics Survey.pdf")
    arms, n = [], 0
    blocks = {
        ("spend_time", "none"): ("s_t_{s}", "End of Block: spend time {S}"),
        ("spend_money", "none"): ("s_m_{s}", "End of Block: spend money {S}"),
        ("baseline", "faster_option_first"): ("m_b_{s}", "End of Block: baseline 1 {S}"),
        ("baseline", "cheaper_option_first"): ("t_b_{s}", "End of Block: baseline 2 {S}"),
    }
    for scen, s in SCEN3.items():
        for (tr, order), (tag, end) in blocks.items():
            n += 1
            col = tag.format(s=s)
            el = p.between(col + " ", " " + end.format(S=scen))
            q_end = el.index(" o 1:")
            opts = [(m.group(1), int(m.group(2))) for m in OPTION.finditer(el)]
            assert scale(opts) == seven("Not at all fair", "Very fair"), opts
            text = split_question(el[:q_end], FAIR)
            if tr == "baseline":
                text = break_before(text, p, ["1. Pay", "2. Pay"])
            arms.append(
                Arm(
                    n,
                    {"tradeoff": tr, "scenario": scen, "option_order": order},
                    text,
                    {"fairness": col},
                )
            )
    tr_code = {"spend_time": "spend_time", "spend_money": "spend_money", "baseline": "baseline"}
    cols = {a.cols["fairness"]: a.code for a in arms}

    def arm_of(df: pd.DataFrame) -> pd.Series:
        answered = df[list(cols)].notna()
        assert (answered.sum(axis=1) == 1).all()
        code = answered.idxmax(axis=1).map(cols)
        recorded = code.map({a.code: tr_code[a.factors["tradeoff"]] for a in arms})
        assert (recorded == df["tradeoff_condition"]).all(), "answered screen vs tradeoff_condition"
        return code

    return Experiment(
        name="study3",
        paper="Study 3",
        pdf=p.path.name,
        xlsx="Study 2 - Dataset.xlsx",
        title="Sneakers, a restaurant or a salon lets customers wait longer to pay less, pay "
        "more to wait less, or choose either from a list: how fair (Study 3)",
        factors=["tradeoff", "scenario", "option_order"],
        arms=arms,
        outcomes=[Outcome("fairness", FAIR, seven("Not at all fair", "Very fair"))],
        keep=lambda df: (df["Finished"] == 1) & (df["screen"] == "TWENTY") & instructed(df),
        arm_of=arm_of,
        n=976,
        notes="Study 3 (AsPredicted #141337), MTurk via CloudResearch, August 2023. 3 (trade-off: "
        "spend time, spend money, baseline) x 3 (sneakers, restaurant, salon) between people; "
        "the baseline lists both options, in one of two orders (its own block, m_b_ faster "
        "option first, t_b_ cheaper first), so 12 arms. The arm is the one answered column, "
        "asserted to agree with tradeoff_condition. Fairness, 1-7.",
    )


def study4() -> Experiment:
    p = pdf("Study 3 - Qualtrics Survey.pdf")
    spec = [  # the authors' condition code, factors, tag, block end
        (1, "spend_money", "high", "s_m_h_o", "Spend money save time - High opportunity cost"),
        (2, "spend_time", "high", "s_t_h_o", "Spend time save money - High opportunity cost"),
        (3, "spend_money", "low", "s_m_l_o", "Spend money save time - Low opportunity cost"),
        (4, "spend_time", "low", "s_t_l_o", "Spend time save money - Low opportunity cost"),
    ]
    arms = []
    for code, tr, oc, tag, block in spec:
        el = p.between(tag + " ", " End of Block: " + block)
        opts = [(m.group(1), int(m.group(2))) for m in OPTION.finditer(el)]
        assert scale(opts) == seven("Not at all fair", "Very fair"), opts
        text = split_question(el[: el.index(" o 1:")], FAIR)
        arms.append(Arm(code, {"tradeoff": tr, "opportunity_cost": oc}, text, {"fairness": tag}))
    return Experiment(
        name="study4",
        paper="Study 4",
        pdf=p.path.name,
        xlsx="Study 3 - dataset.xlsx",
        title="An amusement park lets customers wait longer to pay $10 less, or pay $10 more to "
        "wait less, standing in line or coming back later: how fair (Study 4)",
        factors=["tradeoff", "opportunity_cost"],
        arms=arms,
        outcomes=[Outcome("fairness", FAIR, seven("Not at all fair", "Very fair"))],
        keep=lambda df: (df["Finished"] == 1) & (df["numbers_entry"] == "THIRTY") & instructed(df),
        arm_of=lambda df: df["condition"],
        n=769,
        notes="Study 4 (AsPredicted #141454), MTurk via CloudResearch, August 2023. 2 (spend "
        "time, spend money) x 2 (stand in line for the show: high opportunity cost; come back "
        "later, free to do what they want: low) between people; condition codes 1-4 as the "
        "codebook and SPSS say. Fairness, 1-7.",
    )


def study5() -> Experiment:
    p = pdf("Study 6 - Qualtrics Survey.pdf")
    arms = []
    for code, tr, tag, block in (
        (1, "spend_time", "t_m", "Wait to save money"),
        (2, "spend_money", "m_t", "Pay to save time"),
    ):
        scen = p.between(f"{tag}_scenario ", f" {tag}_fairness ")
        el = p.between(f"{tag}_fairness ", f" End of Block: {block}")
        opts = [(m.group(1), int(m.group(2))) for m in OPTION.finditer(el)]
        assert scale(opts) == seven("Very unfair", "Very fair"), opts
        policy = split_question(el[: el.index(" o ")], FAIR)
        arms.append(
            Arm(code, {"tradeoff": tr}, f"{scen}\n\n{policy}", {"fairness": f"{tag}_fairness"})
        )
    outcomes = [Outcome("fairness", FAIR, seven("Very unfair", "Very fair"))]
    # The next page's measures, in the PDF's block order (presented in random order).
    single = [
        ("profit_motive", "End of Block: Profit Motive"),
        ("money_equality_distr", "End of Block: Equality of distribution of money #R3"),
        ("time_equality_distr", "End of Block: Equality of distribution of time #R3"),
        ("spare_money", "End of Block: Spare money (Zauberman & Lynch, 2005)"),
        ("spare_time", "End of Block: Spare time (Zauberman & Lynch, 2005)"),
        ("time_resource_slack", "End of Block: Time Resource Slack (Zauberman & Lynch, 2005)"),
        ("money_resource_slack", "End of Block: Money Resource Slack (Zauberman & Lynch, 2005)"),
    ]
    for var, end in single:
        el = p.between(var + " ", " " + end)
        q = el[: el.index(" o ")]
        opts = [(m.group(1), int(m.group(2))) for m in OPTION.finditer(el)]
        outcomes.append(Outcome(var, q, scale(opts)))
    for res in ("money", "time"):
        el = p.between(f"{res}_control ", f" End of Block: Control over {res} #R1")
        stem = "Please rate the extent to which you agree with the following statements:"
        assert el.startswith(stem)
        # the grid's column heads (their order in the text layer is the layout's, not the
        # screen's): each of the seven, with its code, once
        heads = [
            "Strongly disagree (1)",
            "Disagree (2)",
            "Somewhat disagree (3)",
            "Neither agree nor disagree (4)",
            "Somewhat agree (5)",
            "Agree (6)",
            "Strongly agree (7)",
        ]
        for h in heads:
            assert len(re.findall(rf"(?<![A-Za-z]){re.escape(h)}", el)) == 1, (res, h)
        items = re.findall(r"(In general, [^()]+?\.) \((\d)\)", el)
        assert [k for _, k in items] == ["1", "2"], items
        for stmt, k in items:
            outcomes.append(
                Outcome(
                    f"{res}_control_{k}",
                    f"{stem} {stmt.strip()}",
                    {
                        "min": 1,
                        "max": 7,
                        "min_label": "Strongly disagree",
                        "max_label": "Strongly agree",
                        "mid_label": "Neither agree nor disagree",
                    },
                )
            )
    order = [
        "fairness",
        "profit_motive",
        "money_equality_distr",
        "time_equality_distr",
        "spare_money",
        "spare_time",
        "money_control_1",
        "money_control_2",
        "time_control_1",
        "time_control_2",
        "time_resource_slack",
        "money_resource_slack",
    ]
    outcomes.sort(key=lambda o: order.index(o.var))
    for a in arms:
        for o in outcomes[1:]:
            a.cols[o.var] = o.var
    return Experiment(
        name="study5",
        paper="Study 5",
        pdf=p.path.name,
        xlsx="Study 6 - dataset.xlsx",
        title="A ride-hailing company lets airport riders wait 5 minutes more to save $5, or pay "
        "$5 more to save 5 minutes: how fair, and what its customers and owners are like "
        "(Study 5)",
        factors=["tradeoff"],
        arms=arms,
        outcomes=outcomes,
        keep=lambda df: (
            (df["Finished"] == 1)
            & (df["numbers_entry"] == "THIRTY")
            & instructed(df)
            & (
                ((df["condition"] == 1) & (df["comprehension_check"] == 2))
                | ((df["condition"] == 2) & (df["comprehension_check"] == 1))
            )
        ),
        arm_of=lambda df: df["condition"],
        n=358,
        narrate=f'You were asked "{FAIR}"',
        notes="Study 5 (AsPredicted #145447), Prolific, October 2023. Two arms between people. "
        "The scenario and the policy are two elements of one screen (a blank line between "
        "them); the policy's element ends with the fairness question. Then, on the next page "
        "and in random order (the paper, Table 5; the order was not recorded, so no row "
        "names another), the firm's motive (1-3) and eight items on its customers' money and "
        "time. Fairness was asked first, on the scenario's own screen, of everyone, so each of "
        "those ten rows carries the scenario, then a sentence of OURS narrating it as asked "
        f"(CONVENTIONS, repeated measures), word-for-word: 'You were asked \"{FAIR}\"'; never "
        "the person's answer. Then its own question. The two control blocks "
        "are grids of two statements under one stem; each row is the stem and its own "
        "statement. The spare money and spare time items run from -5 to +5, coded -5 to 5 "
        "as the PDF prints. The ride-hailing wording differs between the arms as the PDF "
        'has it ("A ride-hailing service company" in one, "A ride-hailing company" in the '
        "other).",
    )


def study6() -> Experiment:
    p = pdf("Study 5 - Moderation - Qualtrics Survey.pdf")
    q = "How fair is the above policy?"
    spec = [  # code, tradeoff, nonprofit, heading, column, next marker
        (1, "spend_time", "baseline", "Wait to save money - Baseline", "B_t_m_fairness"),
        (2, "spend_time", "nonprofit", "Wait to save money - Non-profit", "NP_t_m_fairness"),
        (3, "spend_money", "baseline", "Pay to save time - Baseline", "B_m_t_fairness"),
        (4, "spend_money", "nonprofit", "Pay to save time - Non-profit", "NP_m_t_fairness"),
    ]
    arms = []
    nxt = [s[3] for s in spec[1:]] + ["Is the 24th Street Theatre a non-for-profit"]
    for (code, tr, npf, head, col), end in zip(spec, nxt, strict=True):
        el = p.between(head + " ", " " + end + " ")
        if end == nxt[-1]:  # a page break falls inside the last scale
            assert el.count(" 1 conclusion 2 ") == 1
            el = el.replace(" 1 conclusion 2 ", " 1 2 ")
        assert el.endswith(q + " Very unfair 1 2 3 4 5 6 Very fair 7"), el[-80:]
        text = split_question(el[: el.index(q) + len(q)], q)
        arms.append(Arm(code, {"tradeoff": tr, "organisation": npf}, text, {"fairness": col}))
    return Experiment(
        name="study6",
        paper="Study 6",
        pdf=p.path.name,
        xlsx="Study 5 - Moderation - dataset.xlsx",
        title="A theatre lets customers wait longer in line to pay half, or pay double to wait "
        "half as long, said or not to be a not-for-profit: how fair (Study 6)",
        factors=["tradeoff", "organisation"],
        arms=arms,
        outcomes=[Outcome("fairness", q, seven("Very unfair", "Very fair"))],
        keep=lambda df: (df["Finished"] == 1) & (df["numbers_entry"] == "THIRTY"),
        arm_of=lambda df: df["condition"],
        n=787,
        notes="Study 6 (AsPredicted #122904), Prolific, February 2023. 2 (spend time, spend "
        "money) x 2 (nothing more, or a paragraph saying the theatre is a not-for-profit, "
        "set off as its own paragraph as the PDF shows) between people; condition codes 1-4 "
        "as the codebook says, each answered column asserted to agree. The PDF prints no "
        "export tags or codes; the scale is printed 1-7 between its two labels. Fairness, "
        "1-7. The non-profit check is not an outcome and not an exclusion here, as in the "
        "paper's main analysis.",
    )


WA1_CODES = {
    "Option A is most fair": 1,
    2: 2,
    3: 3,
    "Options A and B are equally fair": 4,
    5: 5,
    6: 6,
    "Option B is most fair": 7,
}


def wa1() -> Experiment:
    p = pdf("Pilot Study 1 - Pilot Study 1 - Qualtrics Survey.pdf")
    q = "Which option is most fair?"
    tail = "Option A is most fair 2 3 Options A and B are equally fair 5 6 Option B is most fair"
    arms = []
    for code, order, head, end, col in (
        (1, "spend_money_first", "Product TM First", "Service TM First", "p_tm_first_fairness"),
        (4, "spend_time_first", "Product MT First", "Service MT First", "p_mt_first_fairness"),
    ):
        el = p.between(head + " ", " " + end + " ")
        assert el.endswith(f"{q} {tail}"), el[-120:]
        text = el[: -len(tail)].strip()
        text = split_question(text, q)
        text = break_before(text, p, ["Option A. All", "Option B. All"])
        # the factor names what Option A is, read from the text: paying $80 more to get the
        # sneakers sooner (spend money to save time), or waiting to pay $80 less
        option_a = text[text.index("Option A.") : text.index("Option B.")]
        money_first = "pay $80 more" in option_a and "pay $80 less" not in option_a
        assert order == ("spend_money_first" if money_first else "spend_time_first"), order
        arms.append(Arm(code, {"option_order": order}, text, {"fairness": col}))
    return Experiment(
        name="wa1",
        paper="WA1",
        pdf=p.path.name,
        xlsx="Pilot Study 1 - Pilot Study 1 - dataset.xlsx",
        title="A shoe company could let customers pay $80 more to get sneakers a month sooner, or "
        "wait a month to pay $80 less: which option is most fair (Study WA1, pilot)",
        factors=["option_order"],
        arms=arms,
        outcomes=[
            Outcome(
                "fairness",
                q,
                {
                    "min": 1,
                    "max": 7,
                    "min_label": "Option A is most fair",
                    "max_label": "Option B is most fair",
                    "mid_label": "Options A and B are equally fair",
                },
            )
        ],
        keep=lambda df: (
            df["Finished"].eq(True)  # stored as booleans
            & (df["numbers-entry"] == "THIRTY")
            & df["political_leanings"].isna()
            & df["condition"].isin([1, 4])
        ),
        arm_of=lambda df: df["condition"],
        n=96,
        notes="Supplemental Study WA1 (pilot, not pre-registered), MTurk, September 2022. The "
        "deposit has six arms, three scenarios x which option is A; only the two sneakers "
        "arms are built (the salon and restaurant columns cannot be tied to their screens: "
        "the authors' Stata script and the codebook disagree, see the generator). Answers "
        "stored as the scale's words at 1, 4 and 7 and digits between, coded 1-7 as the "
        "codebook says, NOT reversed for the order (the row says which option is A).",
        extra_cols=[
            "s_tm_first_fairness",
            "h_tm_first_fairness",
            "s_mt_first_fairness",
            "h_mt_first_fairness",
        ],
    )


def wa2() -> Experiment:
    p = pdf("Pilot Study 2 - Pilot Study 2 - Qualtrics Survey.pdf")
    q = "Which of these options is fairer?"
    time_opt = "Allow customers to spend time waiting to save money"
    money_opt = "Allow customers to spend money to save time waiting"
    arms = []
    for code, scen, head, col, listed in (
        (1, "product", "Product Scenario", "p_fairness", [time_opt, money_opt]),
        (2, "service", "Service Scenario", "s_fairness", [money_opt, time_opt]),
    ):
        first = "spend_time" if listed[0] == time_opt else "spend_money"
        el = p.between(head + " ", " You chose: ${q://QID" + ("1911" if code == 1 else "1968"))
        assert el.endswith(f"{q} {listed[0]} {listed[1]}"), el
        text = split_question(el[: el.index(q) + len(q)], q)
        # the codebook: 1 = the spend-time policy, 0 = the spend-money policy
        recode = {1: listed.index(time_opt) + 1, 0: listed.index(money_opt) + 1}
        arms.append(
            Arm(
                code,
                {"scenario": scen, "first_option": first},
                text,
                {"choice": col},
                recode={"choice": recode},
                questions={"choice": nominal_question(q, listed)},
            )
        )
    return Experiment(
        name="wa2",
        paper="WA2",
        pdf=p.path.name,
        xlsx="Pilot Study 2 - Pilot Study 2 - dataset.xlsx",
        title="Customers wait and pay different amounts for a product, or a service: is it "
        "fairer to let them spend time to save money, or money to save time (Study WA2, pilot)",
        factors=["scenario", "first_option"],
        arms=arms,
        outcomes=[
            Outcome("choice", arms[0].questions["choice"], {"min": 1, "max": 2, "nominal": True})
        ],
        keep=lambda df: (
            (df["Finished"] == 1)
            & (df["numbers-entry"] == "THIRTY")
            & df["political_leanings"].isna()
        ),
        arm_of=lambda df: df["Condition"],
        n=152,
        notes="Supplemental Study WA2 (pilot, not pre-registered), Prolific, October 2022. Two "
        "arms between people, a product or a service; the two policies are listed in a "
        "different order on each screen, as the PDF prints them (factor first_option: the "
        "product screen lists the spend-time policy first, the service screen the "
        "spend-money policy), and each row codes 1 the policy listed first on its screen "
        "(the codebook's 1 is the spend-time policy). The PDF is a print of the survey and "
        "cannot show whether Qualtrics randomised the option order per person; the data "
        "records no order. The "
        "explanation that followed (free text, and a screen narrating the person's own "
        "choice) is not built.",
    )


def wa3() -> Experiment:
    p = pdf("Study 1B - Qualtrics Survey.pdf")
    # tags repeat across the two blocks: cut each block first
    blocks = {
        "spend_money": p.between("Start of Block: spend_money ", " End of Block: spend_money"),
        "spend_time": p.between("Start of Block: spend_time ", " End of Block: spend_time"),
    }
    outcomes: list[Outcome] = []
    arm_text = {}
    for tr, blk in blocks.items():
        tag = "Q27 " if tr == "spend_money" else "Q1835 "
        assert blk.startswith(tag)
        arm_text[tr] = blk[len(tag) : blk.index(" rec How does")]
        parts = re.split(r" (rec|purch|wtp) (?=How does)", " " + blk[blk.index(" rec How") :])
        qs = {parts[i]: parts[i + 1] for i in range(1, len(parts), 2)}
        found = []
        for var in ("rec", "purch", "wtp"):
            el = qs[var]
            question = el[: el.index(" o ")]
            opts = [(m.group(1), int(m.group(2))) for m in OPTION.finditer(el)]
            assert [c for _, c in opts] == list(range(1, 8)), opts
            assert opts[3] == ("4:Neither", 4)
            found.append(Outcome(var, question, scale(opts, mid="Neither")))
        if outcomes:
            assert [(o.question, o.scale) for o in found] == [
                (o.question, o.scale) for o in outcomes
            ]
        outcomes = found
    arms = [
        Arm(
            1,
            {"tradeoff": "spend_time"},
            arm_text["spend_time"],
            {v: f"{v}.0" for v in ("rec", "purch", "wtp")},
        ),
        Arm(
            2,
            {"tradeoff": "spend_money"},
            arm_text["spend_money"],
            {v: v for v in ("rec", "purch", "wtp")},
        ),
    ]
    return Experiment(
        name="wa3",
        paper="WA3",
        pdf=p.path.name,
        xlsx="Study 1B - dataset.xlsx",
        title="A company offers customers the option to spend time to save money, or money to "
        "save time: does it change willingness to recommend, buy and pay (Study WA3)",
        factors=["tradeoff"],
        arms=arms,
        outcomes=outcomes,
        keep=lambda df: (
            (df["Finished"] == 1)
            & (df["numbers_entry"] == "THIRTY")
            & instructed(df)
            & (
                ((df["condition"] == "spend_money") & (df["comprehension_check"] == 1))
                | ((df["condition"] == "spend_time") & (df["comprehension_check"] == 2))
            )
        ),
        arm_of=lambda df: df["condition"].map({"spend_time": 1, "spend_money": 2}),
        n=327,
        notes="Supplemental Study WA3 (AsPredicted #144282), MTurk via CloudResearch, September "
        "2023. Study 1's two sentences; three questions on the same screen, 1 DECREASES ... "
        "4 Neither ... 7 INCREASES. The two blocks share export tags; the data's rec, purch, "
        "wtp are the spend-money block and rec.0, purch.0, wtp.0 the spend-time block (the "
        "codebook and the SPSS; asserted by which columns each recorded arm answered).",
    )


def wa4() -> Experiment:
    p = pdf("Study 3 - Consequential - Study 3 - Consequential - Qualtrics Survey.pdf")
    heads = {
        1: "List 1 - Lyft wait to save money vs. Uber spend money to save time",
        2: "List 2 - Lyft spend money to save time vs. Uber wait to save money",
        3: "List 3 - Uber spend money to save time vs. Lyft wait to save money",
        4: "List 4 - Uber wait to save money vs. Lyft spend money to save time",
    }
    lyft_time = {1: True, 2: False, 3: True, 4: False}
    arms = []
    choice_q = None
    for k, head in heads.items():
        blk = p.between(f"Start of Block: {head} ", f" End of Block: {head}")
        first, second = ("lyft", "uber") if k in (1, 2) else ("uber", "lyft")
        scen = blk[len(f"list{k}_scenario ") : blk.index(f" {first} {first.capitalize()} now")]
        assert blk.startswith(f"list{k}_scenario ")
        p1 = blk[
            blk.index(f" {first} {first.capitalize()} now") + len(first) + 2 : blk.index(
                f" {second} {second.capitalize()} now"
            )
        ]
        p2 = blk[
            blk.index(f" {second} {second.capitalize()} now") + len(second) + 2 : blk.index(
                f" list{k}_{first}_fairness "
            )
        ]
        text = f"{scen}\n\n{p1.strip()}\n\n{p2.strip()}"
        qs = {}
        seg_first = blk[
            blk.index(f"list{k}_{first}_fairness ") : blk.index(f" list{k}_{second}_fairness ")
        ]
        seg_second = blk[blk.index(f"list{k}_{second}_fairness ") : blk.index(f" list{k}_choice ")]
        for co, seg in ((first, seg_first), (second, seg_second)):
            body = seg[len(f"list{k}_{co}_fairness ") :]
            assert (
                body
                == f"How fair is {co.capitalize()}'s new policy? o Very unfair 1 (1) o 2 (2) o 3 (3) o 4 (4) o 5 (5) o 6 (6) o Very fair 7 (7)"
            ), body
            qs[co] = body[: body.index("?") + 1]
        cseg = blk[blk.index(f"list{k}_choice ") + len(f"list{k}_choice ") :]
        q = cseg[: cseg.index(" o ")]
        assert choice_q in (None, q)
        choice_q = q
        copts = [(m.group(1), int(m.group(2))) for m in OPTION.finditer(cseg)]
        spend_time_card = 1
        assert copts == [
            ("Lyft gift card", spend_time_card if lyft_time[k] else 0),
            ("Uber gift card", 0 if lyft_time[k] else spend_time_card),
        ], copts
        lyft_tr = "spend_time" if lyft_time[k] else "spend_money"
        arms.append(
            Arm(
                k,
                {"lyft_policy": lyft_tr, "described_first": first},
                text,
                {
                    "lyft_fairness": f"list{k}_lyft_fairness",
                    "uber_fairness": f"list{k}_uber_fairness",
                    "choice": f"list{k}_choice",
                },
                recode={"choice": {c: i for i, (_, c) in enumerate(copts, 1)}},
            )
        )
        assert qs == {
            "lyft": "How fair is Lyft's new policy?",
            "uber": "How fair is Uber's new policy?",
        }
    assert choice_q is not None
    return Experiment(
        name="wa4",
        paper="WA4",
        pdf=p.path.name,
        xlsx="Study 3 - Consequential - dataset.xlsx",
        title="Uber and Lyft side by side, one letting riders wait 10 minutes more to save $25 "
        "and the other pay $25 more to save 10 minutes: how fair each is, and which $50 gift "
        "card (Study WA4)",
        factors=["lyft_policy", "described_first"],
        arms=arms,
        outcomes=[
            Outcome(
                "lyft_fairness", "How fair is Lyft's new policy?", seven("Very unfair", "Very fair")
            ),
            Outcome(
                "uber_fairness", "How fair is Uber's new policy?", seven("Very unfair", "Very fair")
            ),
            Outcome(
                "choice",
                nominal_question(choice_q, ["Lyft gift card", "Uber gift card"]),
                {"min": 1, "max": 2, "nominal": True},
            ),
        ],
        keep=lambda df: df["Condition"].notna(),
        arm_of=lambda df: df["Condition"],
        n=198,
        notes="Supplemental Study WA4 (AsPredicted #118345; no exclusions pre-registered), "
        "UCLA students in the lab, January 2023. Four lists between people: which company "
        "waits to save money and which pays to save time, and which is described (and rated) "
        "first. One screen: the context, then the two policies (each its own element, a "
        "blank line between), the two fairness questions in the list's order, and a real "
        "choice (one person was paid): 1 Lyft gift card, 2 Uber gift card, as listed (the "
        "data's 1 is the spend-time company's card, so the mapping flips with the list). "
        "Lists 1 and 2 describe Lyft first, 3 and 4 Uber first.",
    )


def wa5() -> Experiment:
    p = pdf("Study 8 - Qualtrics Survey.pdf")
    spec = [  # data value, save_or_spend, benefit, tag, block
        ("time_money", "save_money", "time", "s_t_shoe", "time for money"),
        ("quality_money", "save_money", "quality", "q_m_shoe", "quality for money"),
        ("money_time", "spend_money", "time", "s_m_shoe", "money for time"),
        ("money_quality", "spend_money", "quality", "m_q_shoe", "money for quality"),
    ]
    arms = []
    for i, (_, tr, ben, tag, block) in enumerate(spec, 1):
        el = p.between(tag + " ", " End of Block: " + block)
        opts = [(m.group(1), int(m.group(2))) for m in OPTION.finditer(el)]
        assert scale(opts) == seven("Not at all fair", "Very fair"), opts
        text = split_question(el[: el.index(" o 1:")], FAIR)
        arms.append(Arm(i, {"tradeoff": tr, "benefit": ben}, text, {"fairness": tag}))
    codes = {s[0]: i for i, s in enumerate(spec, 1)}
    return Experiment(
        name="wa5",
        paper="WA5",
        pdf=p.path.name,
        xlsx="Study 8 - dataset.xlsx",
        title="A shoe company lets customers pay $20 less to wait a month longer or take a "
        "shorter-lived version, or $20 more for the reverse: how fair (Study WA5)",
        factors=["tradeoff", "benefit"],
        arms=arms,
        outcomes=[Outcome("fairness", FAIR, seven("Not at all fair", "Very fair"))],
        keep=lambda df: (df["screen"] == "TWENTY") & instructed(df),
        arm_of=lambda df: df["tradeoff_condition"].map(codes),
        n=799,
        notes="Supplemental Study WA5 (AsPredicted #149829), MTurk via CloudResearch, November "
        "2023. 2 (pay less in exchange for something, or pay more for something) x 2 (time: "
        "one month's wait; quality: a 300- or 500-mile lifespan rating) between people. "
        "Fairness, 1-7.",
    )


def wa7() -> Experiment:
    p = pdf("Supplemental Study A5 - Qualtrics survey.pdf")
    arms = []
    for i, (tr, tag, block, yes) in enumerate(
        (
            ("spend_time", "s_t_sneakers", "spend time sneakers", 1),
            ("spend_money", "s_m_sneakers", "spend money sneakers", 0),
        ),
        1,
    ):
        el = p.between(tag + " ", " End of Block: " + block)
        opts = [(m.group(1), int(m.group(2))) for m in OPTION.finditer(el)]
        assert opts == [("Yes", yes), ("No", 1 - yes)], opts
        body = el[: el.index(" o Yes")]
        k = body.index("Would you choose")
        q = body[k:]
        text = body[:k].strip()
        arms.append(
            Arm(
                i,
                {"tradeoff": tr},
                text,
                {"choice": tag},
                recode={"choice": {yes: 1, 1 - yes: 2}},
                questions={"choice": q},
            )
        )
    return Experiment(
        name="wa7",
        paper="WA7",
        pdf=p.path.name,
        xlsx="Supplemental Study A5 - dataset.xlsx",
        title="Preordering $180 sneakers that can arrive a month later for $20 less, or $160 "
        "sneakers that can arrive a month sooner for $20 more: would you switch (Study WA7)",
        factors=["tradeoff"],
        arms=arms,
        outcomes=[
            Outcome(
                "choice",
                arms[0].questions["choice"],
                {"min": 1, "max": 2, "min_label": "Yes", "max_label": "No"},
            )
        ],
        keep=lambda df: (df["screen"] == "TWENTY") & instructed(df),
        arm_of=lambda df: df["tradeoff_condition"].map({"spend_time": 1, "spend_money": 2}),
        n=200,
        notes="Supplemental Study WA7 (not pre-registered), MTurk via CloudResearch, November "
        "2023. Study 3's sneakers policy, then (its own paragraph, as the PDF shows) the "
        "person's own plan and a yes-or-no choice; the question differs by arm as the screen "
        "did. Coded 1 Yes, 2 No (the PDF codes Yes 1 in the spend-time arm and 0 in the "
        "spend-money arm).",
    )


def wa8() -> Experiment:
    p = pdf("Study 4 - Qualtrics Survey.pdf")
    spec = [
        (1, "spend_time", "baseline", "s_t_b_fairness", "Spend time baseline"),
        (2, "spend_money", "baseline", "s_m_b_fairness", "Spend money baseline"),
        (3, "spend_time", "tax_season", "s_t_t_fairness", "Spend time time is money"),
        (4, "spend_money", "tax_season", "s_m_t_fairness", "Spend money time is money"),
    ]
    arms = []
    for code, tr, vt, tag, block in spec:
        el = p.between(tag + " ", " End of Block: " + block)
        opts = [(m.group(1), int(m.group(2))) for m in OPTION.finditer(el)]
        assert scale(opts) == seven("Not at all fair", "Very fair"), opts
        text = split_question(el[: el.index(" o 1:")], FAIR)
        arms.append(Arm(code, {"tradeoff": tr, "firm_time": vt}, text, {"fairness": tag}))
    return Experiment(
        name="wa8",
        paper="WA8",
        pdf=p.path.name,
        xlsx="Study WA8 - dataset.xlsx",
        title="A tax preparation company lets clients wait a month to pay $50 less, or pay $50 "
        "more to have returns filed the next day, in tax season or not: how fair (Study WA8)",
        factors=["tradeoff", "firm_time"],
        arms=arms,
        outcomes=[Outcome("fairness", FAIR, seven("Not at all fair", "Very fair"))],
        keep=lambda df: (df["Finished"] == 1) & (df["numbers_entry"] == "THIRTY") & instructed(df),
        arm_of=lambda df: df["condition"],
        n=764,
        notes="Supplemental Study WA8 (AsPredicted #144768), MTurk via CloudResearch, September "
        '2023. 2 (spend time, spend money) x 2 (no more said, or "It is currently tax season, '
        'and accountants are very busy (i.e., working overtime)."; the codebook and SPSS call '
        "it high opportunity cost for the firm) between people. Fairness, 1-7.",
    )


def with_paragraphs(e: Experiment) -> Experiment:
    """Each arm's text with the PDF's own paragraph breaks (see Pdf.paragraphs).

    Elements already joined by a blank line, and list items on their own line, are kept;
    each flat piece between them gets its paragraph breaks from the PDF's layout.
    """
    p = pdf(e.pdf)
    for a in e.arms:
        a.text = "\n\n".join(
            "\n".join(p.paragraphs(line) for line in chunk.split("\n"))
            for chunk in a.text.split("\n\n")
        )
    return e


def experiments() -> list[Experiment]:
    return [
        with_paragraphs(x)
        for x in (
            study1(),
            study2(),
            study3(),
            study4(),
            study5(),
            study6(),
            wa1(),
            wa2(),
            wa3(),
            wa4(),
            wa5(),
            wa7(),
            wa8(),
        )
    ]


# ---------------------------------------------------------------------------
# Coded data
# ---------------------------------------------------------------------------

AGE_RANGE = (18, 100)
GENDER = {1: "Male", 2: "Female", 3: "Other"}


def data_file(name: str) -> str:
    return f"{STUDY_ID}_{name}.csv"


def read_deposit(e: Experiment) -> pd.DataFrame:
    """The deposit's file as it is, with each person's row number (1-based) as `row`."""
    df = pd.read_excel(DATA / e.xlsx)
    df.insert(0, "row", range(1, len(df) + 1))
    return df


def kept(e: Experiment) -> pd.DataFrame:
    """The authors' sample: their filters, then everyone the randomizer assigned."""
    df = read_deposit(e)
    df = df[e.keep(df).fillna(False).astype(bool)].copy()
    df["arm"] = e.arm_of(df)
    df = df[df["arm"].notna()].reset_index(drop=True)
    df["arm"] = df["arm"].astype(int)
    assert len(df) == e.n, (e.name, len(df))
    return df


def gender_labels(e: Experiment) -> dict[Any, str]:
    p = pdf(e.pdf)
    seg = p.text[p.once("What is your gender?") :][:60]
    if "(1)" in seg:
        assert seg.startswith("What is your gender? o Male (1) o Female (2) o Other (3)"), seg
    else:
        assert seg.startswith("What is your gender? Male Female Other"), seg
    if e.name == "wa1":  # the data holds the words
        return {v: v for v in GENDER.values()}
    return dict(GENDER)


def code(e: Experiment, arm: Arm, var: str, x: Any) -> int | None:
    if pd.isna(x):
        return None
    if e.name == "wa1":
        return WA1_CODES[x]
    v = int(x)
    assert v == x, (e.name, var, x)
    if var in arm.recode:
        return arm.recode[var][v]
    return v


def prep(e: Experiment) -> pd.DataFrame:
    """One coded row per kept person: arm, answers, age, gender."""
    df = kept(e)
    arms = {a.code: a for a in e.arms}
    assert set(df["arm"]) == set(arms), (e.name, set(df["arm"]))
    others = e.all_cols()
    out = pd.DataFrame({"pid": [f"{e.name}_{r}" for r in df["row"]], "arm": df["arm"].values})
    for o in e.outcomes:
        vals = []
        for i, a in zip(df.index, df["arm"], strict=True):
            arm = arms[a]
            vals.append(code(e, arm, o.var, df.at[i, arm.cols[o.var]]))
        out[o.var] = pd.array(vals, dtype="Int64")
        s = o.scale
        got = out[o.var].dropna()
        assert got.between(s["min"], s["max"]).all(), (e.name, o.var)
    # every kept person answered only their own arm's columns
    for i, a in zip(df.index, df["arm"], strict=True):
        own = set(arms[a].cols.values())
        stray = [c for c in others - own if pd.notna(df.at[i, c])]
        assert not stray, (e.name, i, stray)
    labels = gender_labels(e)
    age = pd.to_numeric(df["age"], errors="coerce")
    out["age"] = age.where(age.between(*AGE_RANGE)).astype("Int64").values
    out["gender"] = [labels[g] if pd.notna(g) else None for g in df["gender"]]
    return out


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------


def recipe(e: Experiment) -> dict[str, Any]:
    arms = []
    for i, a in enumerate(e.arms):
        arm: dict[str, Any] = {
            "raw_values": {"arm": a.code},
            "condition_num": i,
            "factors": {f: a.factors[f] for f in e.factors},
            "text": a.text,
        }
        items: dict[int, dict[str, str]] = {}
        for t, o in enumerate(e.outcomes):
            if o.var in a.questions and a.questions[o.var] != o.question:
                items.setdefault(t, {})["outcome_question"] = a.questions[o.var]
            if e.narrate is not None and t > 0:
                items.setdefault(t, {})["condition_text"] = f"{a.text}\n\n{e.narrate}"
        if items:
            arm["items"] = items
        arms.append(arm)
    # The coded file already holds our codes, so each outcome's map is the identity over its
    # scale: a code outside it is dropped by the melt, never kept.
    outcomes = [
        {
            "var": o.var,
            "task_num": t,
            "question": o.question,
            "scale": o.scale,
            "response_recode": {k: k for k in range(o.scale["min"], o.scale["max"] + 1)},
        }
        for t, o in enumerate(e.outcomes)
    ]
    notes = (
        f"{PAPER}\n\nGENERATED by scripts/gen_researchbox1265.py; every judgement is in its "
        f"docstring. {e.notes}\n\nWording from {e.pdf}, the box's Qualtrics survey PDF for "
        f"{e.paper}, read from its text layer: each element word-for-word, page footers "
        "removed, typography normalised, paragraph breaks where the PDF's layout shows them "
        "(the generator's PARAGRAPHS). No words added except where these notes say so. Sample: the authors' own filters (their script), then everyone with an "
        "arm; the arm is the data's recorded assignment, asserted to agree with the only "
        "columns the person answered. Persona: age (years; outside 18-100 left blank) and "
        "gender (Male, Female, Other, the PDF's choices)."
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
        "response_recode": {},
        "missing_codes": [],
        "persona_map": {"age": "age", "gender": "gender"},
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
        for e in experiments():
            path = RAW / data_file(e.name)
            prep(e).to_csv(path, index=False)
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
