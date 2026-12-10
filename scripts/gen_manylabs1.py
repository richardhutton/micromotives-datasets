#!/usr/bin/env python3
"""Write recipes/manylabs1_*.yaml: six effects from Many Labs 1 (6 recipes).

Klein RA, Ratliff KA, Vianello M, Adams RB Jr, Bahník S, Bernstein MJ, et al. (2014),
"Investigating Variation in Replicability: A 'Many Labs' Replication Project", Social
Psychology 45(3):142-152, doi:10.1027/1864-9335/a000178. OSF project wx7ck ("Investigating
Variation in Replicability: A "Many Labs" Replication Project"), CC0 1.0 Universal on the
project, on its Data component (pqf9r) and on its Methods and Study Materials component
(xvpu3), read from the OSF API on 10 Dec 2026; the deposit's own "Data released under CC0
license.txt" says the same. 6,344 people at 36 sites in 2013, each taking 13 short
experiments in a random order on Project Implicit's server.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

WHAT IS BUILT. Six effects, one recipe each, all with study_id "manylabs1":
- sunk_cost: a ticket paid for or received free, a freezing day; go or stay, 1-9.
- gain_loss_framing: the 600-people disease problem in gain or loss terms; pick a program.
- gamblers_fallacy: three sixes, or two sixes and a three; how many earlier rolls (typed).
- category_scales: hours of television a day on a low- or a high-range set of six options.
- anchoring_everest: Mount Everest is taller than a low anchor or shorter than a high one;
  the height, typed.
- imagined_contact: imagine meeting a Muslim stranger, or a walk outdoors; four intention
  items, 1-9.
Not built: flag priming, currency priming, quote attribution, allowed/forbidden, norm of
reciprocity and the other three anchors (all about the United States: its flag, its
dollar, its political system, George Washington, US cities and US births), and the IAT
and its explicit items (a reaction-time task, not a question). The imagined-contact free
text ("Describe as many aspects ...") is free text and is never built.

THE INSTRUMENT. Study_Code_All_versions.zip (component xvpu3) holds the fielded Project
Implicit study for every version: one folder per version with the experiment map
(<version>.expt.xml) and one .html page per screen. The cleaned data file's `task_url.<k>`
columns name the page every person was served, folder included, so each row's wording is
read from the exact page that person saw, never from the US docx (Measures_US_Version.docx
is the US version only and is not used for wording). The experiment map randomises the 13
experiments' order (Branch select="11" plus the IAT) and, inside each, draws one of the two
pages (Branch select="1"), so the assignment is the page served: `prep` reads it from
task_url, asserts exactly one of the pair per person, that its folder is the person's
`study_name`, that the answer sits in that page's own variable and the other page's
variable is blank, and that it agrees with the authors' own condition codes (sunkgroup,
gainlossgroup, gambfalgroup, scalesgroup, anch3group, ContactGroup).

WHICH SITES. Kept: every site whose version is in English, 29 of 36 sites, ten versions
(manylabs1, manylabs2, manylabsonline1, manylabsonline2, manylabsmturk1, manylabspi1,
mlufsunscreen1: US sites, MTurk and Project Implicit's own volunteers; mlengland1: LSE;
mlcanada1: Wilfrid Laurier and Mount Saint Vincent; mlmalaysia1: HELP University, run in
English). Dropped, because their instrument is not in English: brasilia (Portuguese),
charles (Czech), ku (Turkish), swps and swpson (Polish), tilburg (Dutch) and unipd
(Italian); 789 people. On every page built here the ten English versions carry the same
words except where a site's own version differs, and each row carries its own version's
words (asserted against every version's page):
- framing names the site's country: "the United States" in the seven US versions,
  "the UK" at LSE, "Canada" at the two Canadian sites, "Malaysia" at HELP;
- the Everest anchor is in feet (2,000 / 45,500, answer box "(feet)") in the US versions
  and at LSE, and in meters (600 / 13,900, "(meters)") at the Canadian sites and HELP,
  whose answers are stored in `anchoring3ameter`/`anchoring3bmeter`.
Every other page (sunk cost, gambler's fallacy, category scales, imagined contact, the
anchoring instructions) is word-for-word identical across the ten.

CONDITION AND OUTCOME, per effect. "Task", the heading on every page, is layout and is
dropped; typography is normalised (curly apostrophes, &nbsp;); no word is changed.
- sunk_cost: the page up to "freezing cold." is the condition, its first sentence the
  shared context; "What do you do?" is the outcome, 1 "Definitely stay at home" to 9
  "Definitely go to the game", as the dropdown labels them.
- gain_loss_framing: the page up to the second program is the condition, the two programs
  on their own lines as on screen (Program A's line has no full stop in the source and is
  kept so). "Which program would you choose?" is the outcome; the dropdown beside it,
  labelled "Choose Program:", offers "Program A"/"Program B" (gain) or "Program C"/
  "Program D" (loss), stored 1 and 2; the enumeration '1 means "Program A"; 2 means
  "Program B".' is OURS (the PZB01G convention for a nominal choice). The label "Choose
  Program:" is dropped as layout. Eight arms: frame x country.
- gamblers_fallacy: the scenario is the condition, "Based on your imagined scenario, how
  many times ..." the outcome. The answer was typed into an unlabelled box.
- category_scales: the question is the same in both arms; what differs is the six options,
  so the condition is the option list, quoted word-for-word in screen order after the
  clause "The answer options were shown in this order:", which is OURS (the 4kjtn/5mt6r
  convention for options). The outcome is "How much television do you watch per day?",
  its scale each arm's own: 1 = its first option to 6 = its last, as stored.
- anchoring_everest: the instruction page shown before the four anchoring questions, then
  the anchor sentence, is the condition; "How tall do you think Mount Everest is?" is the
  outcome, with '(The answer box was labelled "feet".)' or "meters" added by us, as 9fehm
  does for a labelled box. Of the instruction page, "For each of the following 4 questions
  we would like you to give your best estimate." is dropped: it counts the screens of a
  block whose other three questions are not built here and whose order varied (CONVENTIONS,
  "Sequence signposting"). The other three anchors came in a random order before or after
  this one and are not narrated (recorded in the notes).
- imagined_contact: the imagination page, then 'You were then asked: "Describe as many
  aspects of the scenario you just imagined as possible:"', whose frame "You were then
  asked:" is OURS (CONVENTIONS, "Narrating what the respondent did"; true for everyone in
  both arms, since the map fixes imagine -> describe -> intentions). Dropped as survey
  mechanics: "(The continue button will appear after 1 minute)", '(Please do not use the
  "Enter" key, just type your thoughts in a paragraph).' and "The continue button will
  appear after 1 minute.". The four intention items share one page and are four outcomes,
  each 1-9 with its own end labels.

ANSWERS. The dropdown answers (sunk cost, framing, scales, the intention items) are read
from the de-identified full dataset and must sit inside their dropdown's codes (asserted).
The two typed answers are kept as recorded, never interpreted: a typed answer is kept only
when it is a whole number written in digits, with or without thousands commas ("5,000");
anything else ("twice", "2,000+", "29,029 feet", "8.000", "20 - 30") is dropped and
counted, never read. Where both exist, every kept typed answer equals the authors' own
cleaned value (sqrt-transformed for the gambler's fallacy, converted to feet at 3.2808 for
the meter sites; asserted for every person), so the parse agrees with theirs. Their
cleaning then goes further than ours, and we do not follow it, because it drops real
answers: they removed gambler answers above three standard deviations (600 kept, 666 and
above dropped) and anchoring answers outside the two anchors. Those answers are what
people typed. So each typed outcome's scale runs from 0 to the largest answer kept, with
one exception ruled by rich on 10 Dec 2026: answers above a cap (1,000 prior rolls;
100,000 feet or 30,000 meters for Everest) are dropped and counted, because a few joke
answers (up to 50,000,000,000,000,000 rolls, 5,000,000,000 meters) would otherwise set the
stated range of every row. See CAP.
tests/test_gen_manylabs1.py applies the authors' rules to the built rows to reproduce
their per-site numbers.

PERSONA, from the final "Questionnaire" page (characteristics.html), labels from each
version's own dropdown: age (the dropdown runs 11-100; the 7 kept people who chose 12 to
15 are left without an age, since every site sampled adults or undergraduates and QC rule
20 holds 16 as the floor; nothing else about them changes), sex ("Female"/"Male"), race
(the US list, or HELP's own: Malay, Chinese, Indian, More than one race, Other or Unknown;
kept as an extra field, since no crosswalk holds these schemes), the Hispanic-or-Latino
question the page labels "Ethnicity" (extra field "hispanic_or_latino"; "Unknown" left
blank; HELP's version did not ask it), country of citizenship (the dropdown's country
name) and political identity (ideology, "Strongly Liberal" ... "Strongly Conservative").
Not mapped: major, native language and HELP's religion question. Participant ids are the
deposit's session_id, namespaced by the pipeline ("manylabs1:<session_id>"), and the same
person carries the same id in all six recipes.

JEV. recipe_prep.py was not run for this build: it makes paid API calls, which need
rich's yes first. The assignment is read from the served page, not from a column guessed
at, and the persona labels are the instrument's own dropdowns.

    uv run python scripts/gen_manylabs1.py --prep    # (re)write the six coded .csv files
    uv run python scripts/gen_manylabs1.py           # write the recipes
    uv run python scripts/gen_manylabs1.py --check   # exit 1 if any recipe differs
"""

