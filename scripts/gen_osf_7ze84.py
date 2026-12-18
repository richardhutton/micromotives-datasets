#!/usr/bin/env python3
"""Write recipes/images/osf_7ze84_e{1,2,3}.yaml: the web link in an NHS booster invitation
email, and how far UK adults trust the email and would click to book (IMG219).

    uv run python scripts/gen_osf_7ze84.py --prep        # check the files, write the coded CSVs
    uv run python scripts/gen_osf_7ze84.py --catalogue   # extract the emails, add images.json
    uv run python scripts/gen_osf_7ze84.py --ocr         # re-read every email picture (macOS)
    uv run python scripts/gen_osf_7ze84.py               # write the three recipes
    uv run python scripts/gen_osf_7ze84.py --check       # exit 1 if a recipe differs

Oakley, Sayer, Holford, Bruine de Bruin et al., "Optimizing Weblinks used in Digital
Vaccination Invitations to raise trust and booking intention: Three Online Experiments",
JMIR (2026). Deposit OSF 7ze84, CC BY 4.0 (node licence, read from the OSF API 18 Dec 2026).
Survey led by Dr Marie Juanchich, Department of Psychology, University of Essex (ethics
ETH2122-0265). Every judgement is here, in code, so the recipes can be re-derived and
reviewed.

FILES (data/raw/osf_7ze84/, gitignored; fetched 18 Dec 2026 from OSF 7ze84 osfstorage, the
three "Experiment k" folders and the two supplements, renamed on arrival)
  e{k}.sav             BA_Vaccination_Experiment_k_UK_Email_Survey.sav, the UK data.
  e{k}_survey.docx     "Experiment k Materials - Email Survey Details.docx": the Word export of
                       the fielded Qualtrics survey, with each email as the picture the survey
                       showed. The authority on every word and picture below.
  e{k}_manipulation.docx  "Experiment k Materials - UK Email Manipulation.docx": each email as
                       text (and the NHS logo). Read as a second witness to the pictures' words.
  e{k}_aspredicted.pdf, e{k}_README.txt  the preregistrations and folder notes.
  appendix.docx        "Multimedia Appendix_further analyses.docx": the published reference.
  sm_b_us.docx         the US replications (Supplementary Materials B); read for scope only.
  emails/<id>.png      the five email pictures, extracted by --catalogue from the survey .docx
                       files' word/media (bytes unchanged).

NOT BUILT: the US studies (the deposit's "Experiments 1b-3b", folders Experiment 4-6). Their
emails come from a fictitious pharmacy ("Pharma-US", vaccinebooking.pharma-us.com), not the
NHS, and the paper reports them only in Supplementary Materials B for that reason; this
dataset's core is UK and general, and an invented US sender is neither. Never downloaded.

THE DESIGN (each survey .docx, asserted against the data). After consent, vaccination
questions, an earlier and separate text-message invitation experiment (the survey says only
"Here, participants saw a text message invitation manipulation"), health and demographic
questions and a block of "pathways" questions (OSF ed5an; Experiment 3 also shows a one-page
"You have already completed about one third of the survey" message), everyone saw one page:
  "We will now show you an email where you are invited to get your COVID booster vaccine and
  we are interested in your opinion about it. / If you recently had your booster, please
  consider that the invitation is for your next booster jab."
Then each person was sent to one email block, by country (UK version) and at random among the
experiment's links. Each block is one page: the email as a picture, then the two outcomes;
a later page asks which organisation hosts the link and how easy it is to read.
  Experiment 1 (Prolific, 3 Jan 2022): 0 control link, 1 clear link.
  Experiment 2 (13-23 Jan 2022): 0 control link, 1 bit.ly short link, 2 HERE hyperlink.
  Experiment 3 (3 Feb - 1 Mar 2022): 0 control link, 1 HERE hyperlink, 2 clear link.
  (The codes are the authors' XPWebLinkFluency / XPWebLink.)
The emails are identical apart from the link: sender line, NHS logo, five paragraphs, and
"Book your booster vaccination appointment online at:" then the link on its own line
(control "accurx.thirdparty.nhs.uk/r/aafwaczmd5"; clear "https://vaccine-booking.nhs.uk"),
or on the same line (bit.ly "https://bit.ly/3GtTLOc"), or "Book your booster vaccination
appointment online HERE" with HERE as the link.

ASSIGNMENT. Read from the routing: each block's trust question is answered by exactly the
people shown it (every UK respondent answered exactly one block's, asserted), and that block
always equals the authors' XPWebLink(Fluency) code (asserted). Experiment 3's file holds 25
more rows (all on 1 Feb 2022, about five minutes long, no answer in any email block and no
XPWebLink); they never reached an email and are not built. The paper's Ns (569, 596, 1,993)
are what remains.

WHICH PICTURE. Each UK email block's picture is the graphic in its survey .docx, found by
walking the document: the email question (EmailUKDisfluentLink, UKEmailShortURL, ...), then
the first picture, with no question between them (asserted per block). The control email is
byte-identical in all three surveys, the HERE email in Experiments 2 and 3. The clear-link
email of Experiment 3 is a different file from Experiment 1's (re-captured, 659x608 against
651x605 pixels), with the same words; both are catalogued and each recipe cites its own.

WORDS IN THE PICTURES (text_in_image). Sender line / NHS (the logo's letters) / the five
paragraphs / the booking line / the link (where on its own line), joined by " / ". Typed by
eye from the pictures; the body paragraphs are asserted equal to the manipulation .docx text,
and --ocr re-reads each picture (macOS Vision) and fails unless it agrees after folding case,
spaces and punctuation.

WHAT EACH ROW SAYS (the condition). shared_context: the transition page, word-for-word. Each
arm: the email's words in quotation marks, then <image>. No words of ours. The NHS logo is a
picture of the letters NHS, so "NHS" is quoted as one of the email's words.

OUTCOMES (same page as the email; asked identically in every block, asserted from the .sav
labels):
  task 0 "How suspicious or trustworthy does this email seem to you?" Very suspicious, Quite
    suspicious, Not sure, Quite trustworthy, Very trustworthy. The surveys store -2..2
    (Experiment 1's .docx shows 1..5); built 1..5 by adding 3, which equals the authors' own
    DV_TrustInEmail for every person (asserted).
  task 1 "How likely would you be to click the link to try to book an appointment?" Very
    unlikely, Unlikely, Maybe, Likely, Very likely, 1..5 as stored (equals DV_BookViaLink).
  Nobody left either blank. No missing codes.
NOT BUILT, recorded in considered_and_rejected:
  - the host question ("Which organisation has sent the link below according to you?", in
    Experiments 2-3 "If you clicked on the link at the bottom of the email, you would be
    redirected to a website that belongs to..."): a check the authors score correct or not
    (DV_IdentifyWebHostOrgCat), so a comprehension check (CONVENTIONS, "Attention and recall
    checks are not outcomes"); its options also name "Pharmacy-US", a US sender no UK email
    showed. 3,158 answers.
  - the link-fluency question ("Considering the web link below, how difficult or easy is it to
    read?", the link reprinted): a manipulation check, and its labels differ by block (the
    clear-link and bit.ly blocks "Difficult"/"Easy", the others "Quite difficult"/"Quite
    easy"), so the arms were not asked one question. 3,158 answers.
  - the earlier text-message experiment and the pathways questions: separate studies (OSF
    ed5an), fielded before this block and not in this deposit's materials.

PERSONA (as asked; none names the email):
  - age <- Age ("What is your age?", 18-100 drop-down).
  - gender <- Gender: Man, Woman, Non-binary; "Other (feel free to specify)" written "Other".
  - ethnicity <- EthUK ("Could you please let us know about your ethnicity?"), the five ONS
    groups as worded (crosswalk scheme uk_osf_7ze84).
  - education <- US_UK_Education, the authors' combined code, whose codes 1-7 are the UK
    question Edu_UK's ("Please indicate your achieved level of education"; Experiment 1's
    counts equal the appendix's Table SM1), written with Edu_UK's own labels (crosswalk scheme
    uk_osf_7ze84); "Other" left blank (it names no level).
  - income <- Income, codes 1-6 of Income_UK ("What is your overall household income (after
    tax?)"; Table SM1 again), its labels; "Prefer not to say" (99) is already blank in the
    file (crosswalk scheme uk_osf_7ze84).
  - party_id <- PoliticalParty_UK ("Which party best represents your political
    preference?"); "Other (feel free to specify)" written "Other"; "Prefer not to say" blank.
  - household_size <- HouseholdSize, "11+" written "11 or more" (CONVENTIONS, household size
    top codes: the option itself says eleven or more).
  - urban_rural <- Urbanicity ("What type of area do you live in?"), its three labels.
  - difficulty_paying_bills <- FInancialHardship ("Over the last year, have you had any
    difficulty paying for your bills (e.g., food, electricity, rent/mortgage)?"); "Prefer not
    to say" blank.
  - Experiments 2-3: economic_views <- Conservatism_Econ ("How would you describe yourself
    regarding economic issues?") and social_views <- Conservatism_Social (social issues),
    Strongly Liberal .. Strongly Conservative. Asked after the email, kept on the osf_yu4cg
    ruling (a standing disposition the condition does not name). Experiment 1's file holds
    only the authors' three-way merge of them, so it is left out there.
  NOT persona: COVID vaccination status, booster plans, side effects, diagnosed or suspected
  COVID, clinical vulnerability, needle fear, pregnancy, mask wearing (the outcome's own
  domain: vaccination); region, religion, work status and social media (asked but not in the
  deposited files, or only as the authors' two-way codes).

UK FIT. A UK NHS email about the COVID-19 booster, fielded in the UK in early 2022; the link
formats (bit.ly, hyperlinked "HERE", a third-party booking host) are what NHS invitations of
the time used.

JEV. scripts/recipe_prep.py was not run (paid; not approved for this build). Its four
questions are answered from the files: assignment by the routing above, persona as listed,
non-answers "Prefer not to say" and "Other", and the email pages carry no directives.

REFERENCE (tests/test_gen_osf_7ze84.py, from the BUILT rows). The appendix's preregistered
one-way ANOVAs: Experiment 1 trust F(1,567) = 41.88 and booking F(1,567) = 39.59; Experiment
2 trust F = 7.68 and booking F = 5.84 (printed "F(2,593)" and "F(1,593)"); Experiment 3
trust F = 40.32 and booking F = 39.26 (printed "F(2,1992)"; three arms of 1,993 people give
2 and 1,990 degrees of freedom). All six reproduce to two decimals, with the arm sizes of
the paper's samples.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET

import pandas as pd
import pyreadstat
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_7ze84"
RAW = REPO / "data" / "raw" / STUDY_ID
EMAILS = RAW / "emails"
CATALOG = REPO / "data" / "catalog"
IMG_ID = "IMG219"

LICENCE = (
    "CC BY 4.0 (OSF 7ze84 node licence 'CC-By Attribution 4.0 International', read from the "
    "OSF API on 18 Dec 2026)."
)
PAPER = (
    'Oakley, Sayer, Holford, Bruine de Bruin et al., "Optimizing Weblinks used in Digital '
    'Vaccination Invitations to raise trust and booking intention: Three Online Experiments", '
    "JMIR (2026). Data, survey materials and preregistrations: OSF 7ze84 (CC BY 4.0)."
)

# --- the emails (the survey pictures, word for word) -------------------------------------
SENDER = "COVID-19 - Email Invitations <covid19.email.invitations@notifications.service.gov.uk>"
LOGO = "NHS"
BODY = [
    "We would like to invite you to get your COVID-19 booster vaccination. It is important to "
    "get your booster in order to get the best protection from COVID-19 and its variants.",
    "Like some other vaccines, levels of protection may begin to wane over time.",
    "The booster will help to reduce the risk of you needing admission to hospital due to "
    "COVID-19 infection this winter.",
    "Protection against severe disease from the vaccine seems to decline. Boosting your "
    "immunity will extend your protection into next year.",
    "If you have not had your booster vaccination, please arrange an appointment as soon as "
    "possible.",
]
BOOK_AT = "Book your booster vaccination appointment online at:"
CONTROL_LINK = "accurx.thirdparty.nhs.uk/r/aafwaczmd5"
CLEAR_LINK = "https://vaccine-booking.nhs.uk"
BITLY_LINK = "https://bit.ly/3GtTLOc"
LAST_LINES = {
    "control": [BOOK_AT, CONTROL_LINK],
    "clear": [BOOK_AT, CLEAR_LINK],
    "bitly": [f"{BOOK_AT} {BITLY_LINK}"],
    "here": ["Book your booster vaccination appointment online HERE"],
}
FACTOR_LEVEL = {
    "control": "control link (accurx.thirdparty.nhs.uk/r/aafwaczmd5)",
    "clear": "clear link (https://vaccine-booking.nhs.uk)",
    "bitly": "bit.ly short link",
    "here": "HERE hyperlink",
}
DESCRIPTION = {
    "control": "A screenshot of an email as a mail program shows it, on white: the sender's "
    "name in bold blue and its address in grey on the top line, the blue NHS logo (white "
    "letters on a blue box), five short paragraphs in black, the booking line, and the link "
    "on its own line, blue and underlined.",
    "here": "A screenshot of an email as a mail program shows it, on white: the sender's name "
    "in bold blue and its address in grey on the top line, the blue NHS logo (white letters "
    "on a blue box), five short paragraphs in black, and the booking line ending in the word "
    "HERE, blue and underlined as a link.",
    "bitly": "A screenshot of an email as a mail program shows it, on white: the sender's name "
    "in bold blue and its address in grey on the top line, the blue NHS logo (white letters "
    "on a blue box), five short paragraphs in black, and the booking line ending in a short "
    "link, blue and underlined.",
}
DESCRIPTION["clear"] = DESCRIPTION["control"]


def text_in_image(link: str) -> str:
    return " / ".join([SENDER, LOGO, *BODY, *LAST_LINES[link]])


TRANSITION = (
    "We will now show you an email where you are invited to get your COVID booster vaccine and "
    "we are interested in your opinion about it.\n\nIf you recently had your booster, please "
    "consider that the invitation is for your next booster jab."
)
TRUST_Q = "How suspicious or trustworthy does this email seem to you?"
TRUST_LABELS = ["Very suspicious", "Quite suspicious", "Not sure", "Quite trustworthy",
                "Very trustworthy"]  # fmt: skip
BOOK_Q = "How likely would you be to click the link to try to book an appointment?"
BOOK_LABELS = ["Very unlikely", "Unlikely", "Maybe", "Likely", "Very likely"]

# Per experiment: the authors' assignment column, then per code the link, the survey .docx
# question that shows the picture, and the trust and booking variables of that block.
EXPERIMENTS: dict[str, dict[str, Any]] = {
    "e1": {
        "assign": "XPWebLinkFluency",
        "arms": {
            0: ("control", "EmailUKDisfluentLink", "UKDisfLinkEmailTrust", "UKDisfLinkEmailBook"),
            1: ("clear", "EmailUKFluentLink", "UKFluLinkEmailTrust", "UKFluLinkEmailBook"),
        },
        "n_rows": 569,
        "n": 569,
        "arm_n": {0: 286, 1: 283},
        "label": "Experiment 1",
        "sample": "Prolific, 3 January 2022",
    },
    "e2": {
        "assign": "XPWebLink",
        "arms": {
            0: ("control", "EmailUKDisfluentLink", "UKDisfLinkEmailTrust", "UKDisfLinkEmailBook"),
            1: ("bitly", "UKEmailShortURL", "UKEmailShortURLTrust", "UKEmailShortURLBook"),
            2: ("here", "UKEmailHyperlink", "UKHyperlinkEmailTrus", "UKHyperlinkEmailBook"),
        },
        "n_rows": 596,
        "n": 596,
        "arm_n": {0: 201, 1: 201, 2: 194},
        "label": "Experiment 2",
        "sample": "13-23 January 2022",
    },
    "e3": {
        "assign": "XPWebLink",
        "arms": {
            0: ("control", "EmailUKDisfluentLink", "UKDisfLinkEmailTrust", "UKDisfLinkEmailBook"),
            1: ("here", "UKEmailHyperlink", "UKHyperlinkEmailTrus", "UKHyperlinkEmailBook"),
            2: ("clear", "UKFluentURL", "UKFluLinkEmailTrust", "UKFluLinkEmailBook"),
        },
        "n_rows": 2018,
        "n": 1993,
        "arm_n": {0: 655, 1: 670, 2: 668},
        "label": "Experiment 3",
        "sample": "3 February - 1 March 2022",
    },
}  # fmt: skip


def image_id(exp: str, link: str) -> str:
    """One id per distinct picture: the clear email differs between e1 and e3."""
    if link == "clear":
        return f"{STUDY_ID}_email_clear_{exp}"
    return f"{STUDY_ID}_email_{link}"


# --- persona -------------------------------------------------------------------------------
GENDER = {1: "Man", 2: "Woman", 3: "Non-binary", 4: "Other"}
ETHNICITY = {1: "White", 2: "Mixed or multiple ethnic groups", 3: "Asian or Asian British",
             4: "Black, African, Caribbean or Black British", 5: "Other ethnic group"}  # fmt: skip
EDUCATION = {1: "No formal education", 2: "Primary School", 3: "GCSE (or equivalent)",
             4: "AS or A-levels (or equivalent)", 5: "Bachelor's degree (or equivalent)",
             6: "Master's degree or doctorate (or equivalent)"}  # fmt: skip
EDUCATION_BLANK = {7}  # "Other"
INCOME = {1: "Less than £25,000 per year", 2: "£25,000 - £49,999 per year",
          3: "£50,000 - £74,999 per year", 4: "£75,000 - £124,999 per year",
          5: "£125,000 to £149,999 per year", 6: "£150,000 or more per year"}  # fmt: skip
PARTY = {1: "Conservative", 2: "Labour", 3: "Liberal Democrat", 4: "Scottish National Party (SNP)",
         5: "Plaid Cymru", 6: "Reform UK (formerly Brexit Party)", 7: "Green", 8: "Other"}  # fmt: skip
PARTY_BLANK = {9}
URBAN = {1: "City (at least 50,000 inhabitants)", 2: "Town (5,000-49,999 inhabitants)",
         3: "Rural (less than 5,000 inhabitants)"}  # fmt: skip
HARDSHIP = {1: "No, not at all", 2: "Yes, on a few occasions", 3: "Yes, on some occasions",
            4: "Yes, most of the time"}  # fmt: skip
HARDSHIP_BLANK = {5}
VIEWS = {1: "Strongly Liberal", 2: "Somewhat Liberal", 3: "Moderate", 4: "Somewhat Conservative",
         5: "Strongly Conservative"}  # fmt: skip

# The questionnaire's own option lists, asserted present in every survey .docx.
QUESTIONNAIRE_OPTIONS = [
    "O Man (1)", "O Woman (2)", "O Non-binary (3)", "O Other (feel free to specify) (4)",
    "O White (1)", "O Mixed or multiple ethnic groups (2)", "O Asian or Asian British (3)",
    "O Black, African, Caribbean or Black British (4)", "O Other ethnic group (5)",
    *[f"O {v} ({k})" for k, v in EDUCATION.items()], "O Other (7)",
    *[f"O {v} ({k})" for k, v in INCOME.items()],
    *[f"O {v} ({k})" for k, v in PARTY.items() if k != 8], "O Other (feel free to specify) (8)",
    *[f"O {v} ({k})" for k, v in URBAN.items()],
    *[f"O {v} ({k})" for k, v in HARDSHIP.items()], "O Prefer not to say (5)",
    "O 11+  (11)",
]  # fmt: skip


def persona_fields(exp: str) -> list[str]:
    base = ["age", "gender", "ethnicity", "education", "income", "party_id", "household_size",
            "urban_rural", "difficulty_paying_bills"]  # fmt: skip
    return base + (["economic_views", "social_views"] if exp != "e1" else [])


# --- the survey .docx ----------------------------------------------------------------------
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R_EMBED = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed"


def norm(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "\xa0": " ", "–": "-"}.items():
        s = s.replace(a, b)
    return s


def docx_paragraphs(path: Path) -> tuple[list[tuple[str, list[str]]], dict[str, str]]:
    """Each paragraph's text and picture rIds, in document order; and rId -> media file."""
    z = zipfile.ZipFile(path)
    root = ET.fromstring(z.read("word/document.xml"))
    rels = ET.fromstring(z.read("word/_rels/document.xml.rels"))
    media = {
        str(r.get("Id")): str(r.get("Target"))
        for r in rels
        if str(r.get("Target", "")).startswith("media/")
    }
    out = []
    for p in root.iter(W + "p"):
        text, pics = "", []
        for el in p.iter():
            if el.tag == W + "t":
                text += el.text or ""
            elif el.tag == W + "br":
                text += "\n"
            elif el.tag.endswith("}blip"):
                pics.append(str(el.get(R_EMBED)))
        out.append((norm(text), pics))
    return out, media


