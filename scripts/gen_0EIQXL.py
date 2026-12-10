#!/usr/bin/env python3
"""Derive 0EIQXL's issue-position candidate conjoint from the deposit.

Hanretty, Lauderdale & Vivyan, "A Choice-Based Measure of Issue Importance in
the Electorate", American Journal of Political Science 64(3), 2020. Replication
deposit Harvard Dataverse doi:10.7910/DVN/0EIQXL (version 1, released 6 Dec
2021). The deposit states NO licence: the Dataverse API returns `license: null`
and the terms read "This dataset is made available with limited information on
how it can be used. You may wish to communicate with the Contact(s) specified
before use." rich approved building it on 10 Dec 2026 on that footing; the
recipe's `licence` says exactly this and nothing more.

FILES (data/raw/0EIQXL, gitignored; fetched by datafile id from the Dataverse
access API):
  HLV_survey.Rdata (3664607)  conjoint_menus, conjoint_responses,
                              ordinal_responses, svyclean, issue_labels,
                              issue_labels_signed, party_colours.
  Instrument_Specification.csv (3646986)  prompt and five options, Markdown
                              bold as **...**, for all 34 issues.
  EU_Conjoint.png (3646982)   screenshot of one fielded conjoint screen.
  HLV_codebook.pdf (3664620)  codebook, incl. Table 4: the 170 menu value
                              labels with the full survey text of each.
  Choice_Based_Importance_Measure_Manuscript.Rmd (3647463)  the paper's source.
  02_estimate_main_model.R (3646988)  the authors' own data preparation.
  conjoint_posterior_acme.Rdata (3646969)  holds `conjoint_scaling_data`, the
                              authors' own saved model input (used by the test
                              as an answer key, never by this generator).

THE DESIGN (manuscript Rmd lines 230-276, 337-341)

Fielded by YouGov UK, 22-31 January 2018 (NOT 2017: the deposit's 2017 is the
BES wave 13 the sample was drawn from), to 6,070 respondents re-contacted from
BES wave 13. Each respondent first gave their own position on 7 of 34 issues
(one per screen), then answered three conjoint screens. On each, two
hypothetical "candidates for Parliament, A and B" are described ONLY by their
positions on three issues drawn without replacement from the respondent's own
seven; the three issues and their order are fixed per respondent across all
three screens; each candidate's position on each issue is drawn independently
and uniformly from that issue's five options. The answer is "I would vote for
A" / "I am not sure" / "I would vote for B".

Checked in the data, not assumed: every one of the 6,070 x 3 x 3 slots names
the same issue for A and B; the three issues of a screen are distinct; the
issues and their order are identical across a respondent's three screens; and
every slot's issue is one the respondent answered in `ordinal_responses`
(54,630 of 54,630), which is what makes the screen's own words "some of the
same public policies that we just asked you about" true for every row.

WHERE THE WORDS COME FROM

* Intro sentence, column headings ("Issue", "Candidate A", "Candidate B"), the
  question "Given only the information shown above, who would you vote for?"
  and the three answer labels: EU_Conjoint.png, word-for-word. The screenshot's
  "tell us who you would vote if this was all the information" lacks a "for";
  kept, as a source slip (CONVENTIONS, "Characters").
* Each table row's issue cell: that issue's `prompt` in
  Instrument_Specification.csv. Each candidate cell: that issue's option text.
  The screenshot shows three issues (8 food production, 33 EU relationship, 34
  foreign aid); the test pins those three rows, rendered from the spec, to the
  screenshot's words.
* Typography only: Markdown `**` (bold on screen, as the screenshot shows) is
  dropped; non-breaking spaces become spaces; runs of spaces collapse; edge
  whitespace is trimmed. Source spellings are kept ("subsidize" beside
  "subsidising", "The government government should ban ...").

RECOVERING EACH SLOT'S ISSUE AND POSITION

`conjoint_menus` stores each slot as a factor over 170 levels (34 issues x 5
options), with no issue column. Each level is matched to the spec by TEXT:

  1. exact equality after the typography normalisation above: 115 levels;
  2. otherwise the level must be R's 120-character truncation of an option
     (length exactly 120, after removing a `_duplicated_<n>` suffix R added to
     keep two identical truncations distinct) and a prefix of exactly ONE
     option's normalised text: 49 levels;
  3. six levels fail rule 2 by matching two options each, in three pairs: the
     truncations of issue 4 options 2/3 and of issue 24 options 1/2 (each pair
     identical for 120 characters, so R suffixed the second `_duplicated_<n>`),
     and issue 29 options 2/3, which differ only in that the spec has a
     non-breaking space before a space where R has two spaces (typography, so
     equal once normalised). These are resolved by the level's own position:
     level i (0-based) is issue i // 5 + 1, option i % 5 + 1, and each must be
     one of the options its text matched. That rule is NOT assumed: it is
     asserted to agree with the text match for all 164 other levels, it is
     the authors' own lookup (02_estimate_main_model.R:
     `item = rep(1:N_items, each=5)`), the two `_duplicated_<n>` suffixes
     equal the level's 1-based position (18, 117), and the codebook's Table 4
     gives level 18 as issue 4's option 3 and level 117 as issue 24's option 2
     in full. Position alone is never enough: each of the six must also carry
     evidence of its own. For issue 29 that is the spacing (matched again with
     runs of spaces kept, exactly one option fits, and it is the positional
     one). For issues 4 and 24 it is R's suffix: the later of two equal
     truncations is suffixed with its own 1-based position, and the earlier
     must be followed by exactly that suffixed twin. A swapped pair fails.

Every level resolves; none is dropped. A level that resolved to nothing, or
that only its position supports, stops the generator. No slot fails,
so no round is dropped for an unmatched slot.

ROW ORDER ON SCREEN (attribute order). The table's rows are the three issues.
Their order IS recorded: the menu variables are `Manifesto_<round>_<slot>_<A|B>`
and the codebook defines slot 1-3 as the "first", "second" and "third" issue
of the task; the paper says each respondent "saw three conjoint questions with
the same three issues in the same order". So each row renders its own
respondent's slots 1, 2, 3 top to bottom; no clause about unrecorded order is
needed. Candidate A is always the left column and B the right (the screenshot,
and the answer labels name A and B), so A/B is not a randomised position: it is
the label the answer uses.

RENDERING. The screen is a three-column table; the row renders it as a header
line and three lines, cells joined by " | " (ours, the hjn6m layout), after
the intro paragraph and a blank line. The intro is repeated in every arm's
text rather than declared as `shared_context`, because the pipeline joins
shared_context to the arm text with a single space, which would run the
table's header line into the intro sentence (as 35M5CV_bbc keeps its preamble
in each arm for the same reason). Nothing else is added to the condition.

FACTORS (structured metadata for every slot s = 1-3, top to bottom):
issue_<s> is the deposit's own short issue name (`issue_labels`);
position_A_<s> / position_B_<s> is the number (1-5) of the option shown for that
candidate, in Instrument_Specification.csv's order for the issue (the authors'
`candidatepositionID`). (issue, number) names the shown text exactly. Numbers
rather than the option text so that QC rule 5 can test the issue factors: with
the text as the level, changing the issue always changed the candidate factors
too, so no minimal pair existed and rule 5 could only warn "nested". With the
numbers, arms that differ only in one slot's issue exist and are compared.

OUTCOME. One per screen, task_num 0-2 (EFCon1-3), the same question each time.
"I am not sure" is a real option on screen and is kept as answer 2. The scale is
declared nominal (min 1, max 3) and the three labels are enumerated in the
question ("1 means ...", our words, the 3YCVOF / PZB01G convention), so the
answer labels reach the row word-for-word in their on-screen order. The
authors model the three answers as ordered (A < not sure < B); the nominal
declaration makes no claim either way. No missing answers occur (all 18,210
present); no missing codes exist in this file.

REPEATED PROMPT. With the issues fixed per respondent, two of a respondent's
screens are identical when all six positions are redrawn the same (chance 5^-6
per pair, about 1.2 expected in 6,070 x 3 pairs). One respondent drew this;
declared in `repeated_prompts` (keep the first, drop 1), which QC rule 24
requires and the melt enforces exactly.

PERSONA (svyclean; YouGov panel profile variables)

  age_band <- age (14 bands). The R levels read "18-25", "25-30", ... which
    overlap at their edges; the codebook defines them as "18 to 24 years",
    "25 to 29 years", ... "85 years and above", and those are the labels
    rendered (persona_label_rewrite, each line traceable to codebook 1.1).
  gender <- gender (Male / Female).

  LEFT OUT, each for a stated reason:
  * educ5 / qual: the labels ("Level 1", "Level 4+", ...) are in no scheme of
    data/catalog/persona_crosswalk_education.json, so QC rule 14 would warn;
    `qual` also recodes everyone over 70 to "None" by the authors' design
    (codebook note), which is not their answer. educ5 is the one to add once a
    crosswalk scheme exists.
  * constituency: a GSS code, not a label; no crosswalk maps it to a region.
  * attention: numeric 1-11 with only its ends labelled ("0 - Pay no
    attention", "10 - Pay a great deal of attention"); no label set to render.
  * vote15, vote16 (EU referendum), vote17: a past vote is in the outcome's own
    domain (a vote choice between candidates for Parliament, on issues that
    include the UK-EU relationship) -- the EFXNLX / 35M5CV ruling.
  * mii, MII_textW13: the respondent's own most important issue, the very
    construct the study measures, and free text.
  * ordinal_responses: the respondent's own positions, answered earlier in
    this survey. They are never put in the condition. No convention admits
    measured issue attitudes as persona, and these are the outcome's own
    inputs (the model is spatial distance to exactly these positions), so
    they are not persona either.
  * weight: a survey weight, not an attribute.

Usage:
    uv run python scripts/gen_0EIQXL.py --check
    uv run python scripts/gen_0EIQXL.py --write
"""