from __future__ import annotations

import argparse
import html
import re
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY = "manylabs1"
RAW = REPO / "data" / "raw" / STUDY
FULL = RAW / "Data" / "Full_Dataset_De-Identified.sav"
CLEAN = RAW / "Data" / "CleanedDataset.sav"
CODE = RAW / "materials" / "code"
RECIPES = REPO / "recipes"
LICENCE = (
    "CC0 1.0 Universal, stated on OSF project wx7ck and on its Data (pqf9r) and Methods "
    "and Study Materials (xvpu3) components (read from the OSF API on 10 Dec 2026), and "
    'in the deposit\'s own "Data released under CC0 license.txt".'
)
PAPER = (
    'Klein RA, Ratliff KA, Vianello M, et al. (2014), "Investigating Variation in '
    "Replicability: A 'Many Labs' Replication Project\", Social Psychology 45(3):142-152, "
    "doi:10.1027/1864-9335/a000178. OSF project wx7ck (https://osf.io/wx7ck/)."
)

N_PEOPLE = 6344
# The ten English-language versions and the sites that ran them.
ENGLISH = (
    "manylabs1",
    "manylabs2",
    "manylabsonline1",
    "manylabsonline2",
    "manylabsmturk1",
    "manylabspi1",
    "mlufsunscreen1",
    "mlengland1",
    "mlcanada1",
    "mlmalaysia1",
)
NOT_ENGLISH = {
    "mlbrasilia1": "Portuguese",
    "mlczech2": "Czech",
    "mlturkishonline1": "Turkish",
    "mlpoland1": "Polish",
    "mlpolandonline1": "Polish",
    "mldutch1": "Dutch",
    "mlitalianonline1": "Italian",
}
N_KEPT = 5555
N_YOUNG = 7  # kept people whose chosen age is under 16

# ---------------------------------------------------------------------------
# Text
# ---------------------------------------------------------------------------

_TYPO = {"\xa0": " ", "’": "'", "‘": "'", "“": '"', "”": '"'}


def norm(text: str) -> str:
    for a, b in _TYPO.items():
        text = text.replace(a, b)
    return re.sub(r"\s+", " ", text).strip()


@cache
def page(version: str, name: str) -> str:
    """The visible words of one fielded page, on one line (dropdown options included)."""
    raw = (CODE / version / f"{name}.html").read_text(errors="replace")
    s = re.sub(r"(?is)<head>.*?</head>|<script.*?</script>|<!--.*?-->", " ", raw)
    s = re.sub(r"<[^>]+>", " ", s)
    return norm(html.unescape(s))


@cache
def dropdown(version: str, name: str, select: str) -> dict[str, str]:
    """value -> label for one <select> on one page; the empty '.' choice left out."""
    raw = (CODE / version / f"{name}.html").read_text(errors="replace")
    m = re.search(rf'(?is)<select name="{select}"[^>]*>(.*?)</select>', raw)
    assert m, (version, name, select)
    out: dict[str, str] = {}
    for value, label in re.findall(r'(?is)<option[^>]*value="([^"]*)"[^>]*>(.*?)</option>', m[1]):
        if value == ".":
            continue
        label = norm(html.unescape(re.sub(r"<[^>]+>", "", label)))
        assert out.get(value, label) == label, (version, select, value)
        out[value] = label
    return out