def survey_text(exp: str) -> str:
    return "\n".join(t for t, _ in docx_paragraphs(RAW / f"{exp}_survey.docx")[0])


def email_media(exp: str) -> dict[str, str]:
    """link -> media path inside the survey .docx: the picture of the block's email question."""
    paras, media = docx_paragraphs(RAW / f"{exp}_survey.docx")
    out = {}
    for _, (link, question, _t, _b) in EXPERIMENTS[exp]["arms"].items():
        starts = [i for i, (t, _) in enumerate(paras) if re.match(rf"\s*{question}\b", t)]
        assert len(starts) == 1, (exp, question, starts)
        i = starts[0]
        while not paras[i][1]:
            # No question may come between the picture's question and its picture.
            assert TRUST_Q not in paras[i][0] and "End of Block" not in paras[i][0], (exp, link)
            i += 1
        assert len(paras[i][1]) == 1, (exp, question)
        out[link] = "word/" + media[paras[i][1][0]]
    return out


def picture_path(exp: str, link: str) -> Path:
    return EMAILS / f"{image_id(exp, link)}.png"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_instrument(exp: str) -> None:
    text = survey_text(exp)
    flat = re.sub(r"\s+", " ", text)
    assert re.sub(r"\s+", " ", TRANSITION) in flat, exp
    for opt in QUESTIONNAIRE_OPTIONS:
        assert opt in text, (exp, opt)
    if exp != "e1":
        for k, v in VIEWS.items():
            assert f"O {v} ({k})" in text, (exp, v)
    # The manipulation .docx is a second witness to the pictures' words.
    man = [t.strip() for t, _ in docx_paragraphs(RAW / f"{exp}_manipulation.docx")[0]]
    assert SENDER in man, exp
    for para in BODY:
        assert man.count(para) == len(EXPERIMENTS[exp]["arms"]), (exp, para)
    for link in (a[0] for a in EXPERIMENTS[exp]["arms"].values()):
        last = LAST_LINES[link]
        assert any(man[i : i + len(last)] == last for i in range(len(man))), (exp, link)


