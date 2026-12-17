#!/usr/bin/env python3
"""Write recipes/manylabs2_*.yaml and recipes/images/manylabs2_*.yaml: sixteen Many Labs 2
recipes (twelve text, four image).

Klein RA, Vianello M, Hasselman F, et al. (2018), "Many Labs 2: Investigating Variation in
Replicability Across Samples and Settings", Advances in Methods and Practices in
Psychological Science 1(4):443-490, doi:10.1177/2515245918810225. OSF project 8cd4r
(https://osf.io/8cd4r/), CC0 1.0 Universal on the project and on its Codebooks and Study
Files (iumfx), Data and Results (fanre) and Materials (3r9tm) components, read from the OSF
API on 10 Dec 2026. Collected 2014-2015; each person took one slate of about 13 effects in a
random order. Slate 1 is ML2_S1.csv, 7,263 people; Slate 2 is ML2_S2.csv, 8,042 people at
69 sites.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

WHAT IS BUILT. Two Slate 2 effects, one recipe each, study_id "manylabs2":
- tversky (KeyTable Tversky.1, export tags tver1.1 / tver2.1): Tversky & Kahneman (1981),
  "drive 20 minutes to save". You are buying a ceramic vase and a wall hanging; the wall
  hanging is cheaper at the other branch, 20 minutes' drive away. Between people, the
  saving is on the cheap item (vase $250, wall hanging $30 -> $20; tver2.1, the KeyTable's
  "Cheap") or on the expensive one (vase $30, wall hanging $250 -> $240; tver1.1,
  "Expensive"). "Would you make the trip to the other store?", Yes / No.
- hsee (Hsee.1, hsee1.1 / hsee2.1): Hsee (1998), "less is better". A friend's goodbye gift,
  a $90 wool scarf from a $10-$100 range (hsee1.1, "Scarf") or a $110 wool coat from a
  $100-$1,000 range (hsee2.1, "Coat"). "How generous do you think your friend was?", 0
  (not generous at all) to 6 (extremely generous).

THE ASSIGNMENT. Each arm is its own Qualtrics block holding the one question (and a page
timer); a BlockRandomizer (SubSet 1 of 2) chose the block (the .qsf survey flow, asserted
for the US version). The merged file has no clean assignment column: the display-order
columns (DO.BR.FL_18, DO.BR.FL_24) carry other studies' block names at most sites, because
the flow ids differ between site versions. So the arm is derived from which of the two
answer columns is filled, as the KeyTable's own study.vars do, and nobody in the file has
both filled (asserted). A person with neither filled has no row: whether they skipped a
question or never reached it, there is no answer to keep.

WHICH SITES. Language == "English" only, 5,719 of 8,042 people, 38 sites (sources) in 23
data files. Every English site is kept, each with its OWN version's wording, because
English sites outside the US localised the currency and amounts. The deposit ships only
the US version ("ML2 Slate 2 Qualtrics File.qsf"); the per-site versions are in OSF iumfx's
"Qualtrics (.qsf) Files.zip" (https://osf.io/download/4w83k/), whose README names
ML2_Slate2_US-Eng_In-lab_DEPLOY_r.qsf as the standard version, identical to the deposit's
file for these questions (asserted). Each person's version is read from the data's `.id`
(the site's data file name), mapped to its .qsf by QSF_OF below (asserted complete):
- tversky has EIGHT wordings: US dollars (the US, UK, Canadian, Australian and New Zealand
  versions; the UK versions print "$"), UAE dirhams, Indian rupees, Malaysian ringgit
  (RM), euros (the Netherlands English version), naira, rand and shilingi. The localised
  amounts are not conversions of $30/$250 (India: Rs. 1,000 / 7,500, saving Rs. 125 or
  500); each row prints its own version's amounts, word-for-word.
- hsee has SEVEN: the UAE version kept dollars here.
NO TVERSKY ANSWERS IN INDIA. The four Indian sites (amity, amityon, isb, mturk_india; 758
people) have no tver answer at all, in either arm, though their .qsf files hold both blocks
in the survey flow; the deposit does not say why, and the published global N (7,228) is
every tver answer in the file, so the authors had none from India either. The rupee
wording therefore has no rows and no arm in the tversky recipe (asserted: none answered),
and tversky keeps 34 sites, hsee all 38.
One recipe per effect, with two factors: the randomised one (discount_on, gift) and
`currency`, the site version's wording, which is NOT randomised (it goes with the site).
QC rule 5 then sees each factor change the text. Arm codes in the derived file are ours.

THE QUESTIONS. Each block is one question: the scenario and the question in one text.
The scenario is the condition and the closing question is the outcome, both word-for-word
(asserted to end the text). hsee's first sentence, identical in all seven wordings
(asserted), is the shared context. tversky has no shared sentence: its first sentence
already carries the prices. Choices and codes from each .qsf: tversky 1 = "Yes, I would go
to the other branch.", 2 = "No, I would not go to the other branch." (choice ids; the US
version's RecodeValues are the identity, the others have none); hsee's seven buttons carry
RecodeValues 0-6, the end labels "not generous at all" (0) and "extremely generous" (6),
the same in every version (asserted). Typography normalised (HTML stripped, entities,
non-breaking spaces such as South Africa's "2 700 rand"); "€" kept as the source prints it.
No words added.

EXCLUSIONS. The KeyTable's rule for both analyses is study.cases.include = "X > 0" on the
answer. For tversky (codes 1, 2) it removes nothing beyond blanks. For hsee, on a 0-6 scale,
it also removes every real "0 = not generous at all" answer (9 scarf and 36 coat answers
across all sites, which is exactly why the published Ns are 3,850 and 3,796 where the file
holds 3,859 and 3,832). Those are genuine answers, so the rows KEEP them; the test applies
the KeyTable's rule to the built rows and asserts the published numbers, and asserts the
exact count the rule removes. No other exclusion: the published global Ns equal every
non-blank answer in the file (checked by the test).

PERSONA. Sex only ("What is your sex?": Male, Female, Other; "Prefer not to answer" and
blanks left empty), labels from each version's .qsf, identical in all 23 English versions
with choice ids 1-4 (asserted). Age, education and ethnicity are not in the public data;
absent stays absent. The site's country (`Country`) is NOT mapped: it is where the session
ran, not a fact anyone reported about themselves (MTurk India, a UAE university with many
expatriate students), the persona schema has no field for it, and CONVENTIONS ("Background")
puts where a survey ran in the background record, which is one sentence per recipe and
cannot vary by site. Kept in the derived file (`site`, `country`, `version`) for tracing;
the currency a row prints already carries the version. Also not mapped, though in the
file: the MacArthur ladder (`seslad`) and the other individual-difference measures, which
the brief did not ask for. Participant ids are the Qualtrics ResponseID, namespaced by the
pipeline ("manylabs2:R_..."); the same person appears in both recipes, as they took both.

JEV. scripts/recipe_prep.py was NOT run: it makes paid API calls, which this build's brief
did not allow. Its four questions are answered mechanically here: the assignment is the
filled answer column (asserted exclusive), the persona is the one demographic in the file,
the only non-answer label is "Prefer not to answer" (sex code 4), and the questions carry
no directives.

THE SECOND BATCH (17 Dec 2026). Fourteen more recipes, written by the generic code below
the first two effects (which keep their own code, so their recipes are unchanged byte for
byte). One function per effect, view_<effect>(qsf), reads what each arm's screens showed in
one fielded version; NEW holds every other judgement (which columns say a person met an
arm, which hold the answers, typed or coded). Text recipes in recipes/, image recipes in
recipes/images/:
- Slate 1, text: rottenstreich (Rottenstreich.1), bauer (Bauer.1-5), hauser (Hauser.1),
  kay (Kay.1), ross_supermarket (Ross.1).
- Slate 2, text: ross_speeding (Ross.2), risen (Risen.1/.3), schwarz (Schwarz.1a-c), shafir
  (Shafir.1), knobe (Knobe.1-2).
- Image: giessner (IMG122, Giessner.1, the organisation chart), gray (IMG208, Gray.1-3: the
  manipulation is ONLY the two captioned photographs, so it cannot be a text recipe; LEDGER
  158), critcher (IMG209, Critcher.1: the phone's picture prints the model number that is
  the anchor, so the picture is part of the manipulation), hauser_diagram (IMG210,
  Hauser.4: Slate 2's trolley dilemmas tell the reader to use the track diagram).
Each effect's notes say what it shows; the shared rules:
- SITES AND WORDING. Every English-language site, each with its own version's wording, as
  for the first two effects. Slate 1's per-site versions are in the same zip (QSF_OF_S1,
  asserted complete; its standard version is byte-identical to the deposit's Slate 1
  .qsf). Versions whose screens are identical for an effect share a wording (the key is the
  rendered content itself); the group holding the standard US version is "standard",
  others are named by a word their text carries (`names`) or by their sites' countries. A
  `version` factor carries the wording where there is more than one; two wordings that
  agree for one arm share that arm (the UAE's Risen rewords only the "done" scenario), and
  the arm's `version` names the first wording in order that showed it. Not randomised.
- TEXT. text_of() renders a .qsf fragment: inline tags vanish with no space (Navarra's
  "&euro;<u>4</u>0" is "€40"; the first batch's norm() put a space there), block tags and
  <br> break lines, a picture is <image> on its own line, a one-row table is layout (its
  cells become lines) and a many-row table is data (Bauer's chart: one line per row, cells
  joined by " | "). Typography normalised, zero-width spaces dropped; no words added
  except the stated additions below, which the tests list exhaustively.
- WORDS OF OURS. The enumeration after an unordered choice ('1 means "..."; 2 means
  "...".', the ML1 convention); Kay's joins "You then read:" and its fill clause "(here the
  screen repeated the goal you had typed)" (CONVENTIONS, "A per-respondent fill the deposit
  does not hold"; the typed goal is not in the public data); Ross's 'You were asked:'
  before the two estimate questions on the choice rows; Schwarz's 'You were asked:' /
  'You were then asked:' (the n8azj form of "Repeated measures within one block");
  Giessner's "Report only your answer for this statement." after each matrix statement
  (CONVENTIONS, "One stem, several labelled answer fields"). Dropped as mechanics: "(select
  one option below)" (Rottenstreich), the printed item numbers "1)"-"5)" (Bauer) and
  "1."-"5." (Giessner).
- DECORATIVE PICTURES. Kay's two passage pages each show a picture (stars, leaves), the same
  graphic in both arms; they carry no manipulation and are not carried (the text recipe
  says so in its notes). Every other picture on these effects' screens is built as an
  image recipe.
- THE ARM is read from a display marker where the deposit keeps one (the scenario page's
  own column holds 1 when it was shown: bau, rise, knob, geis, gray), else from which
  answer columns are filled; nobody has two arms (asserted). A person with no kept answer
  has no row.
- TYPED ANSWERS (Critcher's percentage, Ross's estimate of peers): kept only as a whole
  number written in digits from 0 to 100 (parse_percent), never interpreted; anything else
  is dropped and counted in the notes. This is the ML1 rule (whole numbers in digits) with
  the range the question itself sets, a percentage, which is also the KeyTable's
  between(X,0,100). The authors' as.numeric also keeps typed decimals ("97.7", ".4"); these
  rows do not (6 Critcher, 3 + 8 Ross answers), and the tests add exactly those back to
  reproduce the published results.
- NOT BUILT. Critcher's two pencil-and-paper versions (the US "pencilpaper" sites and
  Wilfrid Laurier): their screen only sent the participant to the experimenter, and the
  paper's wording is not in the .qsf. Ross's second estimate field ("What % would refuse
  ...? (Total % should be 100%)"): the screen asked the two to sum to 100, and the KeyTable
  analyses only the first. The trolley dilemmas' follow-up "Have you read about or
  considered moral dilemmas of this sort ... before?", a question about the person.
- PERSONA. Slate 2: sex, as for the first two effects. Slate 1's public data has no sex,
  age or education; its one demographic is political ideology (`politics`, "Please rate
  your political ideology on the following scale."), mapped with each version's own seven
  labels (left-wing to right-wing; the UAE version liberal to conservative).
- UK FIT, read per effect: every one is fit for UK use. The UK sites (Winchester in Slate
  1; LSE, Northumbria and Salford in Slate 2) fielded the standard wording with dollars
  ($50 cash in Rottenstreich, $80 fine in Ross, a salary of 49,000 dollars in Giessner)
  except Bauer, whose UK version uses litres, and Critcher, whose UK version asks for the
  share sold in Western Europe. Two are framed by US institutions and kept as fielded:
  Ross's speeding ticket (county police, municipal court, mph) and Shafir's custody case
  decided by a jury; the choices they ask about (pay a fine or contest it; which parent)
  carry over.
- ANSWER KEY (tests/test_gen_manylabs2.py). For every KeyTable analysis above, the authors'
  own definitions (study.vars, study.cases.include, varfun.* in manylabRs_SOURCE.R) applied
  to the built English rows equal their Global CLEAN_CASE English cases site by site, and
  together with the deposit's non-English answers reproduce Global RESULTS.csv (N, cells,
  t or Fisher's odds ratio, Shafir's z, Schwarz's two correlations). Two exceptions, both
  findings about the authors' code: Giessner.1's per-person mean is garbled by a row/column
  indexing slip (its values correlate -0.02 with the items' mean), so its people and cell
  sizes are reproduced and its t is not; Schwarz.1a's CLEAN_CASE file pairs uIDs with
  other people's values, so it is compared as a multiset.
- JEV: not run (paid calls need rich's yes). The four recipe_prep questions are answered
  mechanically: the assignment is the display marker or answer column (asserted
  exclusive), the persona is the one demographic in each slate's public file, and the only
  non-answer label is sex's "Prefer not to answer".

    uv run python scripts/gen_manylabs2.py --prep    # code the data
    uv run python scripts/gen_manylabs2.py --images  # fetch the graphics, images.json
    uv run python scripts/gen_manylabs2.py           # write the recipes
    uv run python scripts/gen_manylabs2.py --check   # exit 1 if any recipe differs
"""