# What varies by version, and which versions carry it.
COUNTRY = {
    "united_states": "the United States",
    "uk": "the UK",
    "canada": "Canada",
    "malaysia": "Malaysia",
}
COUNTRY_OF = dict.fromkeys(ENGLISH, "united_states") | {
    "mlengland1": "uk",
    "mlcanada1": "canada",
    "mlmalaysia1": "malaysia",
}
UNITS_OF = dict.fromkeys(ENGLISH, "feet") | {"mlcanada1": "meters", "mlmalaysia1": "meters"}
EVEREST = {  # units -> (low anchor sentence, high anchor sentence)
    "feet": (
        "Mount Everest is taller than 2,000 feet.",
        "Mount Everest is shorter than 45,500 feet.",
    ),
    "meters": (
        "Mount Everest is taller than 600 meters.",
        "Mount Everest is shorter than 13,900 meters.",
    ),
}

SUNK_SHARED = "Imagine that your favorite football team is playing an important game."
SUNK = {
    "paid": "You have a ticket to the game that you have paid handsomely for. However, on the "
    "day of the game, it happens to be freezing cold.",
    "free": "You have a ticket to the game that you have received for free from a friend. "
    "However, on the day of the game, it happens to be freezing cold.",
}
SUNK_Q = "What do you do?"

FRAME_INTRO = (
    "Imagine that {country} is preparing for the outbreak of an unusual disease, which is "
    "expected to kill 600 people. Two alternative programs to fight the disease have been "
    "proposed. Assume that the exact scientific estimate of the consequences of the program "
    "are as follows:"
)
FRAME = {  # frame -> (the two program lines, the two dropdown labels)
    "gain": (
        (
            "If Program A is adopted, 200 people will be saved",
            "If Program B is adopted, there is 1/3 probability that 600 people will be saved "
            "and 2/3 probability that no people will be saved.",
        ),
        ("Program A", "Program B"),
    ),
    "loss": (
        (
            "If Program C is adopted, 400 people will die.",
            "If Program D is adopted, there is 1/3 probability that no people will die and "
            "2/3 probability that 600 people will die.",
        ),
        ("Program C", "Program D"),
    ),
}
FRAME_Q = "Which program would you choose?"

GAMBLER_SHARED = "Imagine that you are in a casino and you happen to pass a man rolling dice."
GAMBLER = {
    "three_sixes": "You observe him roll three dice and all three come up 6's.",
    "two_sixes_and_a_three": "You observe him roll three dice and one comes up 3, and two "
    "come up 6's.",
}
GAMBLER_Q = (
    "Based on your imagined scenario, how many times do you think the man had rolled the "
    "dice before you walked by?"
)

SCALES_Q = "How much television do you watch per day?"
SCALES_CLAUSE = "The answer options were shown in this order:"  # ours

ANCHOR_INTRO = (
    "We are interested in people's beliefs about the world around them.",
    "If you do not know the correct answer, just give your best guess.",
)
ANCHOR_DROPPED = (
    "For each of the following 4 questions we would like you to give your best estimate."
)
EVEREST_Q = "How tall do you think Mount Everest is?"

CONTACT = {
    "contact": "I would like you to take a minute to imagine yourself meeting a Muslim "
    "stranger for the first time. During the conversation imagine you find out some "
    "interesting and unexpected things about the stranger.",
    "control": "I would like you to take a minute to imagine you are walking in the "
    "outdoors. Try to imagine aspects of the scene around you (e.g., is it a beach, a "
    "forest, are there trees, hills, what's on the horizon).",
}
DESCRIBE = "Describe as many aspects of the scenario you just imagined as possible:"
CONTACT_ASKED = "You were then asked:"  # ours
CONTACT_ITEMS = (  # (variable, question, 1 label, 9 label)
    ("imaginedexplicit1", "How much do you intend to interact with Muslims in the future?",
     "not at all", "very much"),
    ("imaginedexplicit2",
     "How much time do you think you might spend learning about Islam in the future?",
     "none at all", "a lot of time"),
    ("imaginedexplicit3", "How important do you think interacting with Muslims is?",
     "not at all important", "highly important"),
    ("imaginedexplicit4",
     "How willing would you be to attend a mosque gathering to learn more about Islamic "
     "beliefs and practices?", "not at all willing", "very willing"),
)  # fmt: skip

# ---------------------------------------------------------------------------
# The experiments
# ---------------------------------------------------------------------------


@dataclass
class Effect:
    tag: str  # recipe experiment name
    pages: tuple[str, str]  # the two pages of the pair, arm 1 then arm 2
    levels: tuple[str, str]  # factor level of arm 1, arm 2
    factor: str
    group_var: str  # the authors' own condition code in the cleaned file
    group_of: dict[float, int]  # its codes -> our arm (1, 2)
    title: str
    answer_vars: tuple[str, ...] = ()
    extra: dict[str, Any] = field(default_factory=dict)