# --- the data ------------------------------------------------------------------------------
def read_sav(exp: str) -> tuple[pd.DataFrame, Any]:
    return pyreadstat.read_sav(str(RAW / f"{exp}.sav"))


def assignment(exp: str, d: pd.DataFrame, meta: Any) -> pd.Series:
    cfg = EXPERIMENTS[exp]
    shown = pd.DataFrame({code: d[t].notna() for code, (_, _, t, _) in cfg["arms"].items()})
    count = shown.sum(axis=1)
    assert set(count) <= {0, 1}, exp
    reached = count.eq(1)
    assert int(reached.sum()) == cfg["n"], (exp, int(reached.sum()))
    arm = shown.idxmax(axis=1).where(reached)
    assert d.loc[reached, cfg["assign"]].astype(int).equals(arm[reached].astype(int)), exp
    assert d.loc[~reached, cfg["assign"]].isna().all(), exp
    for code, (_, _, t, b) in cfg["arms"].items():
        sel = arm.eq(code)
        assert d.loc[sel, b].notna().all() and d.loc[~sel, b].isna().all(), (exp, code)
        assert [meta.variable_value_labels[t][float(k)] for k in range(-2, 3)] == TRUST_LABELS
        assert [meta.variable_value_labels[b][float(k)] for k in range(1, 6)] == BOOK_LABELS
        assert norm(meta.column_names_to_labels[t]).strip() == TRUST_Q, (exp, t)
        assert norm(meta.column_names_to_labels[b]).strip() == BOOK_Q, (exp, b)
    assert arm[reached].value_counts().to_dict() == cfg["arm_n"], exp
    return arm