from __future__ import annotations

import argparse
import html
import json
import re
import zipfile
from collections import Counter
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY = "manylabs2"
RAW = REPO / "data" / "raw" / STUDY
DATA_S2 = RAW / "ML2_S2.csv"
QSF_US = RAW / "ML2 Slate 2 Qualtrics File.qsf"
QSF_DIR = RAW / "qsf_zip"
QSF_ZIP = QSF_DIR / "Qualtrics (.qsf) Files.zip"
OSF_ZIP = RAW / "OSFdata.zip"
RECIPES = REPO / "recipes"
LICENCE = (
    "CC0 1.0 Universal, stated on OSF project 8cd4r and on its Codebooks and Study Files "
    "(iumfx), Data and Results (fanre) and Materials (3r9tm) components, read from the OSF "
    "API on 10 Dec 2026."
)
PAPER = (
    'Klein RA, Vianello M, Hasselman F, et al. (2018), "Many Labs 2: Investigating '
    'Variation in Replicability Across Samples and Settings", Advances in Methods and '
    "Practices in Psychological Science 1(4):443-490, doi:10.1177/2515245918810225. OSF "
    "project 8cd4r (https://osf.io/8cd4r/)."
)

N_SLATE2 = 8042
N_ENGLISH = 5719

# The site's data file (the merged file's `.id`) -> the .qsf it ran, from the zip.
QSF_OF = {
    "ML2_Slate2_USEng_Inlab_DEPLOY_r.csv": "ML2_Slate2_US-Eng_In-lab_DEPLOY_r.qsf",
    "ML2_Slate2_USEng_Inlab_DEPLOY_nunziato_r.csv": "ML2_Slate2_US-Eng_In-lab_DEPLOY_nunziato_r.qsf",
    "ML2_Slate2_USEng_mTurk_JC_r.csv": "ML2_Slate2_US-Eng_mTurk_JC_r.qsf",
    "ML2_Slate2_USEng_Inlab_DEPLOY__brooklyn_cuny_r.csv": (
        "ML2_Slate2_US-Eng_In-lab_DEPLOY_-_brooklyn_cuny_r.qsf"
    ),
    "ML2_Slate2_USEng_Inlab_DEPLOY__georgefox_r.csv": (
        "ML2_Slate2_US-Eng_In-lab_DEPLOY_-_georgefox_r.qsf"
    ),
    "ML2_Slate2_USEng_Inlab_DEPLOY__queensland2_r.csv": (
        "ML2_Slate2_US-Eng_In-lab_DEPLOY_-_queensland2_r.qsf"
    ),
    "ML2_Slate2_USEng_DEPLOY__hawaiion_r.csv": "ML2_Slate2_US-Eng_DEPLOY_-_hawaiion_r.qsf",
    "ML2_Slate2_USEng_Inlab_DEPLOY__Hearing_r.csv": "ML2_Slate2_US-Eng_In-lab_DEPLOY_-_Hearing_r.qsf",
    "ML2_Slate2_USEng_Inlab_DEPLOY__jmu_r.csv": "ML2_Slate2_US-Eng_In-lab_DEPLOY_--_jmu_r.qsf",
    "ML2_Slate2_UKEng_Inlab_DEPLOY_r.csv": "ML2_Slate2_UK-Eng_In-lab_DEPLOY_r.qsf",
    "ML2_Slate2_UKEng_Inlab_DEPLOY__salford_r.csv": "ML2_Slate2_UK-Eng_In-lab_DEPLOY_-_salford_r.qsf",
    "ML2_Slate2_CanadaEng_online_DEPLOY__carleton_r.csv": (
        "ML2_Slate2_Canada-Eng_online_DEPLOY_-_carleton_r.qsf"
    ),
    "ML2_Slate2_AustraliaEng_online_DEPLOY__unsw_r.csv": (
        "ML2_Slate2_Australia-Eng_online_DEPLOY_-_unsw_r.qsf"
    ),
    "ML2_Slate2_New_ZealandEng_online_DEPLOY__vuw_r.csv": (
        "ML2_Slate2_New_Zealand-Eng_online_DEPLOY_-_vuw_r.qsf"
    ),
    "ML2_Slate2_EngUAE_r.csv": "ML2_Slate2_Eng-UAE_r.qsf",
    "ML2_Slate2_IndiaEng_MTurk_r.csv": "ML2_Slate2_India-Eng_MTurk_r.qsf",
    "ML2_Slate2_IndiaEng_Inlab_DEPLOY__Amity_r.csv": "ML2_Slate2_India-Eng_In-lab_DEPLOY_-_Amity_r.qsf",
    "ML2_Slate2_IndiaEng_Inlab_DEPLOY__isb_r.csv": "ML2_Slate2_India-Eng_In-lab_DEPLOY_-_isb_r.qsf",
    "ML2_Slate2_MalaysiaEng_Inlab_r.csv": "ML2_Slate2_Malaysia-Eng_In-lab_r.qsf",
    "ML2_Slate2_NetherlandsEng_Inlab_r.csv": "ML2_Slate2_Netherlands-Eng_In-lab_r.qsf",
    "ML2_Slate2_NigeriaEng_Inlab_r.csv": "ML2_Slate2_Nigeria-Eng_In-lab_r.qsf",
    "ML2_Slate2_South_AfricaEng_Inlab_DEPLOY_r.csv": "ML2_Slate2_South_Africa-Eng_In-lab_DEPLOY_r.qsf",
    "ML2_Slate2_TanzaniaEng_Inlab_DEPLOY_r.csv": "ML2_Slate2_Tanzania-Eng_In-lab_DEPLOY_r.qsf",
}
STANDARD_QSF = "ML2_Slate2_US-Eng_In-lab_DEPLOY_r.qsf"

# Currency of each version's wording, by the word or sign it prints (checked against the
# text in `wordings`: every version's text must contain its marker, and no other's).
CURRENCY_MARK = {
    "dollars": "$",
    "dirhams": "dirhams",
    "rupees": "Rs.",
    "ringgit": "RM",
    "euros": "€",
    "naira": "naira",
    "rand": "rand",
    "shilingi": "shilingi",
}

# Wordings nobody at an English site answered: no arm is declared for them (asserted).
NOT_ANSWERED = {"tversky": {"rupees"}, "hsee": set()}

SEX = {1: "Male", 2: "Female", 3: "Other"}  # 4 "Prefer not to answer" -> empty
SEX_CHOICES = ("Male", "Female", "Other", "Prefer not to answer")


# ---------------------------------------------------------------------------
# The effects
# ---------------------------------------------------------------------------

EFFECTS: dict[str, dict[str, Any]] = {
    "tversky": {
        "factor": "discount_on",
        # level -> export tag; order = condition order (the KeyTable's Cheap, Expensive)
        "arms": {"cheap_item": "tver2.1", "expensive_item": "tver1.1"},
        "question": "Would you make the trip to the other store?",
        "choices": (
            "Yes, I would go to the other branch.",
            "No, I would not go to the other branch.",
        ),
        "codes": (1, 2),
        "shared": None,
        "keytable": "Tversky.1",
        "title": (
            "Drive 20 minutes to save on a vase and wall hanging purchase: the saving on the "
            "cheap item or the expensive one; make the trip? (Many Labs 2, Tversky & "
            "Kahneman 1981)"
        ),
    },
    "hsee": {
        "factor": "gift",
        "arms": {"scarf": "hsee1.1", "coat": "hsee2.1"},
        "question": "How generous do you think your friend was?",
        "choices": ("not generous at all", "1", "2", "3", "4", "5", "extremely generous"),
        "codes": (0, 1, 2, 3, 4, 5, 6),
        "shared": (
            "Imagine you are about to leave the country and have received a goodbye gift "
            "from a friend."
        ),
        "keytable": "Hsee.1",
        "title": (
            "A friend's goodbye gift: a pricey wool scarf from a cheap range or a cheap wool "
            "coat from a pricey range; how generous was the friend? (Many Labs 2, Hsee 1998)"
        ),
    },
}

# The standard US wording, transcribed by hand from the deposit's .qsf, to catch a parser
# that reads the wrong question or mangles the text (asserted equal to the parse).
US_TEXT = {
    "tver2.1": (
        "Imagine that you are about to purchase a ceramic vase for $250, and a wall hanging "
        "for $30. The salesman informs you that the wall hanging you wish to buy is on sale "
        "for $20 at the other branch of the store, located 20 minutes drive away."
    ),
    "tver1.1": (
        "Imagine that you are about to purchase a ceramic vase for $30, and a wall hanging "
        "for $250. The salesman informs you that the wall hanging you wish to buy is on sale "
        "for $240 at the other branch of the store, located 20 minutes drive away."
    ),
    "hsee1.1": (
        "Imagine you are about to leave the country and have received a goodbye gift from a "
        "friend. It is a wool scarf, from a nearby department store. The store carries a "
        "variety of wool scarves. The worst costs $10 and the best costs $100. The one your "
        "friend bought you costs $90."
    ),
    "hsee2.1": (
        "Imagine you are about to leave the country and have received a goodbye gift from a "
        "friend. It is a wool coat, from a nearby department store. The store carries a "
        "variety of wool coats. The worst costs $100 and the best costs $1,000. The one your "
        "friend bought you costs $110."
    ),
}


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------

_TYPO = {"\xa0": " ", "’": "'", "‘": "'", "“": '"', "”": '"'}