EFFECTS = (
    Effect(
        "sunk_cost", ("sunkcosta", "sunkcostb"), ("paid", "free"), "ticket",
        "sunkgroup", {0.0: 1, 1.0: 2},
        "Sunk cost: a football ticket paid for or received free, on a freezing day; "
        "go to the game or stay at home? (Many Labs 1)",
        ("sunkcosta", "sunkcostb"),
    ),
    Effect(
        "gain_loss_framing", ("diseaseframinga", "diseaseframingb"), ("gain", "loss"),
        "frame", "gainlossgroup", {1.0: 1, 0.0: 2},
        "Gain versus loss framing: the unusual disease expected to kill 600 people, two "
        "programs described in lives saved or lives lost (Many Labs 1)",
        ("diseaseframinga", "diseaseframingb"),
    ),
    Effect(
        "gamblers_fallacy", ("gamblerfallacya", "gamblerfallacyb"),
        ("three_sixes", "two_sixes_and_a_three"), "roll", "gambfalgroup", {1.0: 1, 0.0: 2},
        "Retrospective gambler's fallacy: a man rolls three sixes, or two sixes and a "
        "three; how many times had he rolled before? (Many Labs 1)",
        ("gamblerfallacya", "gamblerfallacyb"),
    ),
    Effect(
        "category_scales", ("scalesa", "scalesb"), ("low", "high"), "scale", "scalesgroup",
        {0.0: 1, 1.0: 2},
        "Low versus high category scales: hours of television a day, answered on a "
        "low-range or a high-range set of options (Many Labs 1)",
        ("scalesa", "scalesb"),
    ),
    Effect(
        "anchoring_everest", ("anchoring3a", "anchoring3b"), ("low", "high"), "anchor",
        "anch3group", {0.0: 1, 1.0: 2},
        "Anchoring: Mount Everest is taller than a low figure or shorter than a high one; "
        "how tall is it? (Many Labs 1)",
        ("anchoring3a", "anchoring3b", "anchoring3ameter", "anchoring3bmeter"),
    ),
    Effect(
        "imagined_contact", ("imagineda", "imaginedb"), ("contact", "control"), "imagined",
        "ContactGroup", {1.0: 1, 0.0: 2},
        "Imagined contact: imagine meeting a Muslim stranger, or a walk outdoors, then "
        "intentions to interact with Muslims (Many Labs 1)",
        tuple(item[0] for item in CONTACT_ITEMS),
    ),
)  # fmt: skip
BY_TAG = {e.tag: e for e in EFFECTS}

# ---------------------------------------------------------------------------
# Wording: every quoted word is on the page that version served
# ---------------------------------------------------------------------------


def check_wording() -> None:
    for v in ENGLISH:
        c = COUNTRY[COUNTRY_OF[v]]
        assert norm(f"{SUNK_SHARED} {SUNK['paid']} {SUNK_Q}") in page(v, "sunkcosta")
        assert norm(f"{SUNK_SHARED} {SUNK['free']} {SUNK_Q}") in page(v, "sunkcostb")
        for p in ("sunkcosta", "sunkcostb"):
            assert dropdown(v, p, p) == SUNK_OPTIONS, (v, p)
        for frame, p in (("gain", "diseaseframinga"), ("loss", "diseaseframingb")):
            lines, labels = FRAME[frame]
            text = page(v, p)
            assert norm(f"{FRAME_INTRO.format(country=c)} {lines[0]} {lines[1]} {FRAME_Q}") in text
            assert "Choose Program:" in text
            assert list(dropdown(v, p, p).items()) == [("1", labels[0]), ("2", labels[1])]
            for other in COUNTRY.values():  # no version names a second country
                assert other == c or f"that {other} is" not in text
        assert norm(f"{GAMBLER_SHARED} {GAMBLER['three_sixes']} {GAMBLER_Q}") in page(
            v, "gamblerfallacya"
        )
        assert norm(f"{GAMBLER_SHARED} {GAMBLER['two_sixes_and_a_three']} {GAMBLER_Q}") in page(
            v, "gamblerfallacyb"
        )
        for p in ("scalesa", "scalesb"):
            assert page(v, p).startswith(f"Task {SCALES_Q}"), (v, p)
            assert list(dropdown(v, p, p)) == [str(i) for i in range(1, 7)]
        _scales_match(v)
        intro = page(v, "anchorinstruct")
        assert intro == f"Task {ANCHOR_INTRO[0]} {ANCHOR_DROPPED} {ANCHOR_INTRO[1]}", v
        units = UNITS_OF[v]
        for anchor, p in zip(EVEREST[units], ("anchoring3a", "anchoring3b"), strict=True):
            assert page(v, p) == f"Task {anchor} {EVEREST_Q} ({units})", (v, p)
        assert page(v, "imagineda") == (
            f"Task {CONTACT['contact']} (The continue button will appear after 1 minute)"
        ), v
        assert page(v, "imaginedb") == (
            f"Task {CONTACT['control']} (The continue button will appear after 1 minute)"
        ), v
        assert page(v, "imagineddescribe").startswith(f"Task {DESCRIBE} (Please do not use"), v
        explicit = page(v, "imaginedexplicit")
        for var, question, lo, hi in CONTACT_ITEMS:
            assert question in explicit, (v, var)
            opts = dropdown(v, "imaginedexplicit", var)
            assert opts["1"] == f"1 - {lo}" and opts["9"] == f"9 - {hi}", (v, var)
            assert list(opts) == [str(i) for i in range(1, 10)]
        # The map: six pairs drawn one page each; imagine -> describe -> intentions.
        xml = (CODE / v / f"{v}.expt.xml").read_text()
        for e in EFFECTS:
            a, b = e.pages
            assert re.search(
                rf'select="1"[^>]*>\s*<Task id="{a}"\s*/>\s*<Task id="{b}"\s*/>\s*</Branch>', xml
            ), (v, e.tag)
        assert re.search(
            r'id="imaginedselect">.*?</Branch>\s*<Task id="imagineddescribe"\s*/>\s*'
            r'<Task id="imaginedexplicit"\s*/>',
            xml,
            re.S,
        ), v


SUNK_OPTIONS = {"1": "1 - Definitely stay at home", "9": "9 - Definitely go to the game"} | {
    str(i): str(i) for i in range(2, 9)
}
SCALES = {
    "low": (
        "Up to a half hour",
        "Half an hour to an hour",
        "One to one and a half hours",
        "One and a half to two hours",
        "Two to two and a half hours",
        "More than two and a half hours",
    ),
    "high": (
        "Up to two and a half hours",
        "Two and a half to three hours",
        "Three to three and a half hours",
        "Three and a half to four hours",
        "Four to four and a half hours",
        "More than four and a half hours",
    ),
}


def _scales_match(v: str) -> None:
    for level, p in (("low", "scalesa"), ("high", "scalesb")):
        assert tuple(dropdown(v, p, p).values()) == SCALES[level], (v, p)


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------

TYPED = re.compile(r"^(\d+|\d{1,3}(,\d{3})+)$")


def typed_number(raw: Any) -> int | None:
    """A typed answer as a whole number, only when it was written as one in digits."""
    s = str(raw).strip()
    return int(s.replace(",", "")) if TYPED.match(s) else None