from __future__ import annotations

import argparse
import csv
import re
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
RECIPE = REPO / "recipes" / "0EIQXL_conjoint.yaml"
RAW_DIR = REPO / "data" / "raw" / "0EIQXL"
RDATA = RAW_DIR / "HLV_survey.Rdata"
SPEC = RAW_DIR / "Instrument_Specification.csv"
WIDE = RAW_DIR / "HLV_conjoint_wide.dta"  # derived by this script; the recipe's data_file

N_RESPONDENTS = 6_070
N_ISSUES = 34
ROUNDS = (1, 2, 3)
SLOTS = (1, 2, 3)
TRUNCATED_AT = 120  # R severed long value labels at exactly 120 characters

_R_EXPORT = r"""
args <- commandArgs(trailingOnly = TRUE)
e <- new.env()
load(args[1], envir = e)
m <- e$conjoint_menus
lv <- levels(m[[1]])
stopifnot(all(sapply(m, function(x) identical(levels(x), lv))))
w <- data.frame(resp_id = seq_len(nrow(m)))
for (n in names(m)) w[[n]] <- as.integer(m[[n]])
for (n in names(e$conjoint_responses)) w[[n]] <- e$conjoint_responses[[n]]
w$age <- e$svyclean$age
w$gender <- e$svyclean$gender
haven::write_dta(w, args[2])
writeLines(enc2utf8(lv), args[3], useBytes = TRUE)
writeLines(enc2utf8(e$issue_labels), args[4], useBytes = TRUE)
o <- e$ordinal_responses
answered <- sapply(o, function(x) as.integer(!is.na(x)))
write.csv(answered, args[5], row.names = FALSE)
"""