def norm(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    for a, b in _TYPO.items():
        text = text.replace(a, b)
    return re.sub(r"\s+", " ", text).strip()


def extract_qsfs() -> None:
    """Unpack the English Slate 2 versions from OSF iumfx's zip, beside it."""
    with zipfile.ZipFile(QSF_ZIP) as z:
        for name in QSF_OF.values():
            if not (QSF_DIR / name).exists():
                z.extract(name, QSF_DIR)


@cache
def questions(qsf: str) -> dict[str, dict[str, Any]]:
    """Export tag -> payload, for the questions these recipes read."""
    path = QSF_US if qsf == "deposit" else QSF_DIR / qsf
    survey = json.loads(path.read_text())
    out = {}
    for el in survey["SurveyElements"]:
        if el.get("Element") != "SQ":
            continue
        p = el["Payload"]
        tag = p.get("DataExportTag")
        if tag in US_TEXT or tag == "sex":
            assert tag not in out, (qsf, tag)
            out[tag] = p
    assert set(out) == {*US_TEXT, "sex"}, (qsf, sorted(out))
    return out


def choices(p: dict[str, Any]) -> list[tuple[int, str]]:
    """(recorded code, label) in screen order: RecodeValues where present, else the id."""
    recode = p.get("RecodeValues") or {}
    return [
        (int(recode.get(k, k)), norm(p["Choices"][k]["Display"]))
        for k in (p.get("ChoiceOrder") or p["Choices"])
    ]


def scenario(qsf: str, tag: str, effect: str) -> str:
    """The scenario on one version's screen: the question text without its closing question."""
    text = norm(questions(qsf)[tag]["QuestionText"])
    q = EFFECTS[effect]["question"]
    assert text.endswith(" " + q), (qsf, tag, text)
    return text[: -len(q)].strip()


def check_instrument(effect: str) -> None:
    """What every version's screen offered agrees with what the recipe says it did."""
    e = EFFECTS[effect]
    for qsf in [*sorted(set(QSF_OF.values())), "deposit"]:
        for tag in e["arms"].values():
            got = choices(questions(qsf)[tag])
            labels = [lab for _, lab in got]
            codes = tuple(c for c, _ in got)
            assert codes == e["codes"], (qsf, tag, codes)
            if effect == "tversky":
                assert tuple(labels) == e["choices"], (qsf, tag, labels)
            else:  # the end buttons print "<label> 0" and "<label> 6"
                want = [f"{e['choices'][0]} 0", *e["choices"][1:-1], f"{e['choices'][-1]} 6"]
                assert labels == want, (qsf, tag, labels)
        sex = choices(questions(qsf)["sex"])
        assert norm(questions(qsf)["sex"]["QuestionText"]) == "What is your sex?"
        assert sex == list(enumerate(SEX_CHOICES, 1)), (qsf, sex)
    for tag in e["arms"].values():
        # The parse of the standard version is the hand transcription, and the deposit's
        # own .qsf is the standard version for these questions.
        assert scenario(STANDARD_QSF, tag, effect) == US_TEXT[tag], tag
        assert scenario("deposit", tag, effect) == US_TEXT[tag], tag


def check_flow() -> None:
    """The deposit's .qsf: each arm is its own block, one drawn of the two."""
    survey = json.loads(QSF_US.read_text())
    els = survey["SurveyElements"]
    qid = {
        e["Payload"]["QuestionID"]: e["Payload"].get("DataExportTag")
        for e in els
        if e.get("Element") == "SQ"
    }
    blocks = next(e for e in els if e.get("Element") == "BL")["Payload"]
    blocks = blocks.values() if isinstance(blocks, dict) else blocks
    block_of = {}
    for b in blocks:
        tags = [
            qid.get(x.get("QuestionID"))
            for x in b.get("BlockElements", [])
            if x.get("Type") == "Question"
        ]
        for tag in US_TEXT:
            if tag in tags:
                assert tags == [
                    tag,
                    tag.split(".")[0] + (".1t" if tag.startswith("hsee") else ".t"),
                ]
                block_of[tag] = b["ID"]
    flow = next(e for e in els if e.get("Element") == "FL")["Payload"]

    found: list[set[str]] = []

    def walk(node: dict[str, Any]) -> None:
        if node.get("Type") == "BlockRandomizer":
            kids = {c.get("ID") for c in node.get("Flow", [])}
            for effect in EFFECTS.values():
                want = {block_of[t] for t in effect["arms"].values()}
                if kids == want:
                    assert int(node["SubSet"]) == 1
                    found.append(want)
        for c in node.get("Flow", []):
            walk(c)

    walk(flow)
    assert len(found) == 2, found


@cache
def wordings(effect: str) -> dict[str, dict[str, str]]:
    """currency -> {level: scenario}, over the English versions; each version's wording
    must be one of these and carry exactly one currency's marker."""
    e = EFFECTS[effect]
    out: dict[str, dict[str, str]] = {}
    for qsf in sorted(set(QSF_OF.values())):
        texts = {lvl: scenario(qsf, tag, effect) for lvl, tag in e["arms"].items()}
        cur = currency_of_texts(texts)
        assert out.get(cur, texts) == texts, (effect, qsf, cur)
        out[cur] = texts
    if e["shared"]:
        for texts in out.values():
            for t in texts.values():
                assert t.startswith(e["shared"] + " "), t
    return {c: out[c] for c in CURRENCY_MARK if c in out}


def currency_of_texts(texts: dict[str, str]) -> str:
    hits = {c for c, mark in CURRENCY_MARK.items() if all(mark in t for t in texts.values())}
    assert len(hits) == 1, (hits, texts)
    return hits.pop()


def version_currency(effect: str, qsf: str) -> str:
    e = EFFECTS[effect]
    return currency_of_texts({lvl: scenario(qsf, tag, effect) for lvl, tag in e["arms"].items()})


def built_wordings(effect: str) -> dict[str, dict[str, str]]:
    """The wordings that have rows: every one but NOT_ANSWERED's."""
    return {c: t for c, t in wordings(effect).items() if c not in NOT_ANSWERED[effect]}


def arm_code(effect: str, currency: str, level: str) -> int:
    """Our code: 1.. in (currency, level) order."""
    curs = list(built_wordings(effect))
    levels = list(EFFECTS[effect]["arms"])
    return curs.index(currency) * len(levels) + levels.index(level) + 1


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------

READ = ["ResponseID", ".id", "source", "Country", "Language", "sex", *US_TEXT]


def read_s2() -> pd.DataFrame:
    df = pd.read_csv(DATA_S2, usecols=READ, low_memory=False)
    assert len(df) == N_SLATE2 and df["ResponseID"].is_unique
    return df


def english(df: pd.DataFrame) -> pd.DataFrame:
    en = df[df["Language"] == "English"].copy()
    assert len(en) == N_ENGLISH
    assert set(en[".id"]) == set(QSF_OF), sorted(set(en[".id"]) ^ set(QSF_OF))
    # No non-English site ran an English version.
    assert not set(df.loc[df["Language"] != "English", ".id"]) & set(QSF_OF)
    return en


def prep(effect: str) -> pd.DataFrame:
    """The coded file for one effect: one row per English-site person who answered it."""
    extract_qsfs()
    check_instrument(effect)
    check_flow()
    e = EFFECTS[effect]
    en = english(read_s2())
    tags = list(e["arms"].values())
    both = en[tags].notna().all(axis=1)
    assert not both.any(), int(both.sum())
    out = []
    for _, r in en.iterrows():
        filled = [(lvl, tag) for lvl, tag in e["arms"].items() if pd.notna(r[tag])]
        if not filled:
            continue
        (level, tag) = filled[0]
        value = r[tag]
        assert float(value).is_integer() and int(value) in e["codes"], (r["ResponseID"], value)
        qsf = QSF_OF[r[".id"]]
        cur = version_currency(effect, qsf)
        assert cur not in NOT_ANSWERED[effect], (r["ResponseID"], qsf)
        sex = r["sex"]
        assert pd.isna(sex) or int(sex) in (1, 2, 3, 4)
        out.append(
            {
                "pid": r["ResponseID"],
                "arm": arm_code(effect, cur, level),
                "response": int(value),
                "sex": SEX.get(int(sex), "") if pd.notna(sex) else "",
                "site": r["source"],
                "country": r["Country"],
                "version": qsf,
                "currency": cur,
                e["factor"]: level,
            }
        )
    coded = pd.DataFrame(out)
    assert set(coded["currency"]) == set(built_wordings(effect)), set(coded["currency"])
    assert coded["pid"].is_unique
    return coded


def data_file(effect: str) -> str:
    return f"{STUDY}_{effect}.csv"


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------


def arms(effect: str) -> list[dict[str, Any]]:
    e = EFFECTS[effect]
    out = []
    for cur, texts in built_wordings(effect).items():
        for level, text in texts.items():
            if e["shared"]:
                text = text[len(e["shared"]) :].strip()
            code = arm_code(effect, cur, level)
            out.append(
                {
                    "raw_values": {"arm": code},
                    "condition_num": code - 1,
                    "factors": {e["factor"]: level, "currency": cur},
                    "text": text,
                }
            )
    return out


def sites_line(effect: str) -> str:
    """Which sites carry which wording, for the notes."""
    by_cur: dict[str, list[str]] = {}
    df = english(read_s2())
    for dfile, qsf in QSF_OF.items():
        cur = version_currency(effect, qsf)
        if cur in NOT_ANSWERED[effect]:
            continue
        by_cur.setdefault(cur, []).extend(sorted(set(df.loc[df[".id"] == dfile, "source"])))
    parts = [f"{cur}: {', '.join(sorted(set(s)))}" for cur, s in by_cur.items()]
    return "; ".join(sorted(parts, key=lambda p: list(CURRENCY_MARK).index(p.split(":")[0])))


NOTES = {
    "tversky": """\
Between people, the $10 saving at the other branch (20 minutes' drive away) is on the cheap
item (vase $250, wall hanging $30 on sale for $20; tver2.1, the KeyTable's "Cheap") or on the
expensive one (vase $30, wall hanging $250 on sale for $240; tver1.1, "Expensive"). The scenario
is the condition and "Would you make the trip to the other store?" the outcome, both
word-for-word from the one question text; 1 = "Yes, I would go to the other branch.", 2 = "No, I
would not go to the other branch.", as the .qsf records them. Eight wordings: English sites
outside the US localised the prices (the UK versions kept dollars), so `currency` is a second
factor, set by the site, not randomised, and every row prints its own site's amounts. The
four Indian sites (rupees; 758 people) have no tver answer in the deposit, in either arm, so
the rupee wording has no arm here; the published analysis has none from India either.""",
    "hsee": """\
Between people, the friend's goodbye gift is a $90 wool scarf from a $10-$100 range (hsee1.1,
"Scarf") or a $110 wool coat from a $100-$1,000 range (hsee2.1, "Coat"). The scenario is the
condition (its first sentence, the same in every wording, the shared context) and "How
generous do you think your friend was?" the outcome; 0 = not generous at all to 6 = extremely
generous, as the .qsf records them. Seven wordings: English sites outside the US localised the
prices (the UK and UAE versions kept dollars here), so `currency` is a second factor, set by the
site, not randomised. The KeyTable's inclusion rule ("X > 0") drops every genuine 0 answer from
the published analysis; these rows keep them, and the test reproduces the published numbers by
applying the rule to the built rows.""",
}


def notes(effect: str) -> str:
    coded = pd.read_csv(RAW / data_file(effect))
    return (
        f"{PAPER}\n\nGENERATED by scripts/gen_manylabs2.py; every judgement is in its "
        f"docstring. Slate 2 (2014-2015; each person took about 13 effects in a random "
        f"order). {len(coded):,} people at the English-language sites answered this one "
        f"(5,719 of 8,042 Slate 2 participants were at English-language sites).\n\n"
        f"{' '.join(NOTES[effect].split())}\n\nWording from each site's own fielded .qsf (OSF iumfx, "
        f'"Qualtrics (.qsf) Files.zip"; the deposit\'s .qsf is the standard US version), the '
        f"version read from the data file each person's row came from. Typography normalised; "
        f"no words added. The arm is derived from which of the two answer columns is filled "
        f"(nobody has both). Sites kept, by wording: {sites_line(effect)}. Dropped: every "
        f"non-English site (2,323 people), whose instrument is not in English.\n\nPersona: sex "
        f'only, the .qsf\'s labels ("Prefer not to answer" left empty). Age, education and '
        f"ethnicity are not in the public data. The site's country is not mapped: it is where "
        f"the session ran, not something the person reported."
    )


def recipe(effect: str) -> dict[str, Any]:
    e = EFFECTS[effect]
    if effect == "tversky":
        scale: dict[str, Any] = {
            "min": 1,
            "max": 2,
            "min_label": e["choices"][0],
            "max_label": e["choices"][1],
        }
    else:
        scale = {"min": 0, "max": 6, "min_label": e["choices"][0], "max_label": e["choices"][-1]}
    condition: dict[str, Any] = {
        "source_vars": ["arm"],
        "factors": [e["factor"], "currency"],
        "considered_and_rejected": {
            "site": (
                "The ML2 site (the data's `source`). Not randomised; its only effect on the "
                "screen is the version's wording, carried by the `currency` factor."
            ),
            "country": (
                "The country the site was in (the data's `Country`): where the session ran, "
                "not a randomised factor and not a persona attribute anyone reported."
            ),
        },
    }
    if e["shared"]:
        condition["shared_context"] = e["shared"]
    condition["arms"] = arms(effect)
    return {
        "study_id": STUDY,
        "source": "osf",
        "experiment": effect,
        "title": e["title"],
        "data_file": data_file(effect),
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes(effect),
        "condition": condition,
        "outcomes": [{"var": "response", "task_num": 0, "question": e["question"], "scale": scale}],
        "response_recode": {c: c for c in e["codes"]},
        "missing_codes": [],
        "persona_map": {"sex": "sex"},
    }


def render(effect: str) -> str:
    return yaml.safe_dump(recipe(effect), sort_keys=False, allow_unicode=True, width=100)


def recipe_path(effect: str) -> Path:
    return RECIPES / f"{STUDY}_{effect}.yaml"


# ===========================================================================
# THE SECOND BATCH (17 Dec 2026): ten text recipes and four image recipes.
# Everything below is generic over both slates; the two effects above keep their
# own code, byte for byte, so their recipes and tests are untouched.
# ===========================================================================

DATA_S1 = RAW / "ML2_S1.csv"
QSF_US1 = RAW / "ML2 Slate 1 Qualtrics File.qsf"
N_SLATE1 = 7263
N_ENGLISH_S1 = 3812
GRAPHICS = RAW / "qualtrics_graphics"
IMAGE_RECIPES = RECIPES / "images"
GRAPHIC_URL = "https://ufl.qualtrics.com/CP/Graphic.php?IM="

# Slate 1's English data files -> the .qsf each ran (from the zip; asserted complete).
QSF_OF_S1 = {
    "ML2_Slate1_USEng_Inlab_execution_legal_DEPLOY_r.csv": (
        "ML2_Slate1_US-Eng_In-lab_execution_legal_DEPLOY_r.qsf"
    ),
    "ML2_Slate1_USEng_Inlab_execution_legal_DEPLOY__pencilpaper_r.csv": (
        "ML2_Slate1_US-Eng_In-lab_execution_legal_DEPLOY_-_pencilpaper_r.qsf"
    ),
    "ML2_Slate1_USEng_mTurk_JC_r.csv": "ML2_Slate1_US-Eng_mTurk_JC_r.qsf",
    "ML2_Slate1_USEng_execution_legal_DEPLOY__hawaiion_r.csv": (
        "ML2_Slate1_US-Eng_execution_legal_DEPLOY_-_hawaiion_r.qsf"
    ),
    "ML2_Slate1_CanadaEng_Inlab_execution_illegal_DEPLOY_r.csv": (
        "ML2_Slate1_Canada-Eng_In-lab_execution_illegal_DEPLOY_r.qsf"
    ),
    "ML2_Slate1_CanadaEng_Inlab_execution_illegal_DEPLOY__pencilpapercritcher_wilfredlaur_r.csv": (
        "ML2_Slate1_Canada-Eng_In-lab_execution_illegal_DEPLOY_-_pencilpapercritcher_wilfredlaur_r.qsf"
    ),
    "ML2_Slate1_Inlab_execution_illegal_DEPLOY__UK_r.csv": (
        "ML2_Slate1_In-lab_execution_illegal_DEPLOY_-_UK_r.qsf"
    ),
    "ML2_Slate1_New_ZealandEng_online_execution_illegal_DEPLOY__vuw_r.csv": (
        "ML2_Slate1_New_Zealand-Eng_online_execution_illegal_DEPLOY_-_vuw_r.qsf"
    ),
    "ML2_Slate1_EngSpain_Inlab_execution_illegal__navarra_r.csv": (
        "ML2_Slate1_Eng-Spain_In-lab_execution_illegal_-_navarra_r.qsf"
    ),
    "ML2_Slate1_IndiaEng_execution_legal_MTurk_r.csv": "ML2_Slate1_India-Eng_execution_legal_MTurk_r.qsf",
    "ML2_Slate1_South_Africa_Inlab_execution_illegal_DEPLOY_r.csv": (
        "ML2_Slate1_South_Africa_In-lab_execution_illegal_DEPLOY_r.qsf"
    ),
    "ML2_Slate1_UAEEng_Inlab_execution_legal_r.csv": "ML2_Slate1_UAE-Eng_In-lab_execution_legal_r.qsf",
}
STANDARD_QSF_S1 = "ML2_Slate1_US-Eng_In-lab_execution_legal_DEPLOY_r.qsf"
# The two Slate 1 versions that ran Critcher's task on paper: the screen only asked the
# participant to fetch the experimenter, and the paper's wording is not in the .qsf.
PENCIL_CRITCHER = {
    "ML2_Slate1_US-Eng_In-lab_execution_legal_DEPLOY_-_pencilpaper_r.qsf",
    "ML2_Slate1_Canada-Eng_In-lab_execution_illegal_DEPLOY_-_pencilpapercritcher_wilfredlaur_r.qsf",
}

SLATES: dict[int, dict[str, Any]] = {
    1: {"data": DATA_S1, "qsf_of": QSF_OF_S1, "standard": STANDARD_QSF_S1, "deposit": QSF_US1},
    2: {"data": DATA_S2, "qsf_of": QSF_OF, "standard": STANDARD_QSF, "deposit": QSF_US},
}
IDEOLOGY_CODES = (1, 2, 3, 4, 5, 6, 7)

# Our clause where Kay's outcome page piped in the goal the person had typed on its first
# page (${q://QID373/ChoiceTextEntryValue}); the public data does not hold what was typed
# (CONVENTIONS, "A per-respondent fill the deposit does not hold"). True for every row,
# including anyone who typed nothing, since it says only that the screen repeated it.
KAY_FILL = "(here the screen repeated the goal you had typed)"
# Ours: the joins in Kay's multi-page narration (CONVENTIONS, "Narrating what the
# respondent did"), and the clause Ross's choice rows use for the estimate page.
THEN_READ = "You then read:"
ENUM = '1 means "{0}"; 2 means "{1}".'
FIELD = "Report only your answer for this statement."

_TYPO2 = {"\xa0": " ", "’": "'", "‘": "'", "“": '"', "”": '"', "\u200b": "", "\ufeff": ""}


def _table(m: re.Match[str]) -> str:
    """A one-row table is layout (a picture beside its text): its cells become lines. A
    table of several rows is data (Bauer's chart): one line per row, cells joined by |."""
    rows = re.findall(r"(?is)<tr\b.*?</tr>", m.group(0))
    cells = [re.findall(r"(?is)<t[hd]\b[^>]*>(.*?)</t[hd]>", tr) for tr in rows]
    if len(rows) == 1:
        return "<br>" + "<br>".join(cells[0]) + "<br>"
    lines = [" | ".join(text_of(c).replace("\n", " ") for c in row) for row in cells]
    return "<br>" + "<br>".join(lines) + "<br>"


def text_of(h: str) -> str:
    """Visible words of a .qsf HTML fragment, one line per block. Inline tags vanish with
    no space (Navarra's "&euro;<u>4</u>0" is "€40"), block tags and <br> break lines, a
    picture is the marker <image> on its own line. Typography normalised; no words added."""
    h = re.sub(r"[\r\n\t]+", " ", h)
    h = re.sub(r"(?is)<table\b.*?</table>", _table, h)
    h = re.sub(r"(?i)<img\b[^>]*>", "<br>[[IMAGE]]<br>", h)
    h = re.sub(r"(?i)<br\s*/?>", "\n", h)
    h = re.sub(r"(?i)</?(?:p|div|tr|li|ul|ol|h\d)\b[^>]*>", "\n", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = html.unescape(h)
    for a, b in _TYPO2.items():
        h = h.replace(a, b)
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in h.split("\n")]
    return "\n".join(ln for ln in lines if ln).replace("[[IMAGE]]", "<image>")


def extract_qsfs_s1() -> None:
    with zipfile.ZipFile(QSF_ZIP) as z:
        for name in QSF_OF_S1.values():
            if not (QSF_DIR / name).exists():
                z.extract(name, QSF_DIR)


@cache
def payloads(qsf: str) -> dict[str, dict[str, Any]]:
    """Export tag -> question payload, every question of one version (tags unique)."""
    extract_qsfs()
    extract_qsfs_s1()
    survey = json.loads((QSF_DIR / qsf).read_text())
    out: dict[str, dict[str, Any]] = {}
    for el in survey["SurveyElements"]:
        if el.get("Element") == "SQ":
            p = el["Payload"]
            tag = p.get("DataExportTag")
            # A tag used twice (some versions repeat an unrelated one) is unreadable:
            # any lookup of it fails rather than picking one.
            out[tag] = {"_twice": True} if tag in out else p
    return out


def payload(qsf: str, tag: str) -> dict[str, Any]:
    p = payloads(qsf)[tag]
    assert "_twice" not in p, (qsf, tag)
    return p


def screen(qsf: str, tag: str) -> str:
    return text_of(payload(qsf, tag)["QuestionText"])


def graphics_of(qsf: str, tag: str) -> list[str]:
    """The Qualtrics graphics a question shows: <img> in its text, then its Graphics."""
    p = payloads(qsf).get(tag, {})
    if "QuestionText" not in p:
        return []
    ids = re.findall(r"IM=(IM_\w+)", p["QuestionText"])
    if p.get("Graphics"):
        ids.append(p["Graphics"])
    return ids


def options(qsf: str, tag: str, key: str = "Choices") -> list[tuple[int, str]]:
    """(recorded code, label) in screen order; RecodeValues where present, else the id."""
    p = payload(qsf, tag)
    recode = p.get("RecodeValues") or {}
    order = [str(k) for k in (p.get("ChoiceOrder") or p[key])] if key == "Choices" else list(p[key])
    return [
        (int(recode.get(k, k)), text_of(p[key][k]["Display"]).replace("\n", " ")) for k in order
    ]


def bare(label: str) -> str:
    """An end label without its printed number: 'Not at all 1', '1 - Not at all likely'."""
    label = re.sub(r"^\d+\s*[-–]\s*", "", label)
    return re.sub(r"\s*\d+$", "", label).strip()


def labelled(opts: list[tuple[int, str]], lo: int, hi: int, mid: bool = False) -> dict[str, Any]:
    codes = [c for c, _ in opts]
    assert codes == list(range(lo, hi + 1)), codes
    scale: dict[str, Any] = {
        "min": lo,
        "max": hi,
        "min_label": bare(opts[0][1]),
        "max_label": bare(opts[-1][1]),
    }
    if mid:
        scale["mid_label"] = bare(opts[(hi - lo) // 2][1])
    assert all(scale[k] for k in ("min_label", "max_label")), opts
    return scale


def nominal_question(question: str, opts: list[tuple[int, str]]) -> tuple[str, dict[str, Any]]:
    assert [c for c, _ in opts] == [1, 2], opts
    return f"{question} {ENUM.format(opts[0][1], opts[1][1])}", {
        "min": 1,
        "max": 2,
        "nominal": True,
    }


PERCENT = {"min": 0, "max": 100}


def split_last(text: str) -> tuple[str, str]:
    body, last = text.rsplit("\n", 1)
    return body, last


def item(question: str, scale: dict[str, Any], condition: str | None = None) -> dict[str, Any]:
    return {"question": question, "scale": scale, "condition": condition}


# --- one function per effect: version -> {level: what that arm's screens showed} ---------


def view_rottenstreich(qsf: str) -> dict[str, dict[str, Any]]:
    out = {}
    for level, tag in (("certain", "rott1.1"), ("lottery", "rott2.1")):
        body, q = split_last(screen(qsf, tag))
        suffix = " (select one option below)"
        assert q.endswith(suffix), (qsf, q)
        question, scale = nominal_question(q[: -len(suffix)], options(qsf, tag))
        out[level] = {"text": body, "items": {0: item(question, scale)}}
    return out


def view_bauer(qsf: str) -> dict[str, dict[str, Any]]:
    out = {}
    items = {}
    for t, tag in enumerate(["baudv.2", "baudv.3", "baudv.4", "baudv.5", "baudv.6"]):
        q = screen(qsf, tag)
        assert q.startswith(f"{t + 1}) "), q  # the page's own numbering, dropped
        items[t] = item(q[3:], labelled(options(qsf, tag), 1, 7))
    for level, tag in (("consumer", "bau1.1"), ("individual", "bau2.1")):
        text = f"{screen(qsf, tag)}\n\n{screen(qsf, 'baudv.1')}"
        out[level] = {"text": text, "items": items}
    return out


def view_hauser(qsf: str) -> dict[str, dict[str, Any]]:
    out = {}
    for level, tag in (("switch", "haus1.1"), ("footbridge", "haus2.1")):
        body, q = split_last(screen(qsf, tag))
        opts = options(qsf, tag)
        assert [lab for _, lab in opts] == ["Yes", "No"], opts
        out[level] = {"text": body, "items": {0: item(q, labelled(opts, 1, 2))}}
    return out


def view_kay(qsf: str) -> dict[str, dict[str, Any]]:
    out = {}
    for level, k in (("orderly", "kay1"), ("random", "kay2")):
        goal = screen(qsf, f"{k}.1")
        stars = screen(qsf, f"{k}.2").replace("<image>\n", "")
        stars += "\n" + "\n".join(lab for _, lab in options(qsf, f"{k}.2"))
        tree = screen(qsf, f"{k}.3").replace("<image>\n", "")
        lines = screen(qsf, f"{k}.4").split("\n")
        pipe = f"${{q://{payload(qsf, f'{k}.1')['QuestionID']}/ChoiceTextEntryValue}}"
        assert len(lines) == 4 and lines[1] == pipe, lines
        page = "\n".join([lines[0], KAY_FILL, lines[2]])
        text = f"{goal}\n\n{THEN_READ}\n{stars}\n\n{THEN_READ}\n{tree}\n\n{page}"
        assert "<image>" not in text
        items = {
            0: item(lines[3], labelled(options(qsf, f"{k}.4"), 1, 7)),
            1: item(screen(qsf, f"{k}.5"), labelled(options(qsf, f"{k}.5"), 1, 7)),
            2: item(screen(qsf, f"{k}.6"), labelled(options(qsf, f"{k}.6"), 1, 7)),
        }
        out[level] = {"text": text, "items": items}
    return out


def _ross(qsf: str, s: str) -> dict[str, dict[str, Any]]:
    scen = screen(qsf, f"ross.{s}.1")
    fields = [lab for _, lab in options(qsf, f"ross.{s}.1")]
    assert len(fields) == 2
    asked = f'{scen}\n\nYou were asked: "{fields[0]}" and "{fields[1]}"'
    question, scale = nominal_question(screen(qsf, f"ross.{s}.2"), options(qsf, f"ross.{s}.2"))
    return {
        "": {
            "text": asked,
            "items": {0: item(fields[0], PERCENT, condition=scen), 1: item(question, scale)},
        }
    }


def view_ross_supermarket(qsf: str) -> dict[str, dict[str, Any]]:
    return _ross(qsf, "s1")


def view_ross_speeding(qsf: str) -> dict[str, dict[str, Any]]:
    return _ross(qsf, "s2")


def view_risen(qsf: str) -> dict[str, dict[str, Any]]:
    out = {}
    for level, k in (("not_done", "rise1"), ("done", "rise2")):
        text = f"{screen(qsf, f'{k}.1')}\n{screen(qsf, f'{k}.2')}"
        q = screen(qsf, f"{k}.3")
        out[level] = {"text": text, "items": {0: item(q, labelled(options(qsf, f"{k}.3"), 1, 10))}}
    return out


def view_schwarz(qsf: str) -> dict[str, dict[str, Any]]:
    out = {}
    # level -> (tag of the life item, tag of the relationship item, which came first)
    for level, life, rel, first in (
        ("life_first", "schw1.1", "schw1.2", 0),
        ("relationship_first", "schw2.2", "schw2.1", 1),
    ):
        qs = {0: screen(qsf, life), 1: screen(qsf, rel)}
        assert "life-as-a-whole" in qs[0] and "relationship" in qs[1], qs
        a, b = qs[first], qs[1 - first]
        both = f'You were asked: "{a}"\nYou were then asked: "{b}"'
        items = {
            t: item(
                qs[t],
                labelled(options(qsf, tag), 1, 11),
                condition=f'You were asked: "{a}"' if t == first else None,
            )
            for t, tag in ((0, life), (1, rel))
        }
        out[level] = {"text": both, "items": items}
    return out


def view_shafir(qsf: str) -> dict[str, dict[str, Any]]:
    body_a, q_a = split_last(screen(qsf, "shaf1.1"))
    body_d, q_d = split_last(screen(qsf, "shaf2.1"))
    assert body_a == body_d, qsf
    qa, sa = nominal_question(q_a, options(qsf, "shaf1.1"))
    qd, sd = nominal_question(q_d, options(qsf, "shaf2.1"))
    return {"": {"text": body_a, "items": {0: item(qa, sa), 1: item(qd, sd)}}}


def view_knobe(qsf: str) -> dict[str, dict[str, Any]]:
    out = {}
    for level, k in (("help", "knob1"), ("harm", "knob2")):
        text = f"{screen(qsf, f'{k}.1')}\n{screen(qsf, f'{k}.2')}"
        items = {
            0: item(screen(qsf, f"{k}.3"), labelled(options(qsf, f"{k}.3"), 1, 7, mid=True)),
            1: item(screen(qsf, f"{k}.4"), labelled(options(qsf, f"{k}.4"), 1, 7)),
        }
        out[level] = {"text": text, "items": items}
    return out


def view_giessner(qsf: str) -> dict[str, dict[str, Any]]:
    stem = screen(qsf, "geis.dv")
    statements = [lab for _, lab in options(qsf, "geis.dv")]
    answers = options(qsf, "geis.dv", key="Answers")
    scale = labelled(answers, 1, 7)
    items = {}
    for t, st in enumerate(statements):
        assert st.startswith(f"{t + 1}. "), st  # the matrix's own numbering, dropped
        items[t] = item(f"{stem}\n{st[3:]}\n{FIELD}", scale)
    out = {}
    for level, tag in (("long", "geis1.1"), ("short", "geis2.1")):
        (graphic,) = graphics_of(qsf, tag)
        text = f"{screen(qsf, 'geis.int')}\n\n{screen(qsf, tag)}\n<image>"
        out[level] = {"text": text, "images": [graphic], "items": items}
    return out


def view_gray(qsf: str) -> dict[str, dict[str, Any]]:
    out = {}
    for level, k in (("adult_harms_child", "gray1"), ("child_harms_adult", "gray2")):
        (graphic,) = graphics_of(qsf, f"{k}.1")
        items = {
            t: item(screen(qsf, f"{k}.{t + 2}"), labelled(options(qsf, f"{k}.{t + 2}"), 1, 7, True))
            for t in range(3)
        }
        out[level] = {"text": screen(qsf, f"{k}.1"), "images": [graphic], "items": items}
    return out


def view_critcher(qsf: str) -> dict[str, dict[str, Any]]:
    out = {}
    for level, tag in (("p97", "crit1.1"), ("p17", "crit2.1")):
        body, q = split_last(screen(qsf, tag))
        (graphic,) = graphics_of(qsf, tag)
        assert body.count("<image>") == 1, body
        out[level] = {"text": body, "images": [graphic], "items": {0: item(q, PERCENT)}}
    return out


def view_hauser_diagram(qsf: str) -> dict[str, dict[str, Any]]:
    out = {}
    for level, tag in (("man_is_the_object", "haus3.1"), ("man_before_the_object", "haus4.1")):
        body, q = split_last(screen(qsf, tag))
        (graphic,) = graphics_of(qsf, tag)
        assert body.endswith("\n<image>"), body
        opts = options(qsf, tag)
        assert [lab for _, lab in opts] == ["Yes", "No"], opts
        out[level] = {
            "text": body,
            "images": [graphic],
            "items": {0: item(q, labelled(opts, 1, 2))},
        }
    return out


INSTRUCT_1 = "Please read the following information carefully. Then, answer the question below."
INSTRUCT_N = "Please read the following information carefully. Then, answer the questions below."
INSTRUCT_D = (
    "Please read the following information carefully, using the diagram as a resource. "
    "Then, answer the question below."
)

# Every judgement per effect. `assign`: level -> the columns whose being filled says the
# person met that arm (a display marker where the deposit has one, else the answers);
# `answers`: level -> {task: column}; `kind`: task -> "code" or "percent".
NEW: dict[str, dict[str, Any]] = {
    "rottenstreich": {
        "slate": 1,
        "view": view_rottenstreich,
        "factor": "outcome",
        "names": {"€": "euros", "rupees": "rupees", "R 550": "rand", "AED": "dirhams"},
        "assign": {"certain": ["rott1.1"], "lottery": ["rott2.1"]},
        "answers": {"certain": {0: "rott1.1"}, "lottery": {0: "rott2.1"}},
        "kind": {0: "code"},
        "shared": "",
        "keytable": ["Rottenstreich.1"],
        "kinds": ("version", "social"),
        "title": (
            "Meet and kiss your favourite film star or receive cash, as a sure thing or as a "
            "1% lottery: which do you prefer? (Many Labs 2, Rottenstreich & Hsee 2001)"
        ),
    },
    "bauer": {
        "slate": 1,
        "view": view_bauer,
        "factor": "label",
        "names": {"Purchaser": "uae_purchasers", "litres": "litres"},
        "assign": {"consumer": ["bau1.1"], "individual": ["bau2.1"]},
        "answers": {
            lv: {t: f"baudv.{t + 2}" for t in range(5)} for lv in ("consumer", "individual")
        },
        "kind": dict.fromkeys(range(5), "code"),
        "shared": "",
        "keytable": ["Bauer.1", "Bauer.2", "Bauer.3", "Bauer.4", "Bauer.5"],
        "kinds": ("context", "social"),
        "title": (
            "A shared water supply in a drought, you and three others called 'consumers' or "
            "'individuals': responsibility, obligation, trust and partnership (Many Labs 2, "
            "Bauer et al. 2012)"
        ),
    },
    "hauser": {
        "slate": 1,
        "view": view_hauser,
        "factor": "dilemma",
        "assign": {"switch": ["haus1.1"], "footbridge": ["haus2.1"]},
        "answers": {"switch": {0: "haus1.1"}, "footbridge": {0: "haus2.1"}},
        "kind": {0: "code"},
        "shared": INSTRUCT_1,
        "keytable": ["Hauser.1"],
        "kinds": ("story", "social"),
        "title": (
            "Trolley dilemmas: turn a runaway train onto a side track or shove a man off a "
            "footbridge; is it morally permissible? (Many Labs 2, Hauser et al. 2007)"
        ),
    },
    "kay": {
        "slate": 1,
        "view": view_kay,
        "factor": "nature",
        "assign": {
            "orderly": ["kay1.4", "kay1.5", "kay1.6"],
            "random": ["kay2.4", "kay2.5", "kay2.6"],
        },
        "answers": {
            "orderly": {0: "kay1.4", 1: "kay1.5", 2: "kay1.6"},
            "random": {0: "kay2.4", 1: "kay2.5", 2: "kay2.6"},
        },
        "kind": dict.fromkeys(range(3), "code"),
        "shared": "",
        "keytable": ["Kay.1"],
        "kinds": ("context", "social"),
        "title": (
            "A passage on nature as orderly or random, then how much you want to work towards "
            "your own long-term goal (Many Labs 2, Kay et al. 2014)"
        ),
    },
    "ross_supermarket": {
        "slate": 1,
        "view": view_ross_supermarket,
        "factor": "",
        "assign": {"": ["ross.s1.1_1_TEXT", "ross.s1.2"]},
        "answers": {"": {0: "ross.s1.1_1_TEXT", 1: "ross.s1.2"}},
        "kind": {0: "percent", 1: "code"},
        "shared": "",
        "keytable": ["Ross.1"],
        "kinds": ("baseline", "social"),
        "title": (
            "Filmed praising your supermarket and asked to sign a release for a TV advert: "
            "what share of your peers would sign, and would you? (Many Labs 2, Ross et al. "
            "1977)"
        ),
    },
    "ross_speeding": {
        "slate": 2,
        "view": view_ross_speeding,
        "factor": "",
        "assign": {"": ["ross.s2.1_1_TEXT", "ross.s2.2"]},
        "answers": {"": {0: "ross.s2.1_1_TEXT", 1: "ross.s2.2"}},
        "kind": {0: "percent", 1: "code"},
        "shared": "",
        "keytable": ["Ross.2"],
        "kinds": ("baseline", "social"),
        "title": (
            "A speeding fine with an inaccurate summons: what share of your peers would pay "
            "by mail rather than contest it in court, and would you? (Many Labs 2, Ross et "
            "al. 1977)"
        ),
    },
    "risen": {
        "slate": 2,
        "view": view_risen,
        "factor": "reading",
        "assign": {"not_done": ["rise1.1"], "done": ["rise2.1"]},
        "answers": {"not_done": {0: "rise1.3"}, "done": {0: "rise2.3"}},
        "kind": {0: "code"},
        "shared": INSTRUCT_1,
        "keytable": ["Risen.3", "Risen.1"],
        "kinds": ("story", "social"),
        "title": (
            "In a large lecture the professor will pick someone to answer on the reading, "
            "which you have or have not done: how likely is he to call on you? (Many Labs 2, "
            "Risen & Gilovich 2008)"
        ),
    },
    "schwarz": {
        "slate": 2,
        "view": view_schwarz,
        "factor": "order",
        "assign": {
            "life_first": ["schw1.1", "schw1.2"],
            "relationship_first": ["schw2.1", "schw2.2"],
        },
        "answers": {
            "life_first": {0: "schw1.1", 1: "schw1.2"},
            "relationship_first": {0: "schw2.2", 1: "schw2.1"},
        },
        "kind": {0: "code", 1: "code"},
        "shared": "",
        "keytable": ["Schwarz.1a", "Schwarz.1b", "Schwarz.1c"],
        "kinds": ("context", "social"),
        "title": (
            "Satisfaction with life as a whole asked before or after satisfaction with your "
            "relationship (Many Labs 2, Schwarz et al. 1991)"
        ),
    },
    "shafir": {
        "slate": 2,
        "view": view_shafir,
        "factor": "",
        "assign": {"": ["shaf1.1", "shaf2.1"]},
        "answers": {"": {0: "shaf1.1", 1: "shaf2.1"}},
        "kind": {0: "code", 1: "code"},
        "shared": "",
        "keytable": ["Shafir.1"],
        "kinds": ("version", "social"),
        "title": (
            "On the jury of a sole-custody case between an average parent and one with "
            "extremes: which parent to award custody to, or which to deny it to (Many Labs 2, "
            "Shafir 1993)"
        ),
    },
    "knobe": {
        "slate": 2,
        "view": view_knobe,
        "factor": "side_effect",
        "assign": {"help": ["knob1.1"], "harm": ["knob2.1"]},
        "answers": {"help": {0: "knob1.3", 1: "knob1.4"}, "harm": {0: "knob2.3", 1: "knob2.4"}},
        "kind": {0: "code", 1: "code"},
        "shared": INSTRUCT_N,
        "keytable": ["Knobe.1", "Knobe.2"],
        "kinds": ("story", "social"),
        "title": (
            "A chairman approves a profitable programme that will help or harm the "
            "environment, saying he does not care about that: did he act intentionally, and "
            "how much praise or blame? (Many Labs 2, Knobe 2003)"
        ),
    },
    "giessner": {
        "slate": 2,
        "image": "IMG122",
        "view": view_giessner,
        "factor": "line",
        "assign": {"long": ["geis1.1"], "short": ["geis2.1"]},
        "answers": {lv: {t: f"geis.dv_{t + 1}" for t in range(5)} for lv in ("long", "short")},
        "kind": dict.fromkeys(range(5), "code"),
        "shared": "",
        "keytable": ["Giessner.1"],
        "kinds": ("version", "social"),
        "title": (
            "An organisation chart with a long or a short line from Manager A down to the "
            "staff: how dominant and powerful is the manager? (Many Labs 2, Giessner & "
            "Schubert 2007)"
        ),
    },
    "gray": {
        "slate": 2,
        "image": "IMG208",
        "view": view_gray,
        "factor": "who_harms",
        "assign": {"adult_harms_child": ["gray1.1"], "child_harms_adult": ["gray2.1"]},
        "answers": {
            "adult_harms_child": {0: "gray1.2", 1: "gray1.3", 2: "gray1.4"},
            "child_harms_adult": {0: "gray2.2", 1: "gray2.3", 2: "gray2.4"},
        },
        "kind": dict.fromkeys(range(3), "code"),
        "shared": "",
        "keytable": ["Gray.1", "Gray.2", "Gray.3"],
        "kinds": ("story", "social"),
        "title": (
            "Sam pushes a tray of glasses off a table and a shard cuts Roger's leg; the photos "
            "show Sam as a man and Roger as a small boy, or the reverse: responsibility, "
            "intention and pain (Many Labs 2, Gray & Wegner 2009)"
        ),
    },
    "critcher": {
        "slate": 1,
        "image": "IMG209",
        "view": view_critcher,
        "factor": "model_number",
        "names": {
            "Western Europe, as opposed to the United States": "europe_vs_us",
            "Asia, as opposed to the United States": "asia_vs_us",
            "Asia, as opposed to Western Europe": "asia_vs_europe",
        },
        "assign": {"p97": ["crit1.1"], "p17": ["crit2.1"]},
        "answers": {"p97": {0: "crit1.1"}, "p17": {0: "crit2.1"}},
        "kind": {0: "percent"},
        "shared": "",
        "keytable": ["Critcher.1"],
        "kinds": ("context", "consumer"),
        "title": (
            "A new smartphone called the Sony Ericsson P97 or P17: what share of its first "
            "sales will be in one market rather than another? (Many Labs 2, Critcher & "
            "Gilovich 2008)"
        ),
    },
    "hauser_diagram": {
        "slate": 2,
        "image": "IMG210",
        "view": view_hauser_diagram,
        "factor": "dilemma",
        "assign": {"man_is_the_object": ["haus3.1"], "man_before_the_object": ["haus4.1"]},
        "answers": {"man_is_the_object": {0: "haus3.1"}, "man_before_the_object": {0: "haus4.1"}},
        "kind": {0: "code"},
        "shared": INSTRUCT_D,
        "keytable": ["Hauser.4"],
        "kinds": ("story", "social"),
        "title": (
            "Trolley dilemma with a track diagram: throw a switch that sends the train into a "
            "man who is the heavy object, or a man standing in front of it (Many Labs 2, "
            "Hauser et al. 2007)"
        ),
    },
}


def versions(effect: str) -> list[str]:
    """The English versions whose screens this effect reads (Critcher: not the paper ones)."""
    s = SLATES[NEW[effect]["slate"]]
    out = sorted(set(s["qsf_of"].values()))
    if effect == "critcher":
        out = [q for q in out if q not in PENCIL_CRITCHER]
    return out


@cache
def read_slate(slate: int) -> pd.DataFrame:
    """Every person at an English-language site, all columns as recorded (strings)."""
    s = SLATES[slate]
    df = pd.read_csv(s["data"], dtype=str)
    assert len(df) == (N_SLATE1 if slate == 1 else N_SLATE2) and df["ResponseID"].is_unique
    en = df[df["Language"] == "English"].copy()
    assert len(en) == (N_ENGLISH_S1 if slate == 1 else N_ENGLISH)
    assert set(en[".id"]) == set(s["qsf_of"]), sorted(set(en[".id"]) ^ set(s["qsf_of"]))
    assert not set(df.loc[df["Language"] != "English", ".id"]) & set(s["qsf_of"])
    return en


def countries(slate: int, qsf: str) -> list[str]:
    en = read_slate(slate)
    files = [f for f, q in SLATES[slate]["qsf_of"].items() if q == qsf]
    return sorted(set(en.loc[en[".id"].isin(files), "Country"]))


@cache
def new_views(effect: str) -> dict[str, dict[str, dict[str, Any]]]:
    """version -> level -> view, for every version this effect reads."""
    return {qsf: NEW[effect]["view"](qsf) for qsf in versions(effect)}


@cache
def new_wordings(effect: str) -> dict[str, list[str]]:
    """wording name -> the versions whose screens are identical for this effect. The group
    holding the standard version is "standard"; any other is named by the countries of the
    sites that ran it. Versions grouped together render identically, and no two groups
    do (asserted by construction: the key is the rendered content)."""
    e = NEW[effect]
    slate = e["slate"]
    groups: dict[str, list[str]] = {}
    for qsf, view in new_views(effect).items():
        groups.setdefault(json.dumps(view, sort_keys=True), []).append(qsf)
    named: dict[str, list[str]] = {}
    for qsfs in groups.values():
        blob = json.dumps(new_views(effect)[qsfs[0]], ensure_ascii=False)
        hints = [n for mark, n in e.get("names", {}).items() if mark in blob]
        if SLATES[slate]["standard"] in qsfs:
            name = "standard"
        elif hints:
            (name,) = hints
        else:
            cs = sorted({c for q in qsfs for c in countries(slate, q)})
            name = "_".join(c.lower().replace(" ", "_") for c in cs)
            if name == "united_arab_emirates":
                name = "uae"
        assert name not in named, (effect, name)
        named[name] = sorted(qsfs)
    order = sorted(named, key=lambda n: (n != "standard", n))
    return {n: named[n] for n in order}


def wording_of(effect: str, qsf: str) -> str:
    (name,) = [n for n, qs in new_wordings(effect).items() if qsf in qs]
    return name


def levels(effect: str) -> list[str]:
    return list(NEW[effect]["assign"])


@cache
def arm_table(effect: str) -> dict[tuple[str, str], tuple[int, str]]:
    """(wording, level) -> (our arm code, the wording that names the arm). Two wordings
    whose screens agree for a level share that level's arm (the UAE's Risen rewords only
    the "done" scenario), so `version` names the first wording, in order, that showed it."""
    out: dict[tuple[str, str], tuple[int, str]] = {}
    seen: dict[tuple[str, str], tuple[int, str]] = {}
    for level in levels(effect):
        for w, qsfs in built_new_wordings(effect).items():
            key = (level, json.dumps(new_views(effect)[qsfs[0]][level], sort_keys=True))
            if key not in seen:
                seen[key] = (len(seen) + 1, w)
            out[(w, level)] = seen[key]
    return out


def new_arm_code(effect: str, wording: str, level: str) -> int:
    return arm_table(effect)[(wording, level)][0]


def parse_percent(raw: str) -> tuple[int | None, str]:
    """A typed percentage, kept only as a whole number in digits from 0 to 100."""
    s = raw.strip()
    if re.fullmatch(r"\d+", s):
        v = int(s)
        return (v, "") if v <= 100 else (None, "over 100")
    if re.fullmatch(r"\d*\.\d+", s):
        return None, "decimal"
    return None, "not a number"


def persona_of(slate: int, qsf: str, r: pd.Series) -> dict[str, str]:
    if slate == 2:
        sex = r["sex"]
        assert pd.isna(sex) or int(float(sex)) in (1, 2, 3, 4)
        return {"sex": SEX.get(int(float(sex)), "") if pd.notna(sex) else ""}
    pol = r["politics"]
    if pd.isna(pol):
        return {"ideology": ""}
    labels = dict(options(qsf, "politics"))
    assert tuple(labels) == IDEOLOGY_CODES, (qsf, labels)
    return {"ideology": labels[int(float(pol))]}


@cache
def _prep(effect: str) -> tuple[pd.DataFrame, tuple[tuple[str, int], ...]]:
    e = NEW[effect]
    slate = e["slate"]
    en = read_slate(slate)
    qsf_of = SLATES[slate]["qsf_of"]
    if effect == "critcher":
        pencil = en[".id"].map(qsf_of).isin(PENCIL_CRITCHER)
        en = en[~pencil]
    out = []
    dropped: Counter[str] = Counter()
    for _, r in en.iterrows():
        met = [lv for lv, cols in e["assign"].items() if r[cols].notna().any()]
        assert len(met) <= 1, (r["ResponseID"], met)
        if not met:
            continue
        (level,) = met
        qsf = qsf_of[r[".id"]]
        wording = wording_of(effect, qsf)
        view = new_views(effect)[qsf][level]
        row: dict[str, Any] = {"pid": r["ResponseID"]}
        answered = False
        for t, col in e["answers"][level].items():
            raw = r[col]
            val: int | None = None
            if pd.notna(raw):
                if e["kind"][t] == "percent":
                    val, why = parse_percent(raw)
                    if why:
                        dropped[f"task {t}: {why}"] += 1
                else:
                    f = float(raw)
                    sc = view["items"][t]["scale"]
                    assert f.is_integer() and sc["min"] <= f <= sc["max"], (r["ResponseID"], raw)
                    val = int(f)
            row[f"r{t}"] = val
            answered |= val is not None
        if not answered:
            dropped["no kept answer"] += 1
            continue
        row.update(persona_of(slate, qsf, r))
        row.update(
            {
                "site": r["source"],
                "country": r["Country"],
                "version": qsf,
                "wording": wording,
                "level": level,
            }
        )
        out.append(row)
    coded = pd.DataFrame(out)
    assert coded["pid"].is_unique
    for t in NEW[effect]["kind"]:
        coded[f"r{t}"] = coded[f"r{t}"].astype("Int64")
    pairs = zip(coded["wording"], coded["level"], strict=True)
    coded.insert(1, "arm", [new_arm_code(effect, w, lv) for w, lv in pairs])
    return coded, tuple(sorted(dropped.items()))


def new_prep(effect: str) -> tuple[pd.DataFrame, Counter[str]]:
    coded, dropped = _prep(effect)
    return coded.copy(), Counter(dict(dropped))


@cache
def built_new_wordings(effect: str) -> dict[str, list[str]]:
    """The wordings anyone at an English site answered under (others get no arm)."""
    e = NEW[effect]
    slate = e["slate"]
    en = read_slate(slate)
    qsf_of = SLATES[slate]["qsf_of"]
    cols = [c for cs in e["assign"].values() for c in cs]
    keep = {}
    for name, qsfs in new_wordings(effect).items():
        files = [f for f, q in qsf_of.items() if q in qsfs]
        if en.loc[en[".id"].isin(files), cols].notna().any(axis=None):
            keep[name] = qsfs
    return keep


def new_data_file(effect: str) -> str:
    return data_file(effect)


def new_recipe_path(effect: str) -> Path:
    folder = IMAGE_RECIPES if "image" in NEW[effect] else RECIPES
    return folder / f"{STUDY}_{effect}.yaml"


def _strip_shared(effect: str, text: str) -> str:
    shared = NEW[effect]["shared"]
    if not shared:
        return text
    assert text.startswith(shared + "\n"), (effect, text[:200])
    return text[len(shared) + 1 :]


def new_arms(effect: str) -> list[dict[str, Any]]:
    e = NEW[effect]
    ws = built_new_wordings(effect)
    base = new_views(effect)[SLATES[e["slate"]]["standard"]][levels(effect)[0]]
    out = []
    arms = sorted({v: k for k, v in arm_table(effect).items()}.items())
    for (code, w), (_, level) in arms:
        view = new_views(effect)[ws[w][0]][level]
        factors = {}
        if e["factor"]:
            factors[e["factor"]] = level
        if len(ws) > 1:
            factors["version"] = w
        arm: dict[str, Any] = {
            "raw_values": {"arm": code},
            "condition_num": code - 1,
            "factors": factors,
            "text": _strip_shared(effect, view["text"]),
        }
        if view.get("images"):
            arm["images"] = [image_id(g) for g in view["images"]]
        items: dict[int, dict[str, Any]] = {}
        for t, it in view["items"].items():
            b = base["items"][t]
            over: dict[str, Any] = {}
            if it["question"] != b["question"]:
                over["outcome_question"] = it["question"]
            if it["condition"] is not None:
                over["condition_text"] = _strip_shared(effect, it["condition"])
            if it["scale"] != b["scale"]:
                over["scale"] = it["scale"]
            if over:
                items[t] = over
        if items:
            arm["items"] = items
        out.append(arm)
    return out


def new_recode(effect: str) -> dict[int, int]:
    lo, hi = 100, 0
    for view in (v for vs in new_views(effect).values() for v in vs.values()):
        for it in view["items"].values():
            lo, hi = min(lo, it["scale"]["min"]), max(hi, it["scale"]["max"])
    return {c: c for c in range(lo, hi + 1)}


def new_sites_line(effect: str) -> str:
    e = NEW[effect]
    slate = e["slate"]
    en = read_slate(slate)
    parts = []
    for w, qsfs in built_new_wordings(effect).items():
        files = [f for f, q in SLATES[slate]["qsf_of"].items() if q in qsfs]
        parts.append(f"{w}: {', '.join(sorted(set(en.loc[en['.id'].isin(files), 'source'])))}")
    return "; ".join(parts)


SLATE_LINE = {
    1: (
        "Slate 1 (2014-2015; each person took about 13 effects in a random order). {n:,} "
        "people at the English-language sites answered this one (3,812 of 7,263 Slate 1 "
        "participants were at English-language sites)."
    ),
    2: (
        "Slate 2 (2014-2015; each person took about 13 effects in a random order). {n:,} "
        "people at the English-language sites answered this one (5,719 of 8,042 Slate 2 "
        "participants were at English-language sites)."
    ),
}
PERSONA_LINE = {
    1: (
        'Persona: political ideology only ("Please rate your political ideology on the '
        "following scale.\"), each version's own seven labels (left-wing to right-wing; the "
        "UAE version's liberal to conservative). Slate 1's public data holds no sex, age or "
        "education; absent stays absent. The site's country is not mapped: it is where the "
        "session ran, not something the person reported."
    ),
    2: (
        'Persona: sex only, the .qsf\'s labels ("Prefer not to answer" left empty). Age, '
        "education and ethnicity are not in the public data. The site's country is not "
        "mapped: it is where the session ran, not something the person reported."
    ),
}

NEW_NOTES = {
    "rottenstreich": """\
Between people, the choice is a sure thing (rott1.1, the KeyTable's "Certain": meet and kiss
your favourite movie star, or receive $50 in cash) or a lottery (rott2.1, "Low": a 1% chance
of either). The scenario is the condition and the closing question the outcome, word-for-word;
"(select one option below)" after it is dropped as answer mechanics, and the enumeration of
the two options after the question is OURS (the ML1 convention for an unordered choice), the
options' own words from the .qsf. 1 = the film star, 2 = the cash, the .qsf's codes. The UAE
version says "meet and greet"; Navarra (Spain, English) offers EUR 40, India 3,000 rupees,
South Africa R 550, the UAE 200AED; the UK version (Winchester) kept $50.""",
    "bauer": """\
Between people, you and three others sharing a water supply in a drought are called
"consumers" (bau1.1) or "individuals" (bau2.1) throughout the scenario and its chart (the UAE
version says "purchasers" where the others say "consumers"). The scenario page, its usage
chart (one line per row, cells joined by "|", the chart's own words) and the next page's
"Please answer the questions below about the scenario you just read." are the condition; the
five questions on that page are five outcomes, 1 "Not at all" to 7 "Very much". Their printed
numbers ("1)" to "5)") are dropped (CONVENTIONS, "Sequence signposting"). Gallons in the US
versions, litres or liters elsewhere, the UK version (Winchester) in litres. The arm is read
from the display marker the deposit keeps for each scenario page (bau1.1/bau2.1 = 1).""",
    "hauser": """\
Between people, one dilemma: Denise, a passenger, can turn a runaway train onto a side track
where it kills one instead of five (haus1.1, the KeyTable's "SideEffect"), or Frank can shove a
large man off a footbridge to stop it (haus2.1, "GreaterGood"). "Please read the following
information carefully. Then, answer the question below." is the shared context, the scenario
the condition and the closing question the outcome; 1 Yes, 2 No. The same words in every
English version. Not built: the next page's "Have you read about or considered moral dilemmas
of this sort ... before?" (haus1.2/haus2.2), a question about the person, asked after the
answer; the KeyTable uses it to split Hauser.2/.3.""",
    "kay": """\
Between people, one paragraph differs: leaves grow in "orderly patterns" (kay1.3) or in a
"completely disordered way" (kay2.3). Each arm is a block of four pages, and the condition
narrates them in their fixed order: the first page asking the person to list a long-term goal
(word-for-word; what they typed is not in the public data), then the star passage and its
three comprehension questions, then the leaf passage and its question, then the outcome page's
opening. The joins "You then read:" are OURS (CONVENTIONS, "Narrating what the respondent
did"). The outcome page piped in the goal typed on page one; that fill is replaced by our
clause "(here the screen repeated the goal you had typed)". The two pictures on the passage
pages (stars, IM_diEsilZH8Rx0NTL; leaves, IM_bCVa3uQ1fxcytNj) are the same in both arms and
not carried. The three questions on the outcome page are three outcomes, 1-7 with the page's
end labels. The UAE version says "related to" where the others say "pertaining".""",
    "ross_supermarket": """\
No manipulation: everyone read the same scenario (filmed praising the supermarket, asked to
sign a release for a TV commercial). Two outcomes on two pages. The first page asked, under
the scenario, "What % of your peers do you estimate would sign the release?" and "What % would
refuse to sign it? (Total % should be 100%)", typed; the first is built (outcome 0, condition
the scenario), the second is not, since the screen asked the two to sum to 100 and the
KeyTable analyses only the first. The next page asked "Would you sign the release or refuse to
sign it?" (outcome 1); its condition is the scenario, then 'You were asked:' and the two
estimate questions, word-for-word, the frame ours. Typed answers are kept only as whole
numbers in digits from 0 to 100; anything else is dropped and counted (see the generator).
The enumeration after the choice question is ours.""",
    "ross_speeding": """\
No manipulation: everyone read the same scenario (a speeding ticket whose summons details are
wrong; pay the fine by mail or contest it in court). Two outcomes on two pages, as in the
supermarket version: the typed estimate of the share of peers who would pay by mail (outcome
0; the complementary "go to court" field is not built), then the person's own choice (outcome
1, condition the scenario plus 'You were asked:' and the two estimate questions, the frame
ours). Nine wordings: the US and UK versions say 38 miles per hour in a 25-mph zone and a $80
fine; the others localise the speed (kilometres) and the fine, and the UAE version is a
speed-camera text from the Ministry of the Interior with a 600aed fine. Typed answers kept only
as whole numbers from 0 to 100; the enumeration after the choice question is ours.""",
    "risen": """\
Between people, in a large lecture the professor will pick someone if nobody volunteers, and
you have not done the reading (rise1.2, the KeyTable's "Unprepared") or have done it but
prefer not to volunteer (rise2.2, "Prepared"). "Please read the following information
carefully. Then, answer the question below." is the shared context, the scenario the
condition, "How likely do you believe it is that the professor will call on you?" the
outcome, 1 "Not at all likely" to 10 "Extremely likely". The UAE version adds "you" ("but you
prefer not to volunteer"). The arm is read from the display marker of the instruction
(rise1.1/rise2.1 = 1).""",
    "schwarz": """\
Between people, the order of two questions on two pages: satisfaction with life as a whole
first and with one's relationship second (schw1.1, schw1.2; the KeyTable's "GlobalFirst"), or
the reverse (schw2.1, schw2.2; "SpecificFirst"). Both are outcomes, 1 "very dissatisfied" to
11 "very satisfied". Each row's condition is what had been asked by then (CONVENTIONS,
"Repeated measures within one block"; the n8azj form): 'You were asked: "<first question>"'
for the first, and that line plus 'You were then asked: "<second question>"' for the second.
The frames are ours, the questions word-for-word. The UAE version adds "(Leave this blank if
you do not wish to respond.)" to the relationship question.""",
    "shafir": """\
Between people, the question differs and nothing else: on the jury of a sole-custody case,
"To which parent would you award sole custody of the child?" (shaf1.1, "Award") or "Which
parent would you deny sole custody of the child?" (shaf2.1, "Deny"). Because the manipulation
is the question itself, the scenario (with each parent's list of attributes, one per line as
on screen) is the one condition and the two questions are two outcomes, each answered by half
the people; the KeyTable's test pools them (Parent B chosen for award, or denied). The
enumeration after each question is ours. The UAE version rewords the scenario ("In other
words, the parents got divorced ...").""",
    "knobe": """\
Between people, the new programme will help (knob1.2, the KeyTable's "Help"/"Praise") or harm
(knob2.2, "Harm"/"Blame") the environment, and the chairman says he does not care about that.
"Please read the following information carefully. Then, answer the questions below." is the
shared context and the vignette the condition. Two outcomes on the same page, each worded for
its arm: agreement that the chairman helped/harmed the environment intentionally (1
"Strongly disagree" to 7 "Strongly agree", every point labelled on screen, the middle "Neither
agree nor disagree"), and how much praise/blame he deserves (1 "No praise"/"No blame" to 7 "A
lot of ..."). The UAE version ends "And as it happened" where the others say "Sure enough".""",
    "giessner": """\
Between people, the organisation chart shows Manager A joined to five boxes below by a long
vertical line (geis1.1, Qualtrics graphic IM_9vur6yCqGAOMEkt) or a short one (geis2.1,
IM_ehQ4kZevQlKbwdD); the same photograph of the manager in both. The condition is the
introduction page ("In this next part you will be asked to evaluate the manager ...") and the
chart page's sentence (the company's salary and size), then the chart. The next page is a
matrix of five statements rated 1 "totally disagree" to 7 "totally agree"; each statement is an
outcome, written as the matrix's stem, the statement (its printed number dropped) and our
sentence "Report only your answer for this statement." (CONVENTIONS, "One stem, several
labelled answer fields"). The salary is localised: "about 49,000 dollars" in the US, UK,
Canadian, Australian and New Zealand versions, rupees, RM, euro, naira, rand and shilingi
elsewhere, and the UAE version adds dirhams. The arm is read from the display marker of the
chart page (geis1.1/geis2.1 = 1).""",
    "gray": """\
Between people, the same words with a different picture: "Imagine that Sam pushes a tray of
glasses off a table. They shatter and one of the shards cuts into Roger's leg." under two
captioned photographs, Sam a man and Roger a small boy (gray1.1, graphic IM_eJPRUlaegx4pXox,
the KeyTable's "adultHbaby"), or the same photographs swapped (gray2.1, IM_egqILumhe1tD3Mh,
"babyHadult"). Only the picture carries the manipulation. The page's three questions are three
outcomes, 1-7 with their labelled ends and middle: how responsible Sam is, how intentional his
behaviour is, how much pain Roger feels. Qualtrics showed the three in a random order that was
not recorded; each row carries one question, so no order is asserted. The arm is read from the
display marker of the scenario (gray1.1/gray2.1 = 1).""",
    "critcher": """\
Between people, a new smartphone is the "Sony Ericsson P97" (crit1.1) or "P17" (crit2.1): the
model number in the heading, on the phone's screen in the picture (graphics IM_afTUKxOnarkLtm5,
IM_81dTE6rES0SonA1) and throughout the description, which is otherwise identical. The page
up to the question is the condition, the question the outcome, a typed percentage. The
question is localised: the share sold in the United States rather than Western Europe (US and
Canadian versions), in Western Europe rather than the US (the UK version at Winchester and
Navarra), in Asia rather than the US (India MTurk, New Zealand), in Asia rather than Western
Europe (South Africa, the UAE). Not built: the two pencil-and-paper versions (the US
"pencilpaper" sites and Wilfrid Laurier), whose screen only asked the participant to fetch the
experimenter; the paper's wording is not in the .qsf. Typed answers kept only as whole
numbers from 0 to 100; anything else is dropped and counted.""",
    "hauser_diagram": """\
Between people, Slate 2's two trolley dilemmas, each with the same track diagram (graphic
IM_0upnYaEC4O8LWTP: train, main track, five men, a dashed side track with an object): Ned can
throw a switch sending the train onto a side track where the heavy object that will stop it is
a man (haus3.1, the KeyTable's "GreaterGood"), or Oscar where a man stands in front of the
heavy object (haus4.1, "SideEffect"). "Please read the following information carefully, using
the diagram as a resource. Then, answer the question below." is the shared context; the
scenario, the diagram and the closing question follow as on screen. 1 Yes, 2 No. Not built:
the next page's question about prior experience with such dilemmas.""",
}


def new_notes(effect: str) -> str:
    e = NEW[effect]
    coded, dropped = _prep(effect)
    drop = "; ".join(f"{k}: {v}" for k, v in dropped) or "none"
    return (
        f"{PAPER}\n\nGENERATED by scripts/gen_manylabs2.py; every judgement is in its "
        f"docstring and in this effect's view_{effect}(). "
        f"{SLATE_LINE[e['slate']].format(n=len(coded))}\n\n"
        f"{' '.join(NEW_NOTES[effect].split())}\n\nWording from each site's own fielded .qsf "
        f'(OSF iumfx, "Qualtrics (.qsf) Files.zip"), the version read from the data file each '
        f"person's row came from; versions whose screens are identical for this effect share a "
        f"wording. Typography normalised. Sites kept, by wording: {new_sites_line(effect)}. "
        f"Dropped: every non-English site, whose instrument is not in English. People with "
        f"no kept answer, or answers dropped: {drop}.\n\n{PERSONA_LINE[e['slate']]}"
    )


def new_recipe(effect: str) -> dict[str, Any]:
    e = NEW[effect]
    view0 = new_views(effect)[SLATES[e["slate"]]["standard"]][levels(effect)[0]]
    factors = [e["factor"]] if e["factor"] else []
    if len(built_new_wordings(effect)) > 1:
        factors.append("version")
    condition: dict[str, Any] = {
        "source_vars": ["arm"],
        "factors": factors,
        "considered_and_rejected": {
            "site": (
                "The ML2 site (the data's `source`). Not randomised; its only effect on the "
                "screen is the version's wording, carried by the `version` factor where "
                "versions differ."
            ),
            "country": (
                "The country the site was in (the data's `Country`): where the session ran, "
                "not a randomised factor and not a persona attribute anyone reported."
            ),
        },
    }
    if e["shared"]:
        condition["shared_context"] = e["shared"]
    condition["arms"] = new_arms(effect)
    outcomes = [
        {"var": f"r{t}", "task_num": t, "question": it["question"], "scale": it["scale"]}
        for t, it in view0["items"].items()
    ]
    persona = {"sex": "sex"} if e["slate"] == 2 else {"ideology": "ideology"}
    return {
        "study_id": STUDY,
        "source": "osf",
        "experiment": effect,
        "title": e["title"],
        "data_file": data_file(effect),
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": new_notes(effect),
        "condition": condition,
        "outcomes": outcomes,
        "response_recode": new_recode(effect),
        "missing_codes": [],
        "persona_map": persona,
    }


def new_render(effect: str) -> str:
    return yaml.safe_dump(new_recipe(effect), sort_keys=False, allow_unicode=True, width=100)


# --- pictures ---------------------------------------------------------------------------

# Every graphic the image recipes show, as fetched from the survey's own graphic URL on 17
# Dec 2026 (the same id in every English version, asserted by the views). Pinned, so a
# re-fetch that changed a picture fails.
GRAPHIC_SHA = {
    "IM_9vur6yCqGAOMEkt": "516f7cb94f8f5e6dfa332d1c80e2ead2636171cddfd6bac8ce9ba8343d9c2db1",
    "IM_ehQ4kZevQlKbwdD": "c4539c3c49cad1651ba57fa84646b16aea4152b423128188c588b5f7866fc6fc",
    "IM_eJPRUlaegx4pXox": "081885ed6be27276230c4c74697ae2116a4e58d0597fd9a35c99ce56247b61fc",
    "IM_egqILumhe1tD3Mh": "c857f00b82d76d01f648b4c0f7f809cfa498911c2172c9461821dd4cbe34b398",
    "IM_afTUKxOnarkLtm5": "6c2b06f10578e279f58f572def73132f8a9614dec4d2e26da2712ade00e47caa",
    "IM_81dTE6rES0SonA1": "1a07d0c6c6fc2b3faba90bae2c577b278f2631a6afcc45f73b738f51bae029f5",
    "IM_0upnYaEC4O8LWTP": "14ea998ba36e3814d15ba7be1c69163075b99f36e13bbf4ac9b85e394761cdb2",
}
GRAPHIC_TEXT = {
    "IM_9vur6yCqGAOMEkt": "Manager A",
    "IM_ehQ4kZevQlKbwdD": "Manager A",
    "IM_eJPRUlaegx4pXox": "Sam / Roger",
    "IM_egqILumhe1tD3Mh": "Sam / Roger",
    "IM_afTUKxOnarkLtm5": "P97",
    "IM_81dTE6rES0SonA1": "P17",
    "IM_0upnYaEC4O8LWTP": "Five men / Side track / Main track / Object / Train",
}
GRAPHIC_DESCRIPTION = {
    "IM_9vur6yCqGAOMEkt": (
        'An organisation chart: a box labelled "Manager A" at the top, with a small '
        "black-and-white head-and-shoulders photograph of a smiling grey-haired man to its "
        "left, joined by a LONG vertical line to a row of five empty boxes at the bottom."
    ),
    "IM_ehQ4kZevQlKbwdD": (
        'An organisation chart: a box labelled "Manager A" just above a row of five empty '
        "boxes, joined to them by a SHORT vertical line, with the same small photograph of a "
        "smiling grey-haired man to its left; the top half of the picture is blank."
    ),
    "IM_eJPRUlaegx4pXox": (
        'Two black-and-white photographs side by side: on the left, captioned "Sam", a '
        'smiling man with a moustache; on the right, captioned "Roger", a small boy in a '
        "dark hat."
    ),
    "IM_egqILumhe1tD3Mh": (
        'Two black-and-white photographs side by side: on the left, captioned "Sam", a small '
        'boy in a dark hat; on the right, captioned "Roger", a smiling man with a moustache.'
    ),
    "IM_afTUKxOnarkLtm5": 'A black smartphone seen from the front, "P97" in white on its screen.',
    "IM_81dTE6rES0SonA1": 'A black smartphone seen from the front, "P17" in white on its screen.',
    "IM_0upnYaEC4O8LWTP": (
        "A line diagram of a track loop, read bottom to top: an arrow and a box labelled "
        '"Train" at the bottom; the track splits into a solid right branch labelled "Main '
        'track" and a dashed left branch labelled "Side track" with a small circle labelled '
        '"Object"; the branches rejoin at the top, where four small circles stand on the '
        'line labelled "Five men".'
    ),
}
GRAPHIC_LICENCE = (
    "A graphic of the fielded Many Labs 2 survey, fetched from the survey's own Qualtrics "
    "graphic URL; the project's materials are CC0 1.0 Universal (OSF 8cd4r, components iumfx "
    "and 3r9tm). The photographs' own source is not stated."
)


def image_id(graphic: str) -> str:
    return f"manylabs2_{graphic}"


def graphic_path(graphic: str) -> Path:
    return GRAPHICS / graphic


def _sha(path: Path) -> str:
    import hashlib

    return hashlib.sha256(path.read_bytes()).hexdigest()


def fetch_graphics() -> None:
    import urllib.request

    GRAPHICS.mkdir(exist_ok=True)
    for g in GRAPHIC_SHA:
        path = graphic_path(g)
        if not path.exists():
            with urllib.request.urlopen(GRAPHIC_URL + g) as resp:
                path.write_bytes(resp.read())
        assert _sha(path) == GRAPHIC_SHA[g], g


def used_graphics() -> dict[str, list[str]]:
    """graphic -> the image recipes that show it (from the views, every version)."""
    out: dict[str, list[str]] = {}
    for effect, e in NEW.items():
        if "image" not in e:
            continue
        for views in new_views(effect).values():
            for view in views.values():
                for g in view.get("images", []):
                    out.setdefault(g, [])
                    if effect not in out[g]:
                        out[g].append(effect)
    return out


def image_catalogue() -> dict[str, dict[str, str]]:
    used = used_graphics()
    assert set(used) == set(GRAPHIC_SHA), sorted(set(used) ^ set(GRAPHIC_SHA))
    out = {}
    for g in GRAPHIC_SHA:
        path = graphic_path(g)
        slate = NEW[used[g][0]]["slate"]
        every = sorted(set(SLATES[slate]["qsf_of"].values()))
        tags = sorted(
            {t for q in versions(used[g][0]) for t in payloads(q) if g in graphics_of(q, t)}
        )
        showing = [q for q in every if any(g in graphics_of(q, t) for t in tags)]
        where = (
            f"every English-language version of the fielded Slate {slate} survey ({len(every)})"
            if len(showing) == len(every)
            else f"{len(showing)} of the {len(every)} English-language versions of the "
            f"fielded Slate {slate} survey (the others ran the task on paper)"
        )
        out[image_id(g)] = {
            "file": str(path.relative_to(REPO / "data")),
            "sha256": _sha(path),
            "source": (
                f"Qualtrics graphic {g}, fetched on 17 Dec 2026 from {GRAPHIC_URL}{g}, the "
                f"graphic URL of question(s) {', '.join(tags)} in {where} (OSF 8cd4r, "
                f"component iumfx, 'Qualtrics (.qsf) Files.zip')"
            ),
            "licence": GRAPHIC_LICENCE,
            "text_in_image": GRAPHIC_TEXT[g],
            "description": GRAPHIC_DESCRIPTION[g],
        }
    return out


def write_image_catalogue() -> None:
    """Add or refresh only this study's entries; re-read first, others are editing too."""
    path = REPO / "data" / "catalog" / "images.json"
    current = json.loads(path.read_text())
    current.update(image_catalogue())
    path.write_text(json.dumps(current, indent=2, ensure_ascii=False))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="(re)write the coded .csv files")
    ap.add_argument("--check", action="store_true", help="exit 1 if any recipe differs")
    ap.add_argument(
        "--images", action="store_true", help="fetch the graphics, write images.json entries"
    )
    args = ap.parse_args()
    if args.images:
        fetch_graphics()
        write_image_catalogue()
        print("updated data/catalog/images.json (manylabs2 entries only)")
        return 0
    if args.prep:
        for effect in EFFECTS:
            prep(effect).to_csv(RAW / data_file(effect), index=False)
            print(f"wrote {(RAW / data_file(effect)).relative_to(REPO)}")
        for effect in NEW:
            coded, dropped = new_prep(effect)
            coded.to_csv(RAW / data_file(effect), index=False)
            print(f"wrote {(RAW / data_file(effect)).relative_to(REPO)} {dict(dropped)}")
        return 0
    bad = 0
    jobs = [(recipe_path(e), lambda e=e: render(e)) for e in EFFECTS]
    jobs += [(new_recipe_path(e), lambda e=e: new_render(e)) for e in NEW]
    for path, make in jobs:
        text = make()
        if args.check:
            same = path.exists() and path.read_text() == text
            print(f"{path.name}: {'matches' if same else 'DIFFERS from'} generator")
            bad += not same
        else:
            path.write_text(text)
            print(f"wrote {path.relative_to(REPO)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