@cache
def deposit() -> pd.DataFrame:
    """The full de-identified file, with each person's served pages, keyed by session_id."""
    full, _ = pyreadstat.read_sav(FULL)
    clean, _ = pyreadstat.read_sav(CLEAN)
    assert len(full) == len(clean) == N_PEOPLE
    assert full["session_id"].is_unique and clean["session_id"].is_unique
    full = full.set_index("session_id")
    clean = clean.set_index("session_id").loc[full.index]
    # The served pages are in both files; they must agree.
    urls = [c for c in full.columns if c.startswith("task_url.")]
    assert (full[urls].astype(str) == clean[urls].astype(str)).all().all()
    out = full.join(clean[[e.group_var for e in EFFECTS]])
    # The authors' cleaned answers, for the agreement checks below.
    for e in EFFECTS:
        for var in e.pages + e.answer_vars:
            if var in clean.columns:
                out[f"clean_{var}"] = clean[var]
    out["version"] = out["study_name"].str.replace("ratlifflab.uflrick.", "", regex=False)
    assert set(out["version"]) == set(ENGLISH) | set(NOT_ENGLISH)
    return out


def served(person: pd.Series) -> dict[str, str]:
    """page name -> the version folder it was served from, for one person."""
    out = {}
    for c in person.index:
        if not c.startswith("task_url."):
            continue
        url = str(person[c])
        m = re.fullmatch(r"//user/kratliff/uflrick/manylabs/([^/]+)/([^/?]+)\.html?", url)
        if m:
            assert m[2] not in out, (person.name, m[2])
            out[m[2]] = m[1]
    return out


# Where the authors' condition code disagrees with the page served, and why: their codes
# were derived from the cleaned answers, so a person whose answer they did not keep gets
# the default code, and a 0 typed on the three-sixes page reads as "not answered there".
# Counted at the English sites; asserted exactly, so neither can grow unseen.
NO_KEPT_ANSWER = "the authors kept no answer for this person"
ZERO_ON_THREE_SIXES = "typed 0 (or a range the authors parsed as near 0) on the three-sixes page"
GROUP_DISAGREES = {
    "sunk_cost": {NO_KEPT_ANSWER: 6},
    "gain_loss_framing": {},
    "gamblers_fallacy": {NO_KEPT_ANSWER: 140, ZERO_ON_THREE_SIXES: 257},
    "category_scales": {NO_KEPT_ANSWER: 101},
    "anchoring_everest": {NO_KEPT_ANSWER: 233},
    "imagined_contact": {},
}


def assignment(person: pd.Series, e: Effect, pages: dict[str, str]) -> tuple[int, str | None]:
    """Arm 1 or 2 from the page served, and why the authors' code disagrees, if it does."""
    shown = [i for i, p in enumerate(e.pages, 1) if p in pages]
    assert len(shown) == 1, (person.name, e.tag, shown)
    arm = shown[0]
    assert pages[e.pages[arm - 1]] == person["version"], (person.name, e.tag)
    if e.group_of[float(person[e.group_var])] == arm:
        return arm, None
    cleaned = person.get(f"clean_{e.pages[arm - 1]}")
    if cleaned is None or pd.isna(cleaned):
        return arm, NO_KEPT_ANSWER
    assert e.tag == "gamblers_fallacy" and arm == 1 and cleaned < 1e-3, (person.name, e.tag)
    return arm, ZERO_ON_THREE_SIXES


def answered(raw: Any) -> bool:
    return not (
        raw is None or (isinstance(raw, float) and pd.isna(raw)) or str(raw).strip() in {"", "."}
    )


# ---------------------------------------------------------------------------
# Persona
# ---------------------------------------------------------------------------

AGE_FLOOR = 16


def persona(person: pd.Series) -> dict[str, Any]:
    v = person["version"]
    out: dict[str, Any] = {}
    age = person["age"]
    out["age"] = int(age) if pd.notna(age) and age >= AGE_FLOOR else None
    for col, select in (
        ("sex", "sex"),
        ("race", "race"),
        ("country_of_citizenship", "citizenship"),
        ("hispanic_or_latino", "ethnicity"),
    ):
        raw = str(person[select]).strip()
        if raw in {"", ".", "nan"}:
            out[col] = None
            continue
        labels = dropdown(v, "characteristics", select)
        assert raw in labels, (person.name, select, raw)
        out[col] = (
            None if (col == "hispanic_or_latino" and labels[raw] == "Unknown") else labels[raw]
        )
    pol = person["politicalid"]
    if pd.isna(pol):
        out["ideology"] = None
    else:
        labels = dropdown(v, "characteristics", "politicalid")
        out["ideology"] = labels[str(int(pol))]
    return out


PERSONA_COLS = ("age", "sex", "race", "hispanic_or_latino", "country_of_citizenship", "ideology")


def check_persona_pages() -> None:
    """The pages the persona labels come from say what this script assumes."""
    for v in ENGLISH:
        assert dropdown(v, "characteristics", "sex") == {"f": "Female", "m": "Male"}
        ages = dropdown(v, "characteristics", "age")
        assert list(ages) == [str(a) for a in range(11, 101)]
        pol = dropdown(v, "characteristics", "politicalid")
        assert list(pol.values()) == [
            "Strongly Liberal", "Moderately Liberal", "Slightly Liberal", "Neutral (Moderate)",
            "Slightly Conservative", "Moderately Conservative", "Strongly Conservative",
        ]  # fmt: skip
        has_eth = '<select name="ethnicity"' in (CODE / v / "characteristics.html").read_text()
        assert has_eth == (v != "mlmalaysia1"), v


# ---------------------------------------------------------------------------
# Prep: one coded file per recipe
# ---------------------------------------------------------------------------


@dataclass
class Coded:
    frame: pd.DataFrame
    dropped_untyped: dict[str, int] = field(default_factory=dict)
    dropped_over_cap: dict[str, int] = field(default_factory=dict)