INTRO = (
    "Now imagine that two candidates for Parliament, A and B, were asked about some of "
    "the same public policies that we just asked you about. Please look at their "
    "answers below and tell us who you would vote if this was all the information you "
    "had to go on."
)
HEADER = "Issue | Candidate A | Candidate B"
QUESTION = (
    "Given only the information shown above, who would you vote for? "
    '1 means "I would vote for A"; 2 means "I am not sure"; 3 means "I would vote for B".'
)
ANSWER_LABELS = ["I would vote for A", "I am not sure", "I would vote for B"]

# Codebook section 1.1: what each of the R `age` levels means.
AGE_LABELS = {
    "18-25": "18 to 24 years",
    "25-30": "25 to 29 years",
    "30-35": "30 to 34 years",
    "35-40": "35 to 39 years",
    "40-45": "40 to 44 years",
    "45-50": "45 to 49 years",
    "50-55": "50 to 54 years",
    "55-60": "55 to 59 years",
    "60-65": "60 to 64 years",
    "65-70": "65 to 69 years",
    "70-75": "70 to 74 years",
    "75-80": "75 to 79 years",
    "80-85": "80 to 84 years",
    "85+": "85 years and above",
}

# The six levels whose text matches two options, resolved by level position
# and confirmed by the codebook's Table 4 (see the module docstring, rule 3).
POSITIONAL = {16: (4, 2), 17: (4, 3), 115: (24, 1), 116: (24, 2), 141: (29, 2), 142: (29, 3)}


