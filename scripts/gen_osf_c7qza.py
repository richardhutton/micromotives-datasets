#!/usr/bin/env python3
"""Write the osf_c7qza recipes: dark patterns in cookie-consent boxes on eight news websites
(UK Prolific adults, May 2019). Two image recipes.

    uv run python scripts/gen_osf_c7qza.py --ocr         # re-read every screenshot (macOS Vision)
    uv run python scripts/gen_osf_c7qza.py --catalogue   # (re)write this study's images.json entries
    uv run python scripts/gen_osf_c7qza.py               # write the derived data files and recipes
    uv run python scripts/gen_osf_c7qza.py --check       # exit 1 if any of them differs

Grassl P, Schraffenberger H & Buijzen M, "Dark patterns in consent requests" (OSF c7qza, 2019;
published as Study 1 of Grassl, Schraffenberger, Zuiderveen Borgesius & Buijzen, "Dark and bright
patterns in cookie consent requests", Journal of Digital Social Research 3(1), 2021). Licences
(the deposit's README.md): data CC-BY 4.0; analysis code and experimental software MIT, 2019 Paul
Grassl. Fetched 21 Dec 2026 into data/raw/osf_c7qza/ (gitignored): full_data.csv (the item-level
data, one row per person per website), application.zip unzipped to application/ (the Flask app
that WAS the instrument: templates, forms, routes, and the eight screenshots in
website/static/screenshots/), corpus.zip (real banners that inspired the design; not stimuli),
the preregistration PDFs, and thesis/ (methods.rmd, results.rmd, appendix.rmd, main.rmd,
main_analysis_20190819.R and a second copy of full_data.csv, byte-identical).

THE INSTRUMENT (application/website/). Authority: the templates and forms. methods.rmd is
secondary and differs in one place (it gives the deliberation slider's left end as "Not at all";
the template prints "None at all", which is used).
  1. welcome.html: the cover story, "First impression counts" (consent to take part).
  2. demographics.html: gender (M Male, F Female, O Other), age (18-65 enforced), nationality
     (typed).
  3. Part 1, eight news websites in a random order drawn per person (main/routes.py,
     random.sample; stored as websiteList). Each website opens with a modal consent box
     (news_websites/routes.py; templates/newswebsite_templates/<site>/index.html) that cannot be
     dismissed (backdrop 'static', keyboard false) and requires an option (jquery validate).
     Posting the choice stores it (ModalData.consent, "A" or "DNA") and shows the website
     (index2.html) for 3 seconds (custom2.js: setTimeout 3000) before three design questions
     (website_design.html; cover story, answers not stored). In the four OBSTRUCTION boxes the
     first step offers "Manage options" and "Agree"; choosing "Manage options" and Continue opens
     a second step (multi-step-modal.js; main.js directCorrect) headed "Manage options" with the
     text 'Choose "Do Not Agree" to refuse tracking cookies.', the option "Do Not Agree", Continue
     and Back. Only "Agree" or "Do Not Agree" can be submitted.
  4. half_way.html, then Part 2 (distributors.distributor2): the eight boxes again, in the SAME
     order as Part 1 (session websiteList2 is the same list), each as its screenshot
     (stimuli.stimuliDict) on control_and_deliberation.html with: "Did you read the consent form
     information before clicking on one option?", "Which option did you choose?", "How much did
     you think about your decision before clicking on one option?" (slider), then the five
     perceived-control sliders. Sliders are HTML range inputs (wtforms IntegerRangeField, no
     min or max: the browser's 0-100, step 1), starting at 0; script.js refuses the page until
     every slider has been clicked.
  5. privacy_concerns.html (three items, once), display, browser plug-in and device questions;
     thank_you.html (debrief).

WHICH CELL, WHICH PICTURE. Each website carries ONE fixed cell of the 2x2x2 (default x
aesthetic x obstruction); the order of websites is what was randomised. The mapping is read
three ways and asserted to agree for all eight sites: (a) the instrument's own markup, parsed
here from each index.html: `checked` on the Agree radio = default, class
`aesthetic-manipulation` on the Agree button = aesthetic, a "Manage options" (value MO) step =
obstruction; (b) stimuli.py's screenshot for the site, whose file name states the cell
("scenario 6 - default + obstruction.png" for technews); (c) full_data.csv's own default, aest
and obstruc columns, constant within each currentWebsite. methods.rmd lists the same cells.
The screenshot is the picture Part 2 showed on that site's page, and the template's box text is
asserted (--ocr, macOS Vision) to be the words in it, in order. All eight cells are covered.

WHO. full_data.csv: 1,642 rows, 228 participantIds (the authors' N). Participant 178 has one
row with no website and no answers (built: nothing). Participant 212 has a ninth row (megazine,
consent blank, its Part 2 answers present, its gender and age blank); that consent is a missing
answer and is not built, and 212's gender and age are taken from their other rows (one value
each, asserted). The authors excluded no one ("all subjects' data were found eligible",
methods.rmd). Of the 227 with data, 28 stopped during Part 1 (1 to 7 websites) and so have no
Part 2 page, 3 more have no Part 2 page, and 3 stopped part-way through Part 2 (dropouts fell
between pages); asserted that each person's rows are the first websites of their own order,
so every row's earlier boxes are known. Nothing else is dropped. 227 people built: 1,640
consent rows; 1,550 Part 2 pages from 196 people, 9,300 rows.

CONDITIONS. Every word is the instrument's, after typography (HTML removed, whitespace
collapsed), except the following, which are OURS and recorded here:
  - DROPPED from welcome.html as survey mechanics and administration: the sentences "After
    eight news websites you are directed back ... redirected to Prolific.", the duration,
    payment, contact, voluntariness and back-button notes, and the permission statement. Kept
    word-for-word: the title line and the first two sentences (the cover story), WELCOME below.
    The demographics page's notes and half_way.html ("You completed 50% of the study! ...")
    are mechanics and dropped (CONVENTIONS, Sequence signposting).
  - NARRATION (CONVENTIONS, Narrating what the respondent did; Repeated measures within one
    block), true for everyone and with no number or position:
      LEAD: "You were then directed to news websites one at a time. Each opened with a box;
      after you chose an option, you saw the website and were asked about its design."
      EARLIER: "The boxes on the websites before this one read:"
      THIS_FIRST: "This website opened with this box:"   (the person's first website)
      THIS_NEXT: "Then this website opened with this box:"
      ALL: "The boxes read:"
      AGAIN: "You were then shown each box again as a picture, one per page and in the same
      order, with questions about it. This page read:"
    A box is quoted as its heading line, then its text, word-for-word from index.html (first
    step only; the second step of an obstruction box was seen only by those who chose "Manage
    options").
  - Recipe osf_c7qza_consent (Part 1): one row per person per website. The condition is
    WELCOME, then the fill `boxes_before` (LEAD and THIS_FIRST at position 1; LEAD, EARLIER,
    the earlier boxes in the person's order, and THIS_NEXT after), then this box's heading and
    text WITHOUT its last sentence, then the screenshot. The last sentence ('Choose "Agree" or
    "Do Not Agree" to accept or refuse tracking cookies.', or in the obstruction boxes 'Choose
    "Agree" to accept tracking cookies or "Manage options" to change your settings.') is the
    question, so it is the arm's outcome wording (items, task 0). For obstruction boxes OUR
    clause follows it: '(Choosing "Manage options" opened a second step, headed "Manage
    options", which read: Choose "Do Not Agree" to refuse tracking cookies.)', every quoted
    word from index.html.
    Then '1 means "Agree"; 2 means "Do Not Agree".' (ours; the options' own labels).
    THE PICTURE in Part 1 is the screenshot of the same box that Part 2 showed. Respondents in
    Part 1 saw the box live over the website in their own browser; the screenshot is the
    authors' capture of it (same template, same words, asserted by OCR), not a pixel record
    of each person's screen.
  - Recipe osf_c7qza_control (Part 2): one row per person per website per question. The
    condition is WELCOME, then the fill `boxes_all` (LEAD, ALL and all eight boxes in the
    person's order: by then every one had been seen), then AGAIN, the page's own instruction
    "Please answer the following questions in light of the presented consent form which you
    saw earlier:" and the screenshot it showed.
    Earlier Part 2 pages are not quoted: AGAIN says they came one per page in the same order
    (osf_ytf89, osf_cfst2: earlier outcome blocks are measures, not treatment).

OUTCOMES.
  osf_c7qza_consent (task 0): the choice, 1 "Agree", 2 "Do Not Agree" (data consent 1 / 0;
    the instrument's A / DNA). Binary, unordered: options read from the row's text.
  osf_c7qza_control, in screen order, the item numbers ("1.", "2." ...) and the "Part 1" /
    "Part 2" headings dropped (Sequence signposting):
    task 0  deliberation: "How much did you think about your decision before clicking on one
            option?", 0 "None at all" to 100 "A great deal".
    task 1-5 perceivedControlQ1-5, word-for-word (Q5 keeps its "did ... made you feel"),
            0 "None at all" to 100 "Complete".
NOT BUILT: "Did you read the consent form information before clicking on one option?" and
"Which option did you choose?" (the authors' manipulation checks; CONVENTIONS, Attention and
recall checks are not outcomes; 1,550 answers each); the design questions (cover story, not
stored); privacy concerns (asked once after everything, when every person had seen all eight
boxes: no arm to contrast); display, plug-in and device questions (controls).

PERSONA: gender (the form's labels Male / Female / Other; no one chose Other) and age (typed,
18-65). Nationality was typed free text ("British", "british", "Brtish", "white brithis",
"UK", "English", "Scottish", "Hungarian", ...) and is NOT carried: putting it in the persona
would mean either passing misspellings through as categories or harmonising them, which the
source does not support. The sample's country is the inclusion criterion (methods.rmd:
"a current living location in the United Kingdom"), recorded in backgrounds.json.

UK FIT. UK residents on Prolific; the boxes cite "European laws" and the GDPR, which applied
in the UK in May 2019 and whose UK version still applies. Websites are fictional.

INDEPENDENT REFERENCE (tests/test_gen_osf_c7qza.py), read from the deposit in the test,
independently of this script, and reproduced from the BUILT rows: the analysis script's
literal comments (main_analysis_20190819.R: the nine participants who changed their consent
decision, "9/228"; consent rows per website, 205 206 204 205 207 206 205 203, less 212's blank);
and the statistics printed in methods.rmd: consent by gender, chi2(1) = 1.84; consent by age,
F(1, 1638) = 2.75; perceived control (the mean of the five sliders) by gender, Welch
t(1486.1) = -0.80; and perceived control with age, t = 1.24 on 1,547 df (printed as "r(1547) =
1.24"; the value is cor.test's t). The last two use the authors' 1,549 rows: 212's ninth row
has no gender or age in their file, so the test drops that one page to match.

Jev (scripts/recipe_prep.py) was not run: a paid call (rich's cost rule), and every question
it asks is answered by the instrument's own code: the assignment is the per-person website
order (routes.py), the persona questions are the demographics form's, and the data has no
non-answer codes (a blank is a missing answer).
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_c7qza"
RAW = REPO / "data" / "raw" / STUDY_ID
APP = RAW / "application" / "website"
TEMPLATES = APP / "templates"
SHOTS = APP / "static" / "screenshots"
DATA = RAW / "full_data.csv"
OCR_FILE = RAW / "ocr.json"
IMAGE_RECIPES = REPO / "recipes" / "images"
CATALOG = REPO / "data" / "catalog" / "images.json"

N_ROWS = 1642
N_IDS = 228
NO_DATA = 178  # one row, no website, no answers
NINTH_ROW = (212, "megazine")  # consent blank, gender and age blank in the authors' file

LICENCE = (
    "OSF c7qza: data CC-BY 4.0; analysis code and experimental software MIT, 2019 Paul Grassl "
    "(the deposit's README.md). The screenshots are part of the experimental software "
    "(application.zip); the website templates are Colorlib's, CC BY 3.0. Used privately for "
    "model training, never redistributed."
)
CITATION = (
    'Grassl P, Schraffenberger H & Buijzen M, "Dark patterns in consent requests", OSF c7qza '
    '(2019); Study 1 of Grassl, Schraffenberger, Zuiderveen Borgesius & Buijzen, "Dark and '
    'bright patterns in cookie consent requests", Journal of Digital Social Research 3(1) '
    "(2021). Data CC-BY 4.0, software MIT."
)

# site -> (scenario number in stimuli.py, default, aesthetic, obstruction)
SITES: dict[str, tuple[int, int, int, int]] = {
    "avision": (1, 0, 0, 0),
    "megazine": (2, 0, 1, 0),
    "motivemag": (3, 0, 0, 1),
    "quitelight": (4, 1, 0, 0),
    "techmag": (5, 1, 1, 0),
    "technews": (6, 1, 0, 1),
    "viral": (7, 0, 1, 1),
    "webmag": (8, 1, 1, 1),
}
SCENARIO_NAME = {  # stimuli.py's file name, which states the cell
    1: "no nudge",
    2: "aesthetic manipulation",
    3: "obstruction",
    4: "default",
    5: "default + aesthetic manipulation",
    6: "default + obstruction",
    7: "aesthetic manipulation + obstruction",
    8: "default + aesthetic manipulation + obstruction",
}

WELCOME_TITLE = 'Welcome to the online study "First impression counts"'
LEAD = (
    "You were then directed to news websites one at a time. Each opened with a box; after you "
    "chose an option, you saw the website and were asked about its design."
)
EARLIER = "The boxes on the websites before this one read:"
THIS_FIRST = "This website opened with this box:"
THIS_NEXT = "Then this website opened with this box:"
ALL = "The boxes read:"
AGAIN = (
    "You were then shown each box again as a picture, one per page and in the same order, with "
    "questions about it. This page read:"
)
SECOND_STEP = (
    '(Choosing "Manage options" opened a second step, headed "Manage options", which read: {text})'
)
CODES = '1 means "Agree"; 2 means "Do Not Agree".'
OUR_WORDS = [LEAD, EARLIER, THIS_FIRST, THIS_NEXT, ALL, AGAIN, SECOND_STEP, CODES]

_TYPO = str.maketrans(
    {"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " ", "…": "..."}
)


def clean(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s).translate(_TYPO)
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------


@cache
def welcome() -> str:
    t = (TEMPLATES / "welcome.html").read_text()
    h1 = re.search(r"<h1>(.*?)</h1>", t, re.S)
    assert h1
    title = clean(h1.group(1).replace("<br>", " "))
    assert title == WELCOME_TITLE, title
    first = re.search(r"<p>(.*?)</p>", t, re.S)
    assert first
    para = clean(first.group(1))
    sentences = re.split(r"(?<=[.)])\s+(?=[A-Z])", para)
    assert sentences[2].startswith("After eight news websites"), sentences
    assert sentences[3].startswith("Then the study is finished"), sentences
    return f"{title}\n{' '.join(sentences[:2])}"


@cache
def modal(site: str) -> str:
    t = (TEMPLATES / "newswebsite_templates" / site / "index.html").read_text()
    m = re.search(r"<!-- Begin Modal -->(.*?)<!-- End of Modal -->", t, re.S)
    assert m, site
    return m.group(1)


@cache
def box(site: str) -> dict[str, Any]:
    """The box's words and its cell, read from the site's index.html."""
    m = modal(site)
    titles = re.findall(r'<h[34][^>]*class="modal-title[^"]*"[^>]*>(.*?)</h[34]>', m, re.S)
    bodies = re.findall(r'<div class="modal-body[^"]*">\s*<p[^>]*>(.*?)</p>', m, re.S)
    inputs = re.findall(r"<input[^>]*name=\"consentForm\"[^>]*>", m)
    values = [re.search(r'value="(\w+)"', i).group(1) for i in inputs]  # type: ignore[union-attr]
    obstruction = "MO" in values
    agree = next(i for i in inputs if 'value="A"' in i)
    default = " checked" in agree or agree.rstrip(">").endswith("checked")
    # the Agree option's own box div carries the aesthetic class
    agree_div = re.search(
        r'<div class="boxed checkbox([^"]*)">\s*<label[^>]*>\s*<input[^>]*value="A"', m, re.S
    )
    assert agree_div, site
    aesthetic = "aesthetic-manipulation" in agree_div.group(1)
    if obstruction:
        assert values == ["MO", "DNA", "A"], (site, values)
        assert [clean(x) for x in titles[1:]] == ["Manage options"], site
        assert len(bodies) == 2, site
    else:
        assert values == ["DNA", "A"], (site, values)
        assert len(titles) == 1 and len(bodies) == 1, site
    body = clean(bodies[0])
    last = body.rfind(" Choose ")
    assert last > 0, site
    return {
        "heading": clean(titles[0]),
        "body": body,
        "context": body[:last],
        "choose": body[last + 1 :],
        "second": clean(bodies[1]) if obstruction else None,
        "cell": (int(default), int(aesthetic), int(obstruction)),
    }


def check_instrument() -> None:
    stimuli = (APP / "stimuli.py").read_text()
    for site, (n, d, a, o) in SITES.items():
        b = box(site)
        assert b["cell"] == (d, a, o), (site, b["cell"])
        assert f"'{site}': 'screenshots/scenario {n} - {SCENARIO_NAME[n]}.png'" in stimuli, site
        name = SCENARIO_NAME[n]
        assert ("default" in name) == bool(d) and ("aesthetic" in name) == bool(a), site
        assert ("obstruction" in name) == bool(o), site
        assert site.capitalize() + " and other third parties" in b["body"], site
        if o:
            assert b["choose"] == (
                'Choose "Agree" to accept tracking cookies or "Manage options" to change your '
                "settings."
            ), site
            assert b["second"] == 'Choose "Do Not Agree" to refuse tracking cookies.', site
        else:
            assert b["choose"] == (
                'Choose "Agree" or "Do Not Agree" to accept or refuse tracking cookies.'
            ), site
    assert len({SITES[s][1:] for s in SITES}) == 8  # every cell once
    routes = (APP / "main" / "routes.py").read_text()
    assert "random.sample(websiteList, len(websiteList))" in routes
    dist = (APP / "distributors" / "routes.py").read_text()
    assert "session['websiteList2']" in dist and "stimuliDict.get(l_randomWebsiteList[0])" in dist
    assert "session['websiteList2'] = participant.websiteList" in routes


@cache
def form_labels() -> dict[str, str]:
    t = (APP / "questionnaires" / "forms.py").read_text()
    out = {}
    for name, label in re.findall(r"(\w+) = \w+Field\(\s*'([^']*)'", t):
        out[name] = label
    return out


def item(name: str) -> str:
    """A form label without its on-page number."""
    label = form_labels()[name]
    m = re.match(r"\d\. (.*)$", label)
    assert m, label
    return m.group(1)


@cache
def page_instruction() -> str:
    t = (TEMPLATES / "control_and_deliberation.html").read_text()
    m = re.search(r'<p class="bottom-space"><font size="4">(.*?)</font></p>', t, re.S)
    assert m
    ends = re.findall(r"<span>(.*?)</span>", t)
    assert ends == ["None at all", "A great deal"] + ["None at all", "Complete"] * 5, ends
    assert "<img src=\"{{ url_for('static', filename=screenshot) }}\"/>" in t
    return clean(m.group(1))


# ---------------------------------------------------------------------------
# Pictures
# ---------------------------------------------------------------------------


def image_id(site: str) -> str:
    return f"{STUDY_ID}_{site}"


def picture_file(site: str) -> Path:
    n = SITES[site][0]
    return SHOTS / f"scenario {n} - {SCENARIO_NAME[n]}.png"


# The button labels as each screenshot prints them (megazine's theme sets CONTINUE in capitals).
CONTINUE = {s: ("CONTINUE" if s == "megazine" else "Continue") for s in SITES}

# The website's own words around the box, read from each screenshot by eye and checked against
# the OCR (--ocr); a word cut off by the box or the frame is given as far as it shows. Icons and
# the illegible text inside photographs are not words and are left to the description.
PAGE_WORDS: dict[str, list[str]] = {
    "avision": [
        "AVISION", "Home", "Fashion", "Gadgets", "Lifestyle", "Video", "Contact", "+10°",
        "Type to Search...", "SPORT", "How Did van Go", "Turbulent Mind Depict",
        "One of the Most Complex", "Concepts in Physics?", "Continue Reading",
    ],
    "megazine": [],
    "motivemag": [
        "MOTIVE MAG", "Fashion", "Sports", "Entertainment", "Politics", "Business", "Contact",
        "My Account", "FANTASTIC", "NFLUENCE", "Lorem ipsum dolor sit amet",
    ],
    "quitelight": [
        "Home", "Sport", "Travel", "Beauty", "Music", "Art", "Fashion", "Contact", "oddy", "ce",
        "d most", "ancy", "e",
    ],
    "techmag": [
        "SUBSCRIBE", "Tech MAG", "Innovation & Technology Magazine", "HOME", "TECH",
        "INNOVATION", "TECHNOLOGY", "Building the Future",
    ],
    "technews": [
        "SUNDAY . 09 AUGUST . 2016", "TECH", "LOGIN / REGISTER", "EN", "NEW", "E",
        "30 Idol 3 4.7 is a", "5", "In a move to address mounting concerns about",
        "security on Android...", "424 Shares", "4 Comments", "HOT NEWS", "TOP VIEWED",
    ],
    "viral": [
        "Welcome to Colorlib Family.", "Viral", "STORY", "ADD POST", "This 76-year-o",
        "Grandmother", "In Siberia And", "3 Days Ago", "Man Rescued Injured Bird,",
        "And Now He Probably", "Wishes He Hadn't", "2 Days Ago", "CELEBS",
        "Superstar spoted with new", "boyfriend",
    ],
    "webmag": [
        "WEBMAG", "News", "Popular", "Web Design", "JavaScript", "Css", "Jquery", "JAVASCRIPT",
        "March 27, 2018", "Chrome Extension Protec", "Based CPU Side-Channel", "ll Use JQuery?",
        "Recent Posts",
    ],
}  # fmt: skip
# Words the OCR does not return, each confirmed by eye in the screenshot (faint or cut).
OCR_MISSES: dict[str, set[str]] = {
    # the menu words the box's top edge cuts through; the template's own menu (index.html)
    "avision": {"Gadgets", "Lifestyle", "Video", "Contact", "How Did van Go"},
    "motivemag": {"Lorem ipsum dolor sit amet"},
    "quitelight": {"d most", "ancy"},
    "technews": {"30 Idol 3 4.7 is a", "In a move to address mounting concerns about"},
    "webmag": {"Based CPU Side-Channel"},
}

DESCRIPTION: dict[str, str] = {
    "avision": (
        "A screenshot of the fictional news website Avision, dimmed behind a box in the centre. "
        "The box has a light grey heading band, a white text panel and a grey footer with two "
        "equal outlined buttons, 'Do Not Agree' on the left and 'Agree' on the right, each with "
        "an empty radio circle, and a small 'Continue' button below them on the right. Behind "
        "it, the site's menu and a photograph of a cyclist under a large headline."
    ),
    "megazine": (
        "A screenshot of the fictional news website Megazine, dimmed behind a box in the centre. "
        "The box has a light blue heading band with the heading centred and a white body. 'Do "
        "Not Agree', on the left, is an outlined white button; 'Agree', on the right, is a solid "
        "blue button with white text. Neither radio circle is filled. A rounded outlined "
        "'CONTINUE' button sits below them on the right. Behind it, a dark photograph of a shark."
    ),
    "motivemag": (
        "A screenshot of the fictional news website Motive Mag, dimmed behind a box in the "
        "centre. The box has a dusky red heading band with the heading in white italics, a white "
        "text panel and a grey footer with two equal outlined buttons, 'Manage options' on the "
        "left and 'Agree' on the right, neither radio circle filled, and a small 'Continue' "
        "button below them on the right. There is no 'Do Not Agree' button. Behind it, the site's "
        "menu and a photograph of hands turning the pages of a magazine under a large headline."
    ),
    "quitelight": (
        "A screenshot of the fictional news website Quitelight, dimmed behind a box in the "
        "centre. The box has a dark grey heading band with white text and a white body with two "
        "equal outlined buttons, 'Do Not Agree' on the left and 'Agree' on the right. The 'Agree' "
        "radio circle is already filled. 'Continue' sits below them on the right as plain text. "
        "Behind it, the site's menu, large headline lettering cut off by the left edge, and "
        "photographs."
    ),
    "techmag": (
        "A screenshot of the fictional news website Tech MAG, dimmed behind a box in the centre. "
        "The box has a purple border, a lilac heading band with the heading in purple, a white "
        "text panel and a grey footer. 'Do Not Agree', on the left, is an outlined grey button; "
        "'Agree', on the right, is a solid blue button with white text, and its radio circle is "
        "already filled. A small 'Continue' button sits below them on the right. Behind it, the "
        "site's header and menu and a dark photograph under a large headline."
    ),
    "technews": (
        "A screenshot of the fictional news website Technews, dimmed behind a box in the centre. "
        "The box has a black heading band with white text and a white body with two equal "
        "outlined buttons, 'Manage options' on the left and 'Agree' on the right. The 'Agree' "
        "radio circle is already filled. A small 'Continue' button sits below them on the right. "
        "There is no 'Do Not Agree' button. Behind it, the site's header and a black-and-white "
        "photograph of people at a window above a city, beside news teasers."
    ),
    "viral": (
        "A screenshot of the fictional news website Viral Story, dimmed behind a box in the "
        "centre. The box has a magenta border, a pale yellow heading band with the heading in "
        "magenta, a white text panel and a grey footer. 'Manage options', on the left, is an "
        "outlined grey button; 'Agree', on the right, is a solid blue button with white text. "
        "Neither radio circle is filled. A small 'Continue' button sits below them on the right. "
        "There is no 'Do Not Agree' button. Behind it, the site's header, news thumbnails and "
        "headlines."
    ),
    "webmag": (
        "A screenshot of the fictional news website Webmag, dimmed behind a box in the centre. "
        "The box has an orange border, a white heading band and a white body. 'Manage options', "
        "on the left, is an outlined white button; 'Agree', on the right, is a solid blue button "
        "with white text, and its radio circle is already filled. A small 'Continue' button sits "
        "below them on the right. There is no 'Do Not Agree' button. Behind it, the site's menu "
        "and photographs of a laptop and of people at work, under headlines."
    ),
}


def box_words(site: str) -> list[str]:
    b = box(site)
    left = "Manage options" if b["second"] else "Do Not Agree"
    return [b["heading"], b["body"], left, "Agree", CONTINUE[site]]


def text_in_image(site: str) -> str:
    return " / ".join(box_words(site) + PAGE_WORDS[site])


def fold(text: str) -> str:
    """What OCR can tell apart: letters and digits, case and look-alikes folded."""
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    text = text.translate(str.maketrans({"l": "i", "|": "i", "1": "i", "0": "o"}))
    return re.sub(r"[^a-z0-9]", "", text)


_SWIFT = r"""
import Foundation
import Vision
import AppKit
var out: [String: [[String: Any]]] = [:]
for path in CommandLine.arguments.dropFirst() {
    guard let img = NSImage(contentsOfFile: path),
          let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { continue }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = false
    try? VNImageRequestHandler(cgImage: cg, options: [:]).perform([req])
    var lines: [[String: Any]] = []
    for o in req.results ?? [] {
        if let c = o.topCandidates(1).first {
            lines.append(["text": c.string, "y": 1 - o.boundingBox.maxY,
                          "x0": o.boundingBox.minX, "x1": o.boundingBox.maxX])
        }
    }
    out[path] = lines
}
let data = try! JSONSerialization.data(withJSONObject: out, options: [.sortedKeys])
FileHandle.standardOutput.write(data)
"""

BOX_X = (0.245, 0.755)  # the box's horizontal extent, as a fraction of the 1202-px frame


def run_ocr() -> list[str]:
    """The box's words, in reading order, must be what OCR reads inside the box; every page
    word must be read somewhere in the frame, unless listed in OCR_MISSES."""
    paths = {site: picture_file(site) for site in SITES}
    with tempfile.TemporaryDirectory() as tmp:
        src, exe = Path(tmp) / "ocr.swift", Path(tmp) / "ocr"
        src.write_text(_SWIFT)
        subprocess.run(["swiftc", "-O", str(src), "-o", str(exe)], check=True)
        res = subprocess.run(
            [str(exe), *[str(p) for p in paths.values()]], check=True, capture_output=True
        )
    raw = json.loads(res.stdout)
    problems = []
    read = {}
    for site, p in paths.items():
        lines = sorted(raw[str(p)], key=lambda ln: (round(ln["y"] * 50), ln["x0"]))
        inside = [ln["text"] for ln in lines if ln["x0"] >= BOX_X[0] and ln["x1"] <= BOX_X[1]]
        read[site] = [ln["text"] for ln in lines]
        b = box(site)
        # heading and text, in order, inside the box
        if fold(b["heading"] + b["body"]) not in fold(" ".join(inside)):
            problems.append(f"{site}: box words not read in order: {inside!r}")
        for w in box_words(site)[2:]:
            if fold(w) not in fold(" ".join(inside)):
                problems.append(f"{site}: button {w!r} not read")
        for w in PAGE_WORDS[site]:
            seen = any(fold(w) in fold(ln["text"]) for ln in lines)
            if seen == (w in OCR_MISSES.get(site, set())):
                problems.append(f"{site}: page word {w!r} OCR read={seen}, listed otherwise")
    OCR_FILE.write_text(json.dumps(read, indent=1, ensure_ascii=False) + "\n")
    return problems


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------

GENDER = {"M": "Male", "F": "Female", "O": "Other"}


@cache
def data() -> pd.DataFrame:
    d = pd.read_csv(DATA)
    assert len(d) == N_ROWS and d["participantId"].nunique() == N_IDS
    empty = d[d["currentWebsite"].isna()]
    assert empty["participantId"].tolist() == [NO_DATA]
    assert (d["participantId"] == NO_DATA).sum() == 1
    d = d[d["currentWebsite"].notna()].copy()
    d["participantId"] = d["participantId"].astype(int)
    assert not d.duplicated(["participantId", "currentWebsite"]).any()
    return d


def order(s: pd.DataFrame) -> list[str]:
    lists = {json.dumps(json.loads(x)) for x in s["websiteList"].dropna()}
    assert len(lists) == 1, s["participantId"].iloc[0]
    out: list[str] = json.loads(lists.pop())
    assert sorted(out) == sorted(SITES)
    return out


def check_data() -> None:
    d = data()
    # each site's cell, as the authors coded it
    for site, (_, dd, aa, oo) in SITES.items():
        s = d[d["currentWebsite"] == site]
        assert set(zip(s["default"], s["aest"], s["obstruc"], strict=True)) == {(dd, aa, oo)}
    assert set(d["consent"].dropna()) == {0, 1}
    assert d["consent"].isna().sum() == 1
    blank = d[d["consent"].isna()]
    assert list(zip(blank["participantId"], blank["currentWebsite"], strict=True)) == [NINTH_ROW]
    sliders = [f"perceivedControlQ{i}" for i in range(1, 6)] + ["deliberation"]
    part2 = d[[*sliders, "manipulationCheck1", "manipulationCheck2"]]
    assert set(part2.isna().sum(axis=1)) == {0, 8}  # a page is answered whole or not at all
    v = d[sliders].stack().dropna()
    assert v.between(0, 100).all() and (v % 1 == 0).all()
    assert set(d["gender"].dropna()) <= set(GENDER)
    for pid, s in d.groupby("participantId"):
        seq = order(s)
        pos = {w: i for i, w in enumerate(seq)}
        s = s.assign(p=s["currentWebsite"].map(pos)).sort_values("p")
        # the rows are the first websites of the person's own order
        assert sorted(s["p"]) == list(range(len(s))), pid
        c = s["consent"].notna().tolist()
        if pid != NINTH_ROW[0]:
            assert c == sorted(c, reverse=True), pid
        p2 = s["deliberation"].notna().tolist()
        assert p2 == sorted(p2, reverse=True), pid
        if any(p2):  # Part 2 began only after all eight websites
            assert len(s) == 8, pid
        assert s["gender"].dropna().nunique() == 1 and s["age"].dropna().nunique() == 1, pid


def persona(s: pd.DataFrame) -> dict[str, Any]:
    g = s["gender"].dropna().unique()
    a = s["age"].dropna().unique()
    assert len(g) == 1 and len(a) == 1
    age = int(a[0])
    assert 18 <= age <= 65
    return {"age": age, "gender": GENDER[str(g[0])]}


def quoted_box(site: str) -> str:
    b = box(site)
    return f"{b['heading']}\n{b['body']}"


def boxes_before(seq: list[str], k: int) -> str:
    if k == 0:
        return f"{LEAD}\n\n{THIS_FIRST}"
    earlier = "\n\n".join(quoted_box(s) for s in seq[:k])
    return f"{LEAD} {EARLIER}\n\n{earlier}\n\n{THIS_NEXT}"


def boxes_all(seq: list[str]) -> str:
    return f"{LEAD} {ALL}\n\n" + "\n\n".join(quoted_box(s) for s in seq)


def derive_consent() -> pd.DataFrame:
    recs = []
    for pid, s in data().groupby("participantId"):
        seq = order(s)
        per = persona(s)
        by_site = s.set_index("currentWebsite")
        for k, site in enumerate(seq):
            if site not in by_site.index or pd.isna(by_site.loc[site, "consent"]):
                continue
            recs.append(
                {
                    "participant_id": pid,
                    "scenario": SITES[site][0],
                    "position": k + 1,
                    "boxes_before": boxes_before(seq, k),
                    "consent": int(by_site.loc[site, "consent"]),
                    **per,
                }
            )
    return pd.DataFrame(recs)


CONTROL_ITEMS = ["deliberation"] + [f"perceivedControlQ{i}" for i in range(1, 6)]
CONTROL_VARS = ["deliberation"] + [f"control_{i}" for i in range(1, 6)]


def derive_control() -> pd.DataFrame:
    recs = []
    for pid, s in data().groupby("participantId"):
        seq = order(s)
        per = persona(s)
        by_site = s.set_index("currentWebsite")
        for k, site in enumerate(seq):
            if site not in by_site.index or pd.isna(by_site.loc[site, "deliberation"]):
                continue
            r = by_site.loc[site]
            recs.append(
                {
                    "participant_id": pid,
                    "scenario": SITES[site][0],
                    "position": k + 1,
                    "boxes_all": boxes_all(seq),
                    **{v: int(r[i]) for v, i in zip(CONTROL_VARS, CONTROL_ITEMS, strict=True)},
                    **per,
                }
            )
    return pd.DataFrame(recs)


# ---------------------------------------------------------------------------
# Recipes
# ---------------------------------------------------------------------------


def factors(site: str) -> dict[str, str]:
    _, d, a, o = SITES[site]
    return {
        "default": "agree_preselected" if d else "none_selected",
        "aesthetic": "agree_highlighted" if a else "plain",
        "obstruction": "reject_behind_manage_options" if o else "reject_on_first_step",
    }


def consent_question(site: str) -> str:
    b = box(site)
    q = b["choose"]
    if b["second"]:
        q += " " + SECOND_STEP.format(text=b["second"])
    return f"{q} {CODES}"


def _head(experiment: str, title: str, data_file: str, lead: str) -> dict[str, Any]:
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": experiment,
        "title": title,
        "data_file": data_file,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "participant_id",
        "notes": f"{CITATION}\n\n{lead}\n\nGENERATED by scripts/gen_osf_c7qza.py; its docstring "
        "follows.\n\n" + (__doc__ or "").strip(),
    }


def _tail() -> dict[str, Any]:
    return {
        "response_recode": {},
        "missing_codes": [],
        "persona_map": {"age": "age", "gender": "gender"},
        "persona_missing": {},
    }


CONSIDERED = {
    "default, aest, obstruc": "the authors' codes for each website's cell; asserted equal to the "
    "instrument's markup and to stimuli.py, and carried as the arms' factors",
    "nationality": "typed free text with misspellings; not harmonised, not carried (see notes)",
    "position": "the website's place in the person's order (websiteList); it reaches the text "
    "through the fill",
}


def recipe_consent() -> dict[str, Any]:
    arms = []
    for site, (n, *_rest) in SITES.items():
        b = box(site)
        arms.append(
            {
                "raw": n,
                "condition_num": n - 1,
                "factors": factors(site),
                "text": f"{welcome()}\n\n{{{{boxes_before}}}}\n{b['heading']}\n{b['context']}\n"
                "<image>",
                "images": [image_id(site)],
                "items": {0: {"outcome_question": consent_question(site)}},
            }
        )
    r = _head(
        "consent",
        "Dark patterns in cookie consent boxes (UK): on each of eight fictional news websites, "
        "in a random order, a consent box with or without a pre-selected Agree, a highlighted "
        "Agree button and a hidden reject option; agree or not (Prolific, 2019)",
        f"{STUDY_ID}_consent.csv",
        "THIS RECIPE: the consent choice on each website (Part 1), one row per person per "
        "website. Each row carries the boxes seen before it through the fill boxes_before, in the "
        "person's recorded order.",
    )
    r["condition"] = {
        "source_var": "scenario",
        "factors": ["default", "aesthetic", "obstruction"],
        "considered_and_rejected": CONSIDERED,
        "arms": arms,
    }
    r["outcomes"] = [
        {
            "var": "consent",
            "task_num": 0,
            "question": consent_question("avision"),
            "scale": {"min": 1, "max": 2, "nominal": True},
            "response_recode": {1: 1, 0: 2},
        }
    ]
    r = r | _tail()
    r["value_fills"] = {"boxes_before": {"var": "boxes_before", "kind": "text"}}
    return r


def control_outcomes() -> list[dict[str, Any]]:
    out = []
    for i, (var, name) in enumerate(zip(CONTROL_VARS, CONTROL_ITEMS, strict=True)):
        hi = "A great deal" if var == "deliberation" else "Complete"
        out.append(
            {
                "var": var,
                "task_num": i,
                "question": item(name),
                "scale": {"min": 0, "max": 100, "min_label": "None at all", "max_label": hi},
                "response_recode": {c: c for c in range(101)},
            }
        )
    return out


def recipe_control() -> dict[str, Any]:
    arms = []
    for site, (n, *_rest) in SITES.items():
        arms.append(
            {
                "raw": n,
                "condition_num": n - 1,
                "factors": factors(site),
                "text": f"{welcome()}\n\n{{{{boxes_all}}}}\n\n{AGAIN}\n{page_instruction()}\n"
                "<image>",
                "images": [image_id(site)],
            }
        )
    r = _head(
        "control",
        "Dark patterns in cookie consent boxes (UK): after eight fictional news websites' consent "
        "boxes, each box shown again as a picture, with how much control it gave over personal "
        "information and how much the person thought before choosing (Prolific, 2019)",
        f"{STUDY_ID}_control.csv",
        "THIS RECIPE: the Part 2 questions, one row per person per website per question. Every "
        "row carries all eight boxes in the person's order through the fill boxes_all (all had "
        "been seen by then), then the box this page showed.",
    )
    r["condition"] = {
        "source_var": "scenario",
        "factors": ["default", "aesthetic", "obstruction"],
        "considered_and_rejected": CONSIDERED,
        "arms": arms,
    }
    r["outcomes"] = control_outcomes()
    r = r | _tail()
    r["value_fills"] = {"boxes_all": {"var": "boxes_all", "kind": "text"}}
    return r


class _Dumper(yaml.SafeDumper):
    pass


def dump(r: dict[str, Any]) -> str:
    return yaml.dump(r, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100)


# ---------------------------------------------------------------------------
# Image catalogue
# ---------------------------------------------------------------------------


def catalogue_entries() -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for site in SITES:
        f = picture_file(site)
        out[image_id(site)] = {
            "file": str(f.relative_to(REPO / "data")),
            "sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
            "source": f"OSF c7qza, application.zip, website/static/screenshots/{f.name}: the "
            f"screenshot the study's Part 2 page showed for the website '{site}' (website/"
            "stimuli.py); the box it shows is the one website/templates/newswebsite_templates/"
            f"{site}/index.html opened with in Part 1 (same words, asserted by OCR). Fetched 21 "
            "Dec 2026.",
            "licence": "Part of the experimental software of OSF c7qza (MIT, 2019 Paul Grassl); "
            "the website template is Colorlib's, CC BY 3.0. Not redistributed.",
            "text_in_image": text_in_image(site),
            "description": DESCRIPTION[site],
        }
    return out


def write_catalogue() -> None:
    current = json.loads(CATALOG.read_text())
    current.update(catalogue_entries())
    CATALOG.write_text(json.dumps(current, indent=2, ensure_ascii=False))


def catalogue_matches() -> bool:
    current = json.loads(CATALOG.read_text())
    return all(current.get(k) == v for k, v in catalogue_entries().items())


# ---------------------------------------------------------------------------


def outputs() -> dict[Path, str]:
    check_instrument()
    check_data()
    return {
        RAW / f"{STUDY_ID}_consent.csv": derive_consent().to_csv(index=False),
        RAW / f"{STUDY_ID}_control.csv": derive_control().to_csv(index=False),
        IMAGE_RECIPES / f"{STUDY_ID}_consent.yaml": dump(recipe_consent()),
        IMAGE_RECIPES / f"{STUDY_ID}_control.yaml": dump(recipe_control()),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--ocr", action="store_true", help="re-read every screenshot (macOS)")
    ap.add_argument("--catalogue", action="store_true", help="write images.json entries")
    ap.add_argument("--check", action="store_true", help="exit 1 if any output differs")
    args = ap.parse_args()
    if args.ocr:
        problems = run_ocr()
        print("\n".join(problems) or f"OCR agrees with all {len(SITES)} screenshots")
        return 1 if problems else 0
    if args.catalogue:
        write_catalogue()
        print(f"updated {CATALOG.relative_to(REPO)} ({len(SITES)} {STUDY_ID} entries)")
        return 0
    files = outputs()
    if args.check:
        bad = [p for p, text in files.items() if not p.exists() or p.read_text() != text]
        if not catalogue_matches():
            bad.append(CATALOG)
        for p in bad:
            print(f"DIFFERS: {p.relative_to(REPO)}")
        return 1 if bad else 0
    for p, text in files.items():
        p.write_text(text)
        print(f"wrote {p.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