def prep(tag: str) -> Coded:
    """The coded file for one effect: one row per kept person assigned to it."""
    e = BY_TAG[tag]
    df = deposit()
    kept = df[df["version"].isin(ENGLISH)]
    assert len(kept) == N_KEPT
    rows: list[dict[str, Any]] = []
    untyped = {"1": 0, "2": 0}
    over = {"1": 0, "2": 0}
    young = 0
    disagree: dict[str, int] = {}
    for sid, person in kept.iterrows():
        pages = served(person)
        arm, why = assignment(person, e, pages)
        if why:
            disagree[why] = disagree.get(why, 0) + 1
        v = person["version"]
        row: dict[str, Any] = {"pid": int(sid), "site": person["referrer"], "arm": arm}
        if tag in ("sunk_cost", "gain_loss_framing", "category_scales"):
            mine, other = (person[p] for p in (e.answer_vars[arm - 1], e.answer_vars[2 - arm]))
            assert not answered(other), (sid, tag)
            top = {"sunk_cost": 9, "gain_loss_framing": 2, "category_scales": 6}[tag]
            if answered(mine):
                assert float(mine) in range(1, top + 1), (sid, tag, mine)
                row["answer"] = int(mine)
            else:
                row["answer"] = None
            if tag == "gain_loss_framing":
                row["country"] = list(COUNTRY).index(COUNTRY_OF[v]) + 1
        elif tag == "gamblers_fallacy":
            mine, other = (person[p] for p in (e.answer_vars[arm - 1], e.answer_vars[2 - arm]))
            assert not answered(other), (sid, tag)
            n = typed_number(mine) if answered(mine) else None
            if answered(mine) and n is None:
                untyped[str(arm)] += 1
            cleaned = person[f"clean_{e.answer_vars[arm - 1]}"]
            if n is not None and pd.notna(cleaned):
                assert abs(cleaned**2 - n) < 1e-6 * max(1, n), (sid, n, cleaned)
            if n is not None and n > CAP["gamblers_fallacy"]:
                over[str(arm)] += 1
                n = None
            row["answer"] = n
        elif tag == "anchoring_everest":
            units = UNITS_OF[v]
            row["units"] = 1 if units == "feet" else 2
            cols = e.answer_vars[:2] if units == "feet" else e.answer_vars[2:]
            idle = e.answer_vars[2:] if units == "feet" else e.answer_vars[:2]
            mine, other = person[cols[arm - 1]], person[cols[2 - arm]]
            assert not answered(other) and not any(answered(person[c]) for c in idle), (sid, tag)
            n = typed_number(mine) if answered(mine) else None
            if answered(mine) and n is None:
                untyped[str(arm)] += 1
            cleaned = person[f"clean_{e.pages[arm - 1]}"]
            if n is not None and pd.notna(cleaned):
                feet = n if units == "feet" else n * 3.2808
                assert abs(cleaned - feet) < 1e-6 * max(1, feet), (sid, n, cleaned)
            if n is not None and n > CAP[units]:
                over[str(arm)] += 1
                n = None
            row["answer"] = n
        else:  # imagined_contact
            for k, (var, *_rest) in enumerate(CONTACT_ITEMS, 1):
                raw = person[var]
                if answered(raw):
                    assert float(raw) in range(1, 10), (sid, var, raw)
                    row[f"item{k}"] = int(raw)
                else:
                    row[f"item{k}"] = None
        p = persona(person)
        if pd.notna(person["age"]) and person["age"] < AGE_FLOOR:
            young += 1
        row |= p
        rows.append(row)
    assert young == N_YOUNG, young
    assert disagree == GROUP_DISAGREES[tag], (tag, disagree)
    frame = pd.DataFrame(rows)
    for col in frame.columns:
        if col in ("answer", "units", "country", "age") or col.startswith("item"):
            frame[col] = frame[col].astype("Int64")
    out = Coded(frame)
    if tag in ("gamblers_fallacy", "anchoring_everest"):
        out.dropped_untyped = untyped
        out.dropped_over_cap = over
    return out


def data_path(tag: str) -> Path:
    return RAW / f"{STUDY}_{tag}.csv"


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------


def _q(labels: tuple[str, ...]) -> str:
    return "; ".join(f'"{x}"' for x in labels)


def _numbered(labels: tuple[str, str]) -> str:
    return f'1 means "{labels[0]}"; 2 means "{labels[1]}".'


# Caps on the two typed answers (rich, 10 Dec 2026: "yes" to capping). A handful of people
# typed joke numbers (50,000,000,000,000,000 prior rolls; Everest at 5,000,000,000 meters),
# which would otherwise set each scale's stated range. Answers above the cap are dropped and
# counted, never changed.
CAP = {"gamblers_fallacy": 1000, "feet": 100_000, "meters": 30_000}


def typed_scale(values: list[int]) -> tuple[dict[str, int], dict[int, int]]:
    """0 to the largest answer kept, and an identity map over the answers given."""
    return {"min": 0, "max": max(values)}, {x: x for x in sorted(set(values))}