def _label(series: pd.Series, mapping: dict[int, str], blank: set[int] | None = None) -> pd.Series:
    blank = blank or set()
    vals = set(series.dropna().astype(int))
    assert vals <= set(mapping) | blank, (series.name, vals - set(mapping) - blank)
    return series.map(lambda v: None if pd.isna(v) or int(v) in blank else mapping[int(v)])


def prep(exp: str) -> pd.DataFrame:
    check_instrument(exp)
    d, meta = read_sav(exp)
    cfg = EXPERIMENTS[exp]
    assert len(d) == cfg["n_rows"], (exp, len(d))
    assert d["Finished"].eq(1).all() and d["consent"].eq(1).all(), exp
    assert d["ResponseId"].is_unique, exp
    arm = assignment(exp, d, meta)
    keep = arm.notna()
    d, arm = d[keep].reset_index(drop=True), arm[keep].astype(int).reset_index(drop=True)
    trust = pd.Series(pd.NA, index=d.index, dtype="Int64")
    book = pd.Series(pd.NA, index=d.index, dtype="Int64")
    for code, (_, _, t, b) in cfg["arms"].items():
        sel = arm.eq(code)
        trust[sel] = (d.loc[sel, t] + 3).astype(int)
        book[sel] = d.loc[sel, b].astype(int)
    assert trust.between(1, 5).all() and book.between(1, 5).all(), exp
    # The authors' own outcome columns agree with ours for every person.
    assert trust.astype(int).equals(d["DV_TrustInEmail"].astype(int)), exp
    assert book.astype(int).equals(d["DV_BookViaLink"].astype(int)), exp
    out = pd.DataFrame({"pid": exp + "_" + d["ResponseId"], "link": arm, "trust": trust,
                        "book": book})  # fmt: skip
    age = d["Age"]
    assert age.notna().all() and age.between(18, 100).all() and age.eq(age.round()).all(), exp
    out["age"] = age.astype(int)
    out["gender"] = _label(d["Gender"], GENDER)
    out["ethnicity"] = _label(d["EthUK"], ETHNICITY)
    out["education"] = _label(d["US_UK_Education"], EDUCATION, EDUCATION_BLANK)
    out["income"] = _label(d["Income"], INCOME)
    out["party_id"] = _label(d["PoliticalParty_UK"], PARTY, PARTY_BLANK)
    hh = d["HouseholdSize"]
    assert hh.notna().all() and set(hh.astype(int)) <= set(range(1, 12)), exp
    out["household_size"] = hh.map(lambda v: "11 or more" if v == 11 else str(int(v)))
    out["urban_rural"] = _label(d["Urbanicity"], URBAN)
    out["difficulty_paying_bills"] = _label(d["FInancialHardship"], HARDSHIP, HARDSHIP_BLANK)
    if exp != "e1":
        out["economic_views"] = _label(d["Conservatism_Econ"], VIEWS)
        out["social_views"] = _label(d["Conservatism_Social"], VIEWS)
    return out