def menu_var(rnd: int, slot: int, side: str) -> str:
    return f"Manifesto_{rnd}_{slot}_{side}_t1"


def round_vars(rnd: int) -> list[str]:
    return [menu_var(rnd, s, side) for s in SLOTS for side in ("A", "B")]


KEY_VARS = round_vars(1)


def normalise(text: str) -> str:
    """Typography only: drop Markdown bold, nbsp to space, collapse spaces."""
    text = text.replace("**", "").replace(" ", " ")
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"')):
        text = text.replace(a, b)
    return re.sub(r" {2,}", " ", text).strip()


def _keep_spaces(text: str) -> str:
    """`normalise`, except that a run of spaces is kept as a run."""
    return text.replace("**", "").replace("\u00a0", " ").strip()


@dataclass
class Issue:
    number: int
    prompt: str
    options: list[str]  # normalised, in the spec's order 1-5
    spaced: list[str]  # the same, but runs of spaces kept (rule 3's tiebreak)


def read_spec(path: Path = SPEC) -> dict[int, Issue]:
    with path.open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    issues = {
        int(r[""]): Issue(
            int(r[""]),
            normalise(r["prompt"]),
            [normalise(r[f"resp{k}"]) for k in range(1, 6)],
            [_keep_spaces(r[f"resp{k}"]) for k in range(1, 6)],
        )
        for r in rows
    }
    if sorted(issues) != list(range(1, N_ISSUES + 1)):
        raise ValueError("spec does not hold issues 1-34")
    for iss in issues.values():
        if "|" in iss.prompt or any("|" in o for o in iss.options):
            raise ValueError(f"issue {iss.number}: a '|' would break the table layout")
    return issues