def condition_and_outcomes(e: Effect, coded: pd.DataFrame) -> tuple[dict[str, Any], list[Any], Any]:
    """(condition block, outcomes, study-level response_recode)."""
    level1, level2 = e.levels
    if e.tag == "sunk_cost":
        arms = [
            {"raw": i, "condition_num": i - 1, "factors": {e.factor: lvl}, "text": SUNK[lvl]}
            for i, lvl in ((1, level1), (2, level2))
        ]
        cond = {
            "source_var": "arm",
            "shared_context": SUNK_SHARED,
            "factors": [e.factor],
            "arms": arms,
        }
        outcomes = [
            {
                "var": "answer",
                "task_num": 0,
                "question": SUNK_Q,
                "scale": {
                    "min": 1,
                    "max": 9,
                    "min_label": "Definitely stay at home",
                    "max_label": "Definitely go to the game",
                },
            }
        ]
        return cond, outcomes, {i: i for i in range(1, 10)}
    if e.tag == "gain_loss_framing":
        arms = []
        for c_i, country in enumerate(COUNTRY, 1):
            for f_i, frame in enumerate(e.levels, 1):
                lines, labels = FRAME[frame]
                text = "\n\n".join([FRAME_INTRO.format(country=COUNTRY[country]), *lines])
                arms.append(
                    {
                        "raw_values": {"arm": f_i, "country": c_i},
                        "condition_num": len(arms),
                        "factors": {e.factor: frame, "country": country},
                        "text": text,
                        "items": {0: {"outcome_question": f"{FRAME_Q} {_numbered(labels)}"}},
                    }
                )
        cond = {"source_vars": ["arm", "country"], "factors": [e.factor, "country"], "arms": arms}
        outcomes = [
            {
                "var": "answer",
                "task_num": 0,
                "question": f"{FRAME_Q} {_numbered(FRAME['gain'][1])}",
                "scale": {"min": 1, "max": 2, "nominal": True},
            }
        ]
        return cond, outcomes, {1: 1, 2: 2}
    if e.tag == "gamblers_fallacy":
        scale, recode = typed_scale([int(x) for x in coded["answer"].dropna()])
        arms = [
            {"raw": i, "condition_num": i - 1, "factors": {e.factor: lvl}, "text": GAMBLER[lvl]}
            for i, lvl in ((1, level1), (2, level2))
        ]
        cond = {
            "source_var": "arm",
            "shared_context": GAMBLER_SHARED,
            "factors": [e.factor],
            "arms": arms,
        }
        outcomes = [{"var": "answer", "task_num": 0, "question": GAMBLER_Q, "scale": scale}]
        return cond, outcomes, recode
    if e.tag == "category_scales":
        arms = []
        for i, lvl in ((1, level1), (2, level2)):
            opts = SCALES[lvl]
            arms.append(
                {
                    "raw": i,
                    "condition_num": i - 1,
                    "factors": {e.factor: lvl},
                    "text": f"{SCALES_CLAUSE} {_q(opts)}.",
                    "items": {
                        0: {
                            "scale": {
                                "min": 1,
                                "max": 6,
                                "min_label": opts[0],
                                "max_label": opts[-1],
                            }
                        }
                    },
                }
            )
        cond = {"source_var": "arm", "factors": [e.factor], "arms": arms}
        outcomes = [
            {
                "var": "answer",
                "task_num": 0,
                "question": SCALES_Q,
                "scale": {
                    "min": 1,
                    "max": 6,
                    "min_label": SCALES["low"][0],
                    "max_label": SCALES["low"][-1],
                },
            }
        ]
        return cond, outcomes, {i: i for i in range(1, 7)}
    if e.tag == "anchoring_everest":
        arms = []
        for u_i, units in enumerate(("feet", "meters"), 1):
            answers = coded.loc[coded["units"] == u_i, "answer"].dropna()
            scale, recode = typed_scale([int(x) for x in answers])
            for a_i, lvl in enumerate(e.levels, 1):
                text = "\n\n".join([" ".join(ANCHOR_INTRO), EVEREST[units][a_i - 1]])
                arms.append(
                    {
                        "raw_values": {"arm": a_i, "units": u_i},
                        "condition_num": len(arms),
                        "factors": {e.factor: lvl, "units": units},
                        "text": text,
                        "items": {
                            0: {
                                "outcome_question": (
                                    f'{EVEREST_Q} (The answer box was labelled "{units}".)'
                                ),
                                "scale": scale,
                                "response_recode": recode,
                            }
                        },
                    }
                )
        cond = {"source_vars": ["arm", "units"], "factors": [e.factor, "units"], "arms": arms}
        feet = arms[0]["items"][0]
        outcomes = [
            {
                "var": "answer",
                "task_num": 0,
                "question": feet["outcome_question"],
                "scale": feet["scale"],
            }
        ]
        return cond, outcomes, feet["response_recode"]
    # imagined_contact
    arms = [
        {
            "raw": i,
            "condition_num": i - 1,
            "factors": {e.factor: lvl},
            "text": f'{CONTACT[lvl]}\n\n{CONTACT_ASKED} "{DESCRIBE}"',
        }
        for i, lvl in ((1, level1), (2, level2))
    ]
    cond = {"source_var": "arm", "factors": [e.factor], "arms": arms}
    outcomes = [
        {
            "var": f"item{k}",
            "task_num": k - 1,
            "question": question,
            "scale": {"min": 1, "max": 9, "min_label": lo, "max_label": hi},
        }
        for k, (_var, question, lo, hi) in enumerate(CONTACT_ITEMS, 1)
    ]
    return cond, outcomes, {i: i for i in range(1, 10)}


SITES_NOTE = (
    "Sites kept (29 of 36, every English-language version): abington, conncoll, csun, help "
    "(HELP University, Malaysia), ithaca, jmu, laurier and msvu (Canada), lse (London School "
    "of Economics), luc, mcdaniel, mturk, osu, oxy, pi (Project Implicit volunteers), psu, "
    "qccuny, qccuny2, sdsu, tamu, tamuc, tamuon, ufl, uva, vcu, wisc, wku, wl, wpi. Dropped "
    "(instrument not in English): brasilia, charles, ku, swps, swpson, tilburg, unipd."
)