# --- the pictures --------------------------------------------------------------------------
def extract_pictures() -> None:
    EMAILS.mkdir(exist_ok=True)
    for exp in EXPERIMENTS:
        z = zipfile.ZipFile(RAW / f"{exp}_survey.docx")
        for link, member in email_media(exp).items():
            dest = picture_path(exp, link)
            data = z.read(member)
            if dest.exists():
                assert dest.read_bytes() == data, (exp, link, "two different pictures, one id")
            else:
                dest.write_bytes(data)
    # The shared pictures really are shared, and the two clear-link pictures are not.
    for link, exps in {"control": ("e1", "e2", "e3"), "here": ("e2", "e3")}.items():
        blobs = {zipfile.ZipFile(RAW / f"{e}_survey.docx").read(email_media(e)[link]) for e in exps}
        assert len(blobs) == 1, link
    a = zipfile.ZipFile(RAW / "e1_survey.docx").read(email_media("e1")["clear"])
    b = zipfile.ZipFile(RAW / "e3_survey.docx").read(email_media("e3")["clear"])
    assert a != b


def pictures() -> dict[str, tuple[str, str]]:
    """image id -> (experiment it is first fielded in, link)."""
    out: dict[str, tuple[str, str]] = {}
    for exp, cfg in EXPERIMENTS.items():
        for link, *_ in cfg["arms"].values():
            out.setdefault(image_id(exp, link), (exp, link))
    return out