def resolve_levels(levels: list[str], issues: dict[int, Issue]) -> dict[int, tuple[int, int]]:
    """Factor level code (1-based, as R's as.integer) -> (issue, option), by text.

    See the module docstring for the three rules. Raises on anything unresolved.
    """
    if len(levels) != N_ISSUES * 5:
        raise ValueError(f"{len(levels)} menu levels, expected {N_ISSUES * 5}")
    options = {(i.number, k + 1): text for i in issues.values() for k, text in enumerate(i.options)}
    resolved: dict[int, tuple[int, int]] = {}
    ambiguous: dict[int, list[tuple[int, int]]] = {}
    counts = {"exact": 0, "truncated": 0, "positional": 0}
    for i, raw in enumerate(levels):
        lv = normalise(raw)
        exact = [key for key, text in options.items() if text == lv]
        if len(exact) == 1:
            resolved[i] = exact[0]
            counts["exact"] += 1
            continue
        if exact:
            raise ValueError(f"level {i}: equals several options {exact}")
        base = re.sub(r"_duplicated_\d+$", "", raw)
        if len(base) != TRUNCATED_AT:
            raise ValueError(f"level {i} matches no option and is not a truncation: {raw!r}")
        hits = [key for key, text in options.items() if text.startswith(normalise(base))]
        if len(hits) == 1:
            resolved[i] = hits[0]
            counts["truncated"] += 1
        elif hits:
            ambiguous[i] = hits
        else:
            raise ValueError(f"level {i}: truncation matches no option: {raw!r}")
    # The positional rule must agree with every text-resolved level before it is
    # allowed to decide the ambiguous ones.
    for i, key in resolved.items():
        if key != (i // 5 + 1, i % 5 + 1):
            raise ValueError(f"level {i}: text says {key}, position says otherwise")
    if set(ambiguous) != set(POSITIONAL):
        raise ValueError(f"ambiguous levels {sorted(ambiguous)} != declared {sorted(POSITIONAL)}")
    spaced = {(i.number, k + 1): t for i in issues.values() for k, t in enumerate(i.spaced)}
    for i, hits in ambiguous.items():
        key = (i // 5 + 1, i % 5 + 1)
        if key != POSITIONAL[i] or key not in hits:
            raise ValueError(f"level {i}: positional {key} not among its text matches {hits}")
        # Independent evidence for each, so a swapped pair cannot pass on position
        # alone: either the spacing the normalisation removed tells the two apart,
        # or R's own `_duplicated_<n>` suffix fixes which of two equal
        # truncations came second (n is the later level's 1-based position).
        raw = levels[i]
        by_spacing = [k for k in hits if spaced[k].startswith(raw)]
        dup = re.search(r"_duplicated_(\d+)$", raw)
        if len(by_spacing) == 1:
            evidence = by_spacing[0] == key
        elif dup:
            evidence = int(dup.group(1)) == i + 1
        else:
            evidence = i + 1 < len(levels) and levels[i + 1] == f"{raw}_duplicated_{i + 2}"
        if not evidence:
            raise ValueError(f"level {i}: nothing but its position supports {key}")
        resolved[i] = key
        counts["positional"] += 1
    if sorted(resolved.values()) != sorted(options):
        raise ValueError("the 170 levels do not cover the 170 options one-to-one")
    if counts != {"exact": 115, "truncated": 49, "positional": 6}:
        raise ValueError(f"level resolution counts changed: {counts}")
    return {i + 1: key for i, key in resolved.items()}


@dataclass
class Deposit:
    ds: spss.Dataset
    levels: list[str]
    issue_labels: list[str]
    answered: pd.DataFrame  # respondent x EF1..EF34, 1 where an own position is recorded


def export(rdata: Path, out_dta: Path, tmp: Path) -> tuple[Path, Path, Path]:
    lv, il, ans = tmp / "levels.txt", tmp / "issue_labels.txt", tmp / "answered.csv"
    subprocess.run(
        ["Rscript", "-e", _R_EXPORT, str(rdata), str(out_dta), str(lv), str(il), str(ans)],
        check=True,
        capture_output=True,
    )
    return lv, il, ans


def load(dta_out: Path | None = None) -> Deposit:
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        dta = dta_out or tmp / "wide.dta"
        lv, il, ans = export(RDATA, dta, tmp)
        ds = spss.read(dta)
        levels = [ln for ln in lv.read_text(encoding="utf-8").split("\n") if ln]
        issue_labels = [ln for ln in il.read_text(encoding="utf-8").split("\n") if ln]
        answered = pd.read_csv(ans)
    if len(ds.df) != N_RESPONDENTS:
        raise ValueError(f"{len(ds.df)} respondents, expected {N_RESPONDENTS}")
    if len(issue_labels) != N_ISSUES or len(set(issue_labels)) != N_ISSUES:
        raise ValueError("issue_labels is not 34 distinct names")
    for t in ROUNDS:
        if ds.value_labels.get(f"EFCon{t}") != {
            1.0: ANSWER_LABELS[0],
            2.0: ANSWER_LABELS[1],
            3.0: ANSWER_LABELS[2],
        }:
            raise ValueError(f"EFCon{t} answer labels drifted")
    if set(ds.value_labels.get("age", {}).values()) != set(AGE_LABELS):
        raise ValueError("age levels drifted")
    return Deposit(ds, levels, issue_labels, answered)


def slot_keys(dep: Deposit, codes: dict[int, tuple[int, int]]) -> list[list[tuple[int, ...]]]:
    """Per respondent, per round, the six level codes; checking the design as stated."""
    df = dep.ds.df
    out: list[list[tuple[int, ...]]] = []
    for r in range(len(df)):
        row = df.iloc[r]
        per_round: list[tuple[int, ...]] = []
        issue_orders = []
        for t in ROUNDS:
            vals = tuple(int(row[c]) for c in round_vars(t))
            issues = [codes[v][0] for v in vals]
            if issues[0::2] != issues[1::2]:
                raise ValueError(f"respondent {r + 1} round {t}: A and B name different issues")
            order = issues[0::2]
            if len(set(order)) != 3:
                raise ValueError(f"respondent {r + 1} round {t}: an issue repeats")
            for iss in order:
                if dep.answered.iloc[r][f"EF{iss}"] != 1:
                    raise ValueError(f"respondent {r + 1}: issue {iss} shown but never asked")
            issue_orders.append(order)
            per_round.append(vals)
        if any(o != issue_orders[0] for o in issue_orders):
            raise ValueError(f"respondent {r + 1}: issues or their order change across rounds")
        out.append(per_round)
    return out


def render(
    vals: tuple[int, ...], codes: dict[int, tuple[int, int]], issues: dict[int, Issue]
) -> str:
    lines = [INTRO, "", HEADER]
    for s in range(3):
        (iss, a), (_, b) = codes[vals[2 * s]], codes[vals[2 * s + 1]]
        it = issues[iss]
        lines.append(f"{it.prompt} | {it.options[a - 1]} | {it.options[b - 1]}")
    return "\n".join(lines)


def build(dep: Deposit) -> tuple[list[dict[str, Any]], int]:
    """Every distinct screen drawn (round-major, then respondent order), and the
    number of later repeats of an identical screen within one respondent."""
    issues = read_spec()
    codes = resolve_levels(dep.levels, issues)
    keys = slot_keys(dep, codes)
    arms: list[dict[str, Any]] = []
    seen: set[tuple[int, ...]] = set()
    for t in ROUNDS:
        for per_round in keys:
            vals = per_round[t - 1]
            if vals in seen:
                continue
            seen.add(vals)
            factors: dict[str, str] = {}
            for s in SLOTS:
                (iss, a), (_, b) = codes[vals[2 * s - 2]], codes[vals[2 * s - 1]]
                factors[f"issue_{s}"] = dep.issue_labels[iss - 1]
                factors[f"position_A_{s}"] = str(a)
                factors[f"position_B_{s}"] = str(b)
            arms.append(
                {
                    "raw_values": dict(zip(KEY_VARS, vals, strict=True)),
                    "condition_num": len(arms),
                    "factors": factors,
                    "text": render(vals, codes, issues),
                }
            )
    repeats = sum(len(pr) - len(set(pr)) for pr in keys)
    return arms, repeats


def build_outcomes() -> list[dict[str, Any]]:
    return [
        {
            "var": f"EFCon{t}",
            "task_num": t - 1,
            "question": QUESTION,
            "scale": {"min": 1, "max": 3, "nominal": True},
            "condition_vars": round_vars(t),
        }
        for t in ROUNDS
    ]


FACTORS = [f"{k}_{s}" for s in SLOTS for k in ("issue", "position_A", "position_B")]

NOTES = """\
Hanretty, Lauderdale & Vivyan, "A Choice-Based Measure of Issue Importance in the
Electorate", American Journal of Political Science 64(3), 2020. Replication deposit
Harvard Dataverse doi:10.7910/DVN/0EIQXL (v1, 6 Dec 2021). Built from HLV_survey.Rdata
(converted by scripts/gen_0EIQXL.py through R/haven to HLV_conjoint_wide.dta, a derived
file), Instrument_Specification.csv, EU_Conjoint.png (the fielded screen) and
HLV_codebook.pdf. scripts/gen_0EIQXL.py's module docstring is the full account of every
judgement; this is its summary.

SAMPLE. YouGov UK, 22-31 January 2018 (manuscript Rmd line 337), 6,070 respondents
selected from BES wave 13 (fielded after the June 2017 election). Constituency codes are
English, Scottish and Welsh only: Great Britain.

DESIGN. Each respondent gave their own position on 7 of 34 issues, then answered three
conjoint screens, each describing "two candidates for Parliament, A and B" only by their
positions on three of those seven issues. The three issues and their order are fixed per
respondent; each position is drawn uniformly from the issue's five options, independently
for A and B. Arms are the distinct screens actually drawn (18,209 of 18,210 screens; one
respondent drew an identical screen twice, see repeated_prompts).

CONDITION. The intro paragraph (repeated in each arm: shared_context would join it to the
table with a single space), a blank line, then the table as a header line and one line per
issue, cells joined by " | " (OURS: the separator and line layout only). Every
word is the instrument's: intro, column headings, question and answers from
EU_Conjoint.png; issue prompts and positions from Instrument_Specification.csv. Bold
(** in the spec) dropped; non-breaking spaces and doubled spaces normalised. The
screenshot's "who you would vote if this was all the information" (no "for") is kept.
"that we just asked you about" is the screen's own clause and is true for every row:
every issue shown was among the respondent's seven answered issue questions (checked,
54,630 of 54,630 slots).

SLOT MATCHING. Each conjoint_menus level is matched to the spec by text: 115 exactly, 49
as R's 120-character truncation matching one option, 6 by level position (three pairs whose
text matches two options; the position rule agrees with all 164 text matches, is the
authors' own lookup in 02_estimate_main_model.R, and the codebook's Table 4 confirms both
`_duplicated_` levels). 170 of 170 resolve one-to-one; no slot or round is dropped.

FACTORS. issue_1-3 (the deposit's short issue names, top to bottom) and position_A_1-3 /
position_B_1-3, the number (1-5) of the option shown, in the spec's order for that issue
(the authors' candidatepositionID); (issue, number) names the shown text exactly.

ROW ORDER. Recorded: slot 1-3 is the first-third issue (codebook Table 3) and the paper
states the same order on all three screens. Rows render in that order.

OUTCOME. EFCon1-3, "Given only the information shown above, who would you vote for?",
answers in screen order; "I am not sure" kept as answer 2. Nominal scale, options
enumerated in the question ("1 means ...": OUR words). No missing answers.

PERSONA. age_band (codebook labels, e.g. "18 to 24 years", replacing R's overlapping
"18-25"), gender. Left out: educ5/qual (no education crosswalk scheme; qual recodes
over-70s to None), constituency (a code), attention (only ends labelled), vote15, vote16,
vote17 (the outcome's own domain: a vote for Parliament on issues incl. the EU), mii and
its text (the construct measured), ordinal_responses (the respondent's own earlier
positions: never condition, not persona), weight.

LICENCE. None stated by the deposit; rich approved the build on 10 Dec 2026.
"""


def build_recipe(arms: list[dict[str, Any]], repeats: int) -> dict[str, Any]:
    return {
        "study_id": "0EIQXL",
        "experiment": "conjoint",
        "source": "dataverse",
        "title": "A Choice-Based Measure of Issue Importance in the Electorate "
        "(candidate issue-position conjoint)",
        "data_file": WIDE.name,
        "licence": "None stated. The Harvard Dataverse deposit doi:10.7910/DVN/0EIQXL gives "
        "no licence (API latestVersion.license null) and its terms read: 'This dataset is made "
        "available with limited information on how it can be used. You may wish to communicate "
        "with the Contact(s) specified before use.' Built with rich's approval, 10 Dec 2026.",
        "comparable_to_socsci210": False,
        "participant_id_var": "resp_id",
        "notes": NOTES,
        "repeated_prompts": {
            "keep": "first",
            "dropped": repeats,
            "reason": "The three issues are fixed per respondent and all six positions are "
            "redrawn independently on each screen, so by chance two of a respondent's "
            "three screens can be identical (5^-6 per pair): one respondent drew this.",
        },
        "condition": {
            "source_vars": KEY_VARS,
            "factors": FACTORS,
            "considered_and_rejected": {},
            "arms": arms,
        },
        "outcomes": build_outcomes(),
        "response_recode": {1: 1, 2: 2, 3: 3},
        "missing_codes": [],
        "persona_map": {"age_band": "age", "gender": "gender"},
        "persona_missing": {},
        "persona_label_rewrite": {"age": {}},  # filled from the file's own codes
    }


def _age_rewrite(ds: spss.Dataset) -> dict[int, str]:
    return {int(code): AGE_LABELS[label] for code, label in sorted(ds.value_labels["age"].items())}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="compare against the recipe")
    ap.add_argument("--write", action="store_true", help="(re)write the recipe and wide file")
    args = ap.parse_args()

    dep = load(WIDE if args.write else None)
    arms, repeats = build(dep)
    print(f"generated {len(arms):,} arms; {repeats} repeated screen(s)")
    recipe_new = build_recipe(arms, repeats)
    recipe_new["persona_label_rewrite"] = {"age": _age_rewrite(dep.ds)}

    if args.write:
        RECIPE.write_text(
            yaml.safe_dump(recipe_new, sort_keys=False, allow_unicode=True, width=100)
        )
        print(f"wrote {RECIPE.relative_to(REPO)} and {WIDE.relative_to(REPO)}")
        return 0

    if not RECIPE.exists() or not WIDE.exists():
        print("recipe or wide file missing -- run with --write")
        return 1
    current = yaml.safe_load(RECIPE.read_text())
    ok = current == yaml.safe_load(
        yaml.safe_dump(recipe_new, sort_keys=False, allow_unicode=True, width=100)
    )
    if not spss.read(WIDE).df.equals(dep.ds.df):
        print("WIDE FILE DIFFERS from what this script derives")
        ok = False
    print("IDENTICAL" if ok else "RECIPE DIFFERS from what this script derives")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