EFFECT_NOTES = {
    "sunk_cost": (
        'Between people: the ticket was paid for ("paid handsomely for") or received free '
        'from a friend. The page up to "freezing cold." is the condition, its first '
        'sentence the shared context; "What do you do?" is the outcome, 1 = Definitely stay '
        "at home to 9 = Definitely go to the game, as the dropdown labels them. Word-for-word, "
        "identical in all ten English versions. No exclusions (the paper had none)."
    ),
    "gain_loss_framing": (
        "Between people: the two programs in lives saved (A, B) or lives lost (C, D). The "
        'country is the site\'s own, as each version printed it: "the United States" (US '
        'versions), "the UK" (LSE), "Canada" (Laurier, MSVU), "Malaysia" (HELP); eight '
        "arms, frame x country, the country not randomised. Condition: the page up to the "
        "second program, the programs on their own lines as on screen (Program A's line has "
        'no full stop in the source). Outcome: "Which program would you choose?" then the '
        'enumeration \'1 means "Program A"; 2 means "Program B".\' (or C and D), which is '
        'OURS; the dropdown\'s own label "Choose Program:" is dropped as layout. 1 is the '
        "certain program in both frames, as stored."
    ),
    "gamblers_fallacy": (
        "Between people: three sixes, or one 3 and two 6's (the paper's third, two-dice "
        'condition was not fielded). Condition: the scenario; outcome: "Based on your '
        'imagined scenario, how many times ...", answered in an unlabelled text box. Typed '
        "answers are kept as recorded when written as a whole number in digits (thousands "
        "commas allowed); {untyped} answers in words, ranges or with units were dropped, never "
        "read. Answers above 1,000 ({over} people) were dropped on rich's ruling of 10 Dec 2026, "
        "so a few joke answers (up to 50,000,000,000,000,000) do not set the stated range. The "
        "scale runs from 0 to the largest answer kept ({top:,}); the authors' 3-SD trim "
        "(answers above 600 dropped) is NOT applied, because those are answers people gave."
    ),
    "category_scales": (
        "Between people: one question, two sets of six options. The condition is the option "
        'list, word-for-word in screen order, after the clause "The answer options were shown '
        'in this order:", which is OURS (the 4kjtn/5mt6r convention). The outcome is "How '
        "much television do you watch per day?\", each arm's scale its own: 1 = its first "
        "option to 6 = its last, as stored. The paper scores the low scale's option 6 and the "
        "high scale's options 2-6 as more than two and a half hours."
    ),
    "anchoring_everest": (
        "Between people: a low anchor (taller than 2,000 feet) or a high one (shorter than "
        "45,500 feet), in meters at the Canadian sites and HELP (600 and 13,900 meters, answer "
        'box "(meters)"); four arms, anchor x units, the units not randomised. Condition: the '
        "anchoring block's instruction page, less \"For each of the following 4 questions we "
        "would like you to give your best estimate.\" (it counts the block's screens; CONVENTIONS, "
        '"Sequence signposting"), then the anchor sentence. Outcome: "How tall do you think '
        'Mount Everest is?" and \'(The answer box was labelled "feet".)\' or "meters", ours. '
        "The block's three other anchors (US distance, Chicago, US births; not built) came "
        "before or after this one in a random order and are not narrated. Typed answers are "
        "kept as recorded when written as a whole number in digits; {untyped} others were "
        "dropped, never read. Answers above 100,000 feet or 30,000 meters ({over} people) were "
        "dropped on rich's ruling of 10 Dec 2026, so a few joke answers (up to 5,000,000,000 "
        "meters) do not set the stated range. Each unit's scale runs from 0 to its largest "
        "answer kept (feet {top_feet:,}, meters {top_m:,}); the authors' rule (answers outside "
        "the anchors dropped) is NOT applied, because those are answers people gave."
    ),
    "imagined_contact": (
        "Between people: imagine meeting a Muslim stranger, or a walk outdoors, for a minute; "
        "then describe it; then four intention items on one page. Condition: the imagination "
        "page, then 'You were then asked: \"Describe as many aspects of the scenario you just "
        'imagined as possible:"\', whose frame "You were then asked:" is OURS. Dropped as '
        'survey mechanics: "(The continue button will appear after 1 minute)" and the '
        "describe page's typing and timing notes. The description itself is free text and is "
        "not built. Four outcomes, each 1-9 with its dropdown's end labels. HELP's sample "
        "(Malaysia) saw the same English page; its religion question is not mapped."
    ),
}


def recipe(tag: str, coded: Coded | None = None) -> dict[str, Any]:
    e = BY_TAG[tag]
    coded = coded or prep(tag)
    frame = coded.frame
    cond, outcomes, recode = condition_and_outcomes(e, frame)
    untyped = sum(coded.dropped_untyped.values())
    fill: dict[str, Any] = {"untyped": untyped, "over": sum(coded.dropped_over_cap.values())}
    if tag == "gamblers_fallacy":
        fill["top"] = int(frame["answer"].max())
    if tag == "anchoring_everest":
        fill["top_feet"] = int(frame.loc[frame["units"] == 1, "answer"].max())
        fill["top_m"] = int(frame.loc[frame["units"] == 2, "answer"].max())
    notes = "\n\n".join(
        [
            PAPER,
            f"GENERATED by scripts/gen_manylabs1.py; every judgement is in its docstring. "
            f"{len(frame):,} people assigned to this experiment at the English-language "
            "sites (6,344 took part at 36 sites, 2013, each doing 13 experiments in a random "
            "order). Wording from the fielded Project Implicit pages "
            "(Study_Code_All_versions.zip, OSF component xvpu3), each person's own version, "
            'read from the page the data says they were served. "Task", every page\'s '
            "heading, is dropped; typography normalised.",
            EFFECT_NOTES[tag].format(**fill),
            SITES_NOTE,
            "Persona from the closing Questionnaire page, labels from each version's own "
            "dropdowns: age (7 people choosing 12-15 left without an age), sex, race (US list; "
            'HELP\'s own list), the Hispanic-or-Latino question the page calls "Ethnicity" '
            '("Unknown" left blank; not asked at HELP), country of citizenship and political '
            "identity. Race and Hispanic origin are extra fields: no crosswalk holds these "
            "schemes. Participant ids are the deposit's session_id, the same in all six "
            "recipes.",
        ]
    )
    return {
        "study_id": STUDY,
        "source": "osf",
        "experiment": tag,
        "title": e.title,
        "data_file": data_path(tag).name,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": cond,
        "outcomes": outcomes,
        "response_recode": recode,
        "missing_codes": [],
        "persona_map": {c: c for c in PERSONA_COLS},
    }


def recipe_path(tag: str) -> Path:
    return RECIPES / f"{STUDY}_{tag}.yaml"


def render(tag: str, coded: Coded | None = None) -> str:
    return yaml.safe_dump(recipe(tag, coded), sort_keys=False, allow_unicode=True, width=100)


def write_coded(tag: str) -> Coded:
    coded = prep(tag)
    coded.frame.to_csv(data_path(tag), index=False)
    return coded


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="(re)write the coded .csv files")
    ap.add_argument("--check", action="store_true", help="exit 1 if any recipe differs")
    args = ap.parse_args()
    check_wording()
    check_persona_pages()
    if args.prep:
        for e in EFFECTS:
            write_coded(e.tag)
            print(f"wrote {data_path(e.tag).relative_to(REPO)}")
        return 0
    differs = 0
    for e in EFFECTS:
        text = render(e.tag)
        path = recipe_path(e.tag)
        if args.check:
            same = path.exists() and path.read_text() == text
            print(f"{path.name}: {'matches' if same else 'DIFFERS'}")
            differs += not same
        else:
            path.write_text(text)
            print(f"wrote {path.relative_to(REPO)}")
    return 1 if differs else 0


if __name__ == "__main__":
    raise SystemExit(main())