def catalogue_entries() -> dict[str, dict[str, str]]:
    extract_pictures()
    out = {}
    for iid, (exp, link) in sorted(pictures().items()):
        used = [
            e
            for e in EXPERIMENTS
            if any(image_id(e, a[0]) == iid for a in EXPERIMENTS[e]["arms"].values())
        ]
        where = "; ".join(
            f"Experiment {e[1]} Materials - Email Survey Details.docx, {email_media(e)[link]}"
            for e in used
        )
        question = next(a[1] for a in EXPERIMENTS[exp]["arms"].values() if a[0] == link)
        out[iid] = {
            "file": str(picture_path(exp, link).relative_to(REPO / "data")),
            "sha256": sha(picture_path(exp, link)),
            "source": "https://osf.io/7ze84/ (osfstorage): the picture the fielded survey shows "
            f"in its UK question {question}, from the Word export of the survey ({where}); "
            "bytes unchanged.",
            "licence": LICENCE,
            "text_in_image": text_in_image(link),
            "description": DESCRIPTION[link],
        }
    return out


def write_catalogue() -> None:
    """Add or refresh only this study's entries; re-read first, others are editing too."""
    path = CATALOG / "images.json"
    current = json.loads(path.read_text())
    current.update(catalogue_entries())
    path.write_text(json.dumps(current, indent=2, ensure_ascii=False))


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
            lines.append(["text": c.string, "y": 1 - o.boundingBox.maxY, "x": o.boundingBox.minX])
        }
    }
    out[(path as NSString).lastPathComponent] = lines
}
let data = try! JSONSerialization.data(withJSONObject: out, options: [.sortedKeys])
FileHandle.standardOutput.write(data)
"""


def fold(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.lower())


def run_ocr() -> list[str]:
    """Problems: pictures whose OCR words differ from text_in_image after folding."""
    files = {iid: picture_path(*where) for iid, where in pictures().items()}
    with tempfile.TemporaryDirectory() as tmp:
        src, exe = Path(tmp) / "ocr.swift", Path(tmp) / "ocr"
        src.write_text(_SWIFT)
        subprocess.run(["swiftc", "-O", str(src), "-o", str(exe)], check=True)
        res = subprocess.run([str(exe), *map(str, files.values())], check=True, capture_output=True)
    raw = json.loads(res.stdout)
    bad = []
    for iid, path in files.items():
        lines = sorted(raw[path.name], key=lambda w: (round(w["y"], 2), w["x"]))
        got = " ".join(w["text"] for w in lines)
        if fold(got) != fold(text_in_image(pictures()[iid][1])):
            bad.append(f"{iid}: OCR read {got!r}")
    return bad


# --- the recipes ---------------------------------------------------------------------------
def data_file(exp: str) -> str:
    return f"{STUDY_ID}_{exp}.csv"


def recipe_path(exp: str) -> Path:
    return REPO / "recipes" / "images" / f"{STUDY_ID}_{exp}.yaml"


def arm_text(link: str) -> str:
    return f'"{text_in_image(link)}" <image>'


def recipe(exp: str) -> dict[str, Any]:
    cfg = EXPERIMENTS[exp]
    arms = [
        {
            "raw_values": {"link": code},
            "condition_num": code,
            "factors": {"link": FACTOR_LEVEL[link]},
            "text": arm_text(link),
            "images": [image_id(exp, link)],
        }
        for code, (link, *_) in cfg["arms"].items()
    ]
    n = cfg["n"]
    rejected = {
        "host_identification": "Which organisation hosts the link (UK_DisflLinkSourceID, "
        "UKfluLinkID, UKEmailShortURL_ID, UKHyperlinkEmail_ID), on the next page: a check the "
        "authors score correct or not (DV_IdentifyWebHostOrgCat), so a comprehension check "
        "(CONVENTIONS, attention and recall checks); its options name Pharmacy-US, a US sender "
        f"no UK email showed. {n:,} answers.",
        "link_fluency": "How difficult or easy the link is to read, the link reprinted, on the "
        "next page: a manipulation check, whose option labels differ by block (Difficult/Easy "
        "in the clear-link and bit.ly blocks, Quite difficult/Quite easy elsewhere). "
        f"{n:,} answers.",
        "text_message_experiment": "An earlier, separate text-message invitation experiment and "
        "the pathways questions (OSF ed5an), fielded before this block; not in this deposit's "
        "materials.",
        "us_versions": "The US blocks and the US studies (the deposit's Experiments 1b-3b): a "
        "fictitious US pharmacy as sender, not the NHS.",
    }
    persona_note = (
        "age; gender (Other (feel free to specify) written Other); ethnicity (the five ONS "
        "groups as worded); education (Edu_UK's labels via the authors' combined code; Other "
        "blank); household income after tax (Income_UK's six bands; Prefer not to say blank); "
        "party (Other written Other; Prefer not to say blank); household size (11+ written 11 "
        "or more); type of area; difficulty paying bills over the last year (Prefer not to say "
        "blank)"
    )
    if exp != "e1":
        persona_note += (
            "; self-description on economic and on social issues (Strongly Liberal to Strongly "
            "Conservative; asked after the email, kept on the osf_yu4cg ruling)"
        )
    dropped = (
        "\n\nThe file holds 25 more rows (1 Feb 2022, about five minutes each) with no answer in "
        "any email block and no XPWebLink: they never reached an email and are not built."
        if exp == "e3"
        else ""
    )
    links = ", ".join(f"{c} {FACTOR_LEVEL[a[0]]}" for c, a in cfg["arms"].items())
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_osf_7ze84.py; every judgement is in its docstring. Image list
{IMG_ID}.

{cfg["label"]} of three, UK adults ({cfg["sample"]}), {n:,} people.{dropped}

THE EXPERIMENT. After a transition page (the shared context, word-for-word), each person saw
one invitation email from "COVID-19 - Email Invitations" with the NHS logo, identical but for
its booking link, as a picture, and on the same page answered the two outcomes. Arms
(XPWebLink codes): {links}. The condition quotes every word of the picture (sender line, the
logo's letters NHS, the paragraphs, the booking line and link), " / " between lines, then
<image>. No words of ours.

ASSIGNMENT. Read from the routing (the block whose questions a person answered: exactly one
each), asserted equal to the authors' {cfg["assign"]}.

OUTCOMES. Trust stored -2..2, built 1 Very suspicious .. 5 Very trustworthy (+3; equals the
authors' DV_TrustInEmail for everyone). Booking 1 Very unlikely .. 5 Very likely. Nothing
missing. Not built: the host-identification and link-fluency questions on the next page
(see considered_and_rejected).

EARLIER IN THE SURVEY, and not in the condition: vaccination questions, a separate
text-message invitation experiment, health and demographic questions and the pathways
questions (OSF ed5an).

PERSONA (as asked): {persona_note}. Not persona: vaccination and COVID history, health
conditions (the outcome's domain).

Checked against the appendix's preregistered one-way ANOVAs (trust and booking F, both
reproduced to two decimals from the built rows; tests/test_gen_osf_7ze84.py)."""
    scale_t = {"min": 1, "max": 5, "min_label": TRUST_LABELS[0], "mid_label": TRUST_LABELS[2],
               "max_label": TRUST_LABELS[4]}  # fmt: skip
    scale_b = {"min": 1, "max": 5, "min_label": BOOK_LABELS[0], "mid_label": BOOK_LABELS[2],
               "max_label": BOOK_LABELS[4]}  # fmt: skip
    return {
        "study_id": STUDY_ID,
        "experiment": exp,
        "source": "osf",
        "title": (
            "The web link in an NHS COVID-19 booster invitation email: trust in the email and "
            f"intention to click to book (UK adults, {cfg['label']} of three, "
            f"{cfg['sample'].split(', ')[-1]})"
        ),
        "data_file": data_file(exp),
        "min_respondent_age": 16,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_vars": ["link"],
            "shared_context": TRANSITION,
            "factors": ["link"],
            "considered_and_rejected": rejected,
            "arms": arms,
        },
        "outcomes": [
            {"var": "trust", "task_num": 0, "question": TRUST_Q, "scale": scale_t},
            {"var": "book", "task_num": 1, "question": BOOK_Q, "scale": scale_b},
        ],
        "response_recode": {k: k for k in range(1, 6)},
        "missing_codes": [],
        "persona_map": {f: f for f in persona_fields(exp)},
    }


def render(exp: str) -> str:
    return yaml.safe_dump(recipe(exp), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--catalogue", action="store_true", help="extract emails, add images.json")
    ap.add_argument("--ocr", action="store_true", help="re-read every email picture (macOS)")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.catalogue:
        write_catalogue()
        print(f"updated data/catalog/images.json ({STUDY_ID} entries only)")
        return 0
    if args.ocr:
        bad = run_ocr()
        print("\n".join(bad) or f"OCR agrees with text_in_image for all {len(pictures())}")
        return 1 if bad else 0
    status = 0
    for exp in EXPERIMENTS:
        if args.prep:
            path = RAW / data_file(exp)
            prep(exp).to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)}")
            continue
        text, path = render(exp), recipe_path(exp)
        if args.check:
            same = path.exists() and path.read_text() == text
            print(("matches " if same else "DIFFERS ") + path.name)
            status |= 0 if same else 1
            continue
        path.write_text(text)
        print(f"wrote {path.relative_to(REPO)}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
