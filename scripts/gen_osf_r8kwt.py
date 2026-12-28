#!/usr/bin/env python3
"""Write recipes/osf_r8kwt_<country>_<role>.yaml: a one-shot trust game with partners from your own
country, another country, an unknown country, the United States and China (17-society study).

Romano A, Balliet D, Yamagishi T, Liu JH (2017), "Parochial trust and cooperation across 17
societies", PNAS 114(48):12702-12707, doi:10.1073/pnas.1712921114. OSF project r8kwt
(https://osf.io/r8kwt/): Parochial_Trust_And_Cooperation_DATASET_final2.sav (https://osf.io/download/
y826r/, 70,027,387 bytes, sha256 399306c0...e665a) and Translations/ (one Materials_<language>.docx
per language; Materials_english.docx, https://osf.io/download/q6a73/, sha256 47162f0a...bb27adbe).

    uv run python scripts/gen_osf_r8kwt.py --prep    # write the three coded country files
    uv run python scripts/gen_osf_r8kwt.py           # write the six recipes
    uv run python scripts/gen_osf_r8kwt.py --check   # exit 1 if any recipe differs

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

THE DESIGN. Wave 3 of a Nielsen online panel (wave 1 and 2 completers only; stratified by age,
gender and region). Each person makes 14 one-shot decisions in a random order (paper, Table 1):
seven as the TRUST PERSON (send 0-5 of 5 MU, tripled; then the MU they expect back, 0-15) and
seven as the RETURN PERSON (strategy method: what they would send back if sent 1, 2, 3, 4 or 5
MU, each 0 to three times that). The seven partners: own country (the paper's "ingroup") whose
partner knows / does not know where you are from ("common" / "unilateral" knowledge), "one of
the other 16 countries" (knows / does not know), "unknown" (does not know), and "United States"
and "China" (knows; decisions 11-14, which the paper leaves out of its analyses but people made
them). The .sav is long: one row per person and partner (`conditions`, labelled 1 ingr_common,
2 ingr_unilateral, 3 outg_common, 4 outg_unilateral, 5 strangers_unilateral, 6 USA_common,
7 China_common; asserted), holding that partner's Trust, Expectations and trustworthiness_1-5
(labelled "How much would you send back IF: the TRUST PERSON sends you k MU"). The 3,236 wave-3
people (asserted) are those with Trust filled; all 148,862 rows of wave-1/2 people without it
are not part of the experiment. A further 1,372 rows (196 x 7) hold trust-game answers with no ID
and no Country: they cannot be attributed to a person or a country, are outside the paper's
3,236, and are left out (asserted).

The partner is within subject, so a row's arm is the partner of THAT decision; no row says where
in the 14 it came. Role is not crossed with anything (ledger 151, gyrp9), so each country has two
recipes: `_send` (the trust person's two answers) and `_return` (the return person's five).

WHICH COUNTRIES ARE BUILT. Only the English instrument was deposited (twelve others are
translations), so only English-speaking samples can have read our words. Of the 17 trust-game
countries (Argentina, Brazil, China, Estonia, Germany, Indonesia, Italy, Japan, Korea, New
Zealand, Poland, Russia, Spain, Taiwan, Turkey, UK, USA; asserted from the data) three are:
- UK (code 20), the HYPOTHETICAL arm only: 72 people. The paper ran a between-subjects payment
  manipulation in the UK and South Korea only (PAYMENT_MANIPULATION_W3, "Payment manipulation SK
  and UK", 0 No payment / 1 Payment). Its paid arm (89 people) is NOT built: its screens said
  "Each monetary unit is $$ cents ..." and "earn up to $$ dollars" with the amounts and the
  currency word left as placeholders. The paper gives the UK MU as "$2.03", in dollars, which
  is not what a UK screen printed (pence? pounds?) and cannot be determined from the source.
- USA (code 22): 95 people; New Zealand (code 12): 180 people. Hypothetical in every country
  but the UK and South Korea (paper, Payment: "Participants' decisions in the trust game were
  based on hypothetical outcomes"), so these read the [no payment condition] wording, which has
  no placeholder.
Not built: the other 14 countries (instruments translated; the translations are not English
and are not this recipe's instrument), and South Africa, India, the Philippines and Ukraine,
which are in the .sav's labels and the wave-1/2 rows but not in the trust game.

THE TEMPLATE'S OWN COUNTRY. The English materials are a template written for Italy: the in-group
screen reads "RETURN PERSON: from Italy", the out-group "from one of the other 16 countries
(excluding Italy)", and the decision pictures show the Italian flag. Each country's screen put its
own name there, but the deposit does not say how the UK's or New Zealand's was spelled ("United
Kingdom"? "the UK"? the template's own country list misspells "New Zeland"). Per CONVENTIONS, "A
per-respondent fill the deposit does not hold", the row keeps the instrument's words either side
and puts one clause of ours in the name's place: "(here the screen named your own country)". It
is true for every row (an in-group partner is from the respondent's own country by design, and
each recipe holds one country), it claims no spelling, and it is the same clause in all three
countries. The respondent's country is a persona field (`country_of_residence`, the .sav label).
"United States" and "China" are printed as the template prints them (they are the partners, not
fills).

USA_common FOR US RESPONDENTS. For an American, decision 13 ("from United States", knows) is the
same partner as the in-group common-knowledge decision, and the template gives no different
screen; what, if anything, distinguished the two screens is not documented. Its rows are left
out of the two US recipes (95 people x 1 partner) rather than shown as a second identical
condition or as a screen we cannot state. In the UK and NZ it is an out-group country and kept.

SCREENS AND WHAT THE ROW CARRIES. Word-for-word from Materials_english.docx (paragraph text read
from word/document.xml and asserted here; the translation item numbers "27.", "31b." etc. are the
translators' labels, not screen text, and are stripped; non-breaking spaces and doubled spaces
normalised; curly quotes made straight; the quote marks the template puts round "Please make a
decision in the following situation" dropped as the template's own marking of a screen title).
shared_context, in screen order:
1. The consent form's Compensation section, its [no payment condition] text: "You are playing for
   Monetary Units, a fictional currency ... no value in the real world." The stakes. The rest of
   the consent form (who runs it, confidentiality, ethics, the funder) is left out.
2. The welcome screen, with "earn [money]/[Monetary Units][IV]" filled "Monetary Units" from the
   template's own alternative for the hypothetical arm. Left out: "The countries are listed
   below.", which introduces a map picture (21 countries named, against the 17 of the sentence);
   a text row cannot show it.
3-5. The three "TRUST GAME: Instructions" screens, each heading kept, without items 32-33 ("IV FOR
   PAYMENT CONDITION ONLY": the MU's cash value).
6. "In these tasks ... Then, you will be randomly matched with a partner." Item 42 ("We will
   provide feedback ...") is "[if real money is involved]" and left out.
Left out: the two comprehension questions (Trust_compr_W3, Return_compr_W3; everyone in the data
answered both correctly, asserted for the built countries: they are a check, not an outcome),
and the pictures (a diagram of the two roles; on each decision screen the partner's flag and a
thought bubble; the stranger has neither). The flags restate the partner line and are not
described. The bubble's WORDS are quoted (review of 28 Dec 2026, instrument fidelity: they are
words on the screen): one line of ours says what the picture was, 'The picture on the screen
showed the RETURN PERSON thinking: "..."' (TRUST PERSON on the return screens), around the
template's words, "I know he/she is from (here the screen named your own country)" (common
knowledge; the template's "Italy" is the same undocumented fill as above) or "I don't know where
he/she is from" (unilateral). Every partner but the stranger has the bubble in the template's
pictures; the stranger's screens have no bubble and get no line.
ARM TEXT (the partner screen, word-for-word, then the picture line above, the template's spellings and grammar kept: "where
are you from", "the RETURN PERSON return"):
- send: "Please make a decision in the following situation" / "You are: TRUST PERSON" / "RETURN
  PERSON: <partner>" / "RETURN PERSON knows|does not know where are you from".
- return: "What would you do?" / "You are: RETURN PERSON" / "TRUST PERSON: <partner>" / "TRUST
  PERSON knows|does not know where are you from". (The template's China screen drops the "?";
  the numbered item 60 has it, used for all.)
OUTCOMES.
- send: Trust, "Number of MU you send to the RETURN PERSON (click one number)", 0-5 (radio 0-5,
  picture of the screen). Expectations, the next screen's heading and slider label, "What do you
  expect from the RETURN PERSON?" + "The number of MU you expect to get back from RETURN PERSON",
  0-15 (slider 0-15). That screen repeats the partner lines, which the condition already holds;
  its "Set the button to a number" (a widget instruction) is not carried. The expectation row's
  condition opens with the decision screen's title, which that person had just read.
- return: trustworthiness_1 .. _5, each the .sav's own variable label (the fielded column header
  "How much would you send back IF:" plus "the TRUST PERSON sends you k MU"), 0 to 3k: the
  instructions' "any amount from 0 to the tripled amount received" (the drop-down's list is not
  in the deposit; every answer lies in 0-3k, asserted). The cell instruction "(choose one from
  the drawn box for each case)" is not carried.

SAMPLE. Everyone in the built countries' wave 3 (UK: the no-payment arm), every decision. No
exclusions in the paper; nobody has a missing decision (asserted).

PERSONA. gender <- newGENDER (the paper's "matched" wave 1 and 2 gender, labelled 0 male,
1 female); age <- Age_W2 (the wave-2 age, the most recent before the game; wave 1's `Age`
differs by 0 or 1 for most); social_value_orientation <- SVO_type (wave 2 SVO slider, labelled
1 proself, 2 prosocial); country_of_residence <- Country (the .sav's label: UK, USA, New
Zealand). A missing value is left out of that person's persona. Not used: SVO_angle (the same
measure as a number), and the country-level indices (not about the person).

INDEPENDENT REFERENCE. The paper reports model estimates, and per-country effect sizes only in a
forest plot (Fig. 1); it gives no per-country or per-partner means (its SI could not be fetched).
So the checks are (tests/test_gen_osf_r8kwt.py): the deposit's own analysis columns recomputed
from the BUILT rows, per person and partner: `sumT` (the five returns summed) and
`Trustworthiness` (= sumT / 45 x 100, the share of the 45 MU that could be returned; not the mean
of the five percentages, which the Methods describe), and the authors' Contrast1 (Ingroup) and
knowledge (Common) coding of each partner the row's text names; and the paper's headline trust
effects, in-group vs others b = 0.19 and common vs unilateral knowledge b = 0.18 (multilevel
model, all 17 countries), approximated by a person-fixed-effects estimate over the .sav with the
partner coding the recipes use: 0.192 and 0.167 (swapping the in- and out-group labels gives
neither). Also matching the paper: 3,236 people in 17 countries, every country above its 93,
and 47.3% women (47.34% of those with newGENDER).

REVIEW (28 Dec 2026, scripts/review_build.py, $0.06 a recipe). First round: instrument fidelity
flagged the thought-bubble words, then left out; fixed (the picture line above). Second round:
the three send recipes PASS; the three return recipes FAIL on response coding only for "the
outcome does not say which partner situation" and "the outcome does not explain the 0-3k range"
(that reviewer sees outcomes, not conditions; the partner lines and the tripling rule are in
every row's condition), and instrument fidelity calls the bubble words on the return screens
not checkable from the docx text (they are in its pictures, read by eye: word/media image15, 17-20, 23
and 26). Answered, not fixed.

LICENCE. None stated on OSF r8kwt (read 28 Dec 2026). A missing licence does not block a private
build (rich, 9 Nov 2026).
"""

from __future__ import annotations

import argparse
import re
import zipfile
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_r8kwt"
RAW = REPO / "data" / "raw" / STUDY_ID
SAV = RAW / "Parochial_Trust_And_Cooperation_DATASET_final2.sav"
DOCX = RAW / "Translations" / "Materials_english.docx"
RECIPES = REPO / "recipes"

LICENCE = (
    "None stated: OSF project r8kwt carries no licence (OSF, read 28 Dec 2026). A missing "
    "licence does not block a private build (rich, 9 Nov 2026)."
)
PAPER = (
    'Romano A, Balliet D, Yamagishi T, Liu JH (2017), "Parochial trust and cooperation across '
    '17 societies", PNAS 114(48):12702-12707, doi:10.1073/pnas.1712921114. OSF project r8kwt '
    "(https://osf.io/r8kwt/)."
)

# Built countries: key -> (.sav Country code, label, people kept).
COUNTRIES = {
    "uk": (20, "UK", 72),
    "us": (22, "USA", 95),
    "nz": (12, "New Zealand", 180),
}
TRUST_GAME_COUNTRIES = {
    "Argentina", "Brazil", "China", "Estonia", "Germany", "Indonesia", "Italy", "Japan", "Korea",
    "New Zealand", "Poland", "Russia", "Spain", "Taiwan", "Turkey", "UK", "USA",
}  # fmt: skip
WAVE3_PEOPLE = 3236
ORPHAN_ROWS = 1372
UK_PAID_PEOPLE = 89

# .sav `conditions` code -> (label asserted, partner factor, knowledge factor).
CONDITIONS = {
    1: ("ingr_common", "own_country", "knows"),
    2: ("ingr_unilateral", "own_country", "does_not_know"),
    3: ("outg_common", "other_country", "knows"),
    4: ("outg_unilateral", "other_country", "does_not_know"),
    5: ("strangers_unilateral", "unknown", "does_not_know"),
    6: ("USA_common", "united_states", "knows"),
    7: ("China_common", "china", "knows"),
}
US_DROPPED_CONDITION = 6
GENDER = {0: "male", 1: "female"}
SVO = {1: "proself", 2: "prosocial"}
TW = [f"trustworthiness_{k}" for k in range(1, 6)]

FILL = "(here the screen named your own country)"
PARTNER = {
    "own_country": f"from {FILL}",
    "other_country": f"from one of the other 16 countries (excluding {FILL})",
    "unknown": "unknown",
    "united_states": "from United States",
    "china": "from China",
}
# The template's own words for each partner, asserted present in the docx.
TEMPLATE_PARTNER = {
    "own_country": "from Italy",
    "other_country": "from one of the other 16 countries (excluding Italy)",
    "unknown": "unknown",
    "united_states": "from United States",
    "china": "from China",
}
KNOWS = {"knows": "knows where are you from", "does_not_know": "does not know where are you from"}
# The words in each partner picture's thought bubble (template items 52 and 58), the fill as above.
BUBBLE_TEMPLATE = {
    "knows": "I know he/she is from Italy",
    "does_not_know": "I don't know where he/she is from",
}
BUBBLE = {
    "knows": f"I know he/she is from {FILL}",
    "does_not_know": "I don't know where he/she is from",
}
# Our words (recorded in the notes): what the picture was, so its words can be quoted.
PICTURE = 'The picture on the screen showed the {other} thinking: "{words}"'

_TYPO = {"\xa0": " ", "’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-"}


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------


@cache
def doc_paragraphs() -> list[str]:
    """Materials_english.docx's non-empty paragraphs, typography normalised."""
    xml = zipfile.ZipFile(DOCX).read("word/document.xml").decode("utf-8")
    out = []
    for p in re.findall(r"<w:p[ >].*?</w:p>", xml, flags=re.S):
        text = "".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", p))
        text = text.replace("&amp;", "&")
        for a, b in _TYPO.items():
            text = text.replace(a, b)
        if text.strip():
            out.append(text)
    return out


def _squash(s: str) -> str:
    """Whitespace removed, so a line can be found across the docx's run joins."""
    return re.sub(r"\s+", "", s)


@cache
def doc_text() -> str:
    """The whole document, translator item numbers removed, whitespace removed."""
    text = " ".join(doc_paragraphs())
    # "27. TRUST GAME", "31b. To start", "You are: TRUST PERSON50. RETURN": an item number is one
    # or two digits (optionally a/b) and a full stop, not preceded by a digit or "/".
    text = re.sub(r"(?<![\d/])\d{1,2}[ab]?\.(?=\s*[A-Z\"\[]|\s)", " ", text)
    return _squash(text)


def in_doc(line: str) -> bool:
    return _squash(line) in doc_text()


COMPENSATION = (
    "You are playing for Monetary Units, a fictional currency that gauges how well you are doing "
    "at the decision-making task. These Monetary Units are meaningful in the context of the "
    "experiment, but have no value in the real world."
)
WELCOME = [
    "Welcome to the study!",
    "This is a study about decision making.",
    "The study involves participants from 17 countries around the world.",
    "You will be asked to make several decisions in up to 12 decision making tasks. You will be "
    "paired with a different person in each decision making task.",
]
EARN_TEMPLATE = (
    "Please read the instructions carefully because - you have the possibility to earn "
    "[money]/[Monetary Units][IV] based on your decisions and others' decisions."
)
EARN = EARN_TEMPLATE.replace("[money]/[Monetary Units][IV]", "Monetary Units")
HEADING = "TRUST GAME: Instructions"
ROLES = [
    "In this task, there are two roles: (1) TRUST PERSON, (2) RETURN PERSON",
    "TRUST PERSON: decides how much to trust another person to return valuable resources",
    "RETURN PERSON: decides whether or not to return valuable resources to the TRUST PERSON",
]
TRUSTOR_RULES = [
    "To start, the TRUST PERSON will receive 5 monetary units.",
    "The TRUST PERSON will decide how much to trust the RETURN PERSON",
    "The TRUST PERSON can send between 0 and 5 MU to the RETURN PERSON and keep the remaining 0 "
    "and 5 MU for him or herself",
    "Each MU that the TRUST PERSON sends to the RETURN person will be tripled. For example, if the "
    "TRUST PERSON allocates 2 MU to the RETURN PERSON, the RETURN PERSON gets 6 MU",
]
PAID_ONLY = "Each monetary unit is $$ cents."
TRUSTEE_RULES = [
    "The RETURN PERSON gets to decide how much to return to the TRUST PERSON",
    "The RETURN PERSON can send back any amount from 0 to the tripled amount received from trust "
    "person (6 in this example)",
    "The amount that the RETURN PERSON return to the TRUST PERSON will not be tripled. The RETURN "
    "PERSON can keep any money he or she does not return",
]
MATCHING = [
    "In these tasks, you and other participants will be asked to make decisions either as the "
    "TRUST PERSON or the RETURN PERSON.",
    "Then, you will be randomly matched with a partner.",
]
LEFT_OUT = [
    "The countries are listed below.",
    "We will provide feedback about your choices, the other's choices, and the amount you earned "
    "after the experiment.",
]
SEND_TITLE = "Please make a decision in the following situation"
RETURN_TITLE = "What would you do?"
TRUST_Q = "Number of MU you send to the RETURN PERSON (click one number)"
EXPECT_HEAD = "What do you expect from the RETURN PERSON?"
EXPECT_Q = "The number of MU you expect to get back from RETURN PERSON"
TW_STEM = "How much would you send back IF:"


def tw_question(k: int) -> str:
    return f"{TW_STEM} the TRUST PERSON sends you {k} MU"


def shared_context() -> str:
    lines = [COMPENSATION, *WELCOME, EARN_TEMPLATE, HEADING, *ROLES, *TRUSTOR_RULES]
    lines += [*TRUSTEE_RULES, *MATCHING, *LEFT_OUT, PAID_ONLY, SEND_TITLE, RETURN_TITLE]
    lines += [TRUST_Q, EXPECT_HEAD, EXPECT_Q, "the TRUST PERSON sends you ## MU"]
    for line in lines:
        assert in_doc(line), line
    # Three instruction screens carry the heading.
    assert doc_paragraphs().count(HEADING) == 1 and doc_text().count(_squash(HEADING)) == 3
    # The no-payment compensation text is the [no payment condition] branch.
    paras = doc_paragraphs()
    i = next(n for n, p in enumerate(paras) if p.strip().endswith("[no payment condition]"))
    assert paras[i + 1] == COMPENSATION, paras[i + 1]
    blocks = [
        COMPENSATION,
        "\n".join([*WELCOME, EARN]),
        "\n".join([HEADING, *ROLES]),
        "\n".join([HEADING, *TRUSTOR_RULES]),
        "\n".join([HEADING, *TRUSTEE_RULES]),
        "\n".join(MATCHING),
    ]
    return "\n\n".join(blocks)


def situation(role: str, partner: str, knowledge: str) -> str:
    """The partner screen's lines; asserted as the template prints them (Italy for the fill)."""
    me, other = (
        ("TRUST PERSON", "RETURN PERSON") if role == "send" else ("RETURN PERSON", "TRUST PERSON")
    )
    template = [
        f"You are: {me}",
        f"{other}: {TEMPLATE_PARTNER[partner]}",
        f"{other} {KNOWS[knowledge]}",
    ]
    assert in_doc(" ".join(template)), template
    title = SEND_TITLE if role == "send" else RETURN_TITLE
    lines = [title, f"You are: {me}", f"{other}: {PARTNER[partner]}", f"{other} {KNOWS[knowledge]}"]
    # Every partner picture but the stranger's has the thought bubble (template pictures).
    if partner != "unknown":
        assert in_doc(BUBBLE_TEMPLATE[knowledge]), BUBBLE_TEMPLATE[knowledge]
        lines.append(PICTURE.format(other=other, words=BUBBLE[knowledge]))
    return "\n".join(lines)


def assert_tw_labels(meta: Any) -> None:
    for k, var in enumerate(TW, start=1):
        assert meta.column_names_to_labels[var] == tw_question(k), meta.column_names_to_labels[var]


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------

COLS = [
    "ID", "Country", "PAYMENT_MANIPULATION_W3", "conditions", "Trust", "Expectations", *TW,
    "newGENDER", "Age_W2", "SVO_type", "Trust_compr_W3", "Return_compr_W3",
]  # fmt: skip


@cache
def read_sav() -> tuple[pd.DataFrame, Any]:
    import pyreadstat

    return pyreadstat.read_sav(str(SAV), usecols=COLS)


def assert_labels(meta: Any) -> None:
    vl = meta.variable_value_labels
    assert {int(k): v for k, v in vl["conditions"].items()} == {
        k: v[0] for k, v in CONDITIONS.items()
    }
    assert {int(k): v for k, v in vl["newGENDER"].items()} == GENDER
    assert {int(k): v for k, v in vl["SVO_type"].items()} == SVO
    assert {int(k): v for k, v in vl["PAYMENT_MANIPULATION_W3"].items()} == {
        0: "No payment",
        1: "Payment",
    }
    for code, label, _ in COUNTRIES.values():
        assert vl["Country"][float(code)] == label
    assert (
        meta.column_names_to_labels["PAYMENT_MANIPULATION_W3"] == "Payment manipulation SK and UK"
    )
    assert_tw_labels(meta)


def wave3(df: pd.DataFrame, meta: Any) -> pd.DataFrame:
    """The trust-game people: those with Trust filled, every decision present."""
    played = df[df["Trust"].notna()]
    # 1,372 decision rows (196 x 7) have Trust but neither ID nor Country: not attributable to a
    # person or a country, and outside the paper's 3,236. Left out.
    orphan = played["ID"].isna()
    assert (orphan == played["Country"].isna()).all() and int(orphan.sum()) == ORPHAN_ROWS
    w = played[~orphan].copy()
    assert w["ID"].nunique() == WAVE3_PEOPLE, w["ID"].nunique()
    names = {meta.variable_value_labels["Country"][c] for c in w["Country"].unique()}
    assert names == TRUST_GAME_COUNTRIES, names
    sets = w.groupby("ID")["conditions"].apply(lambda s: tuple(sorted(s.astype(int))))
    assert (sets == tuple(range(1, 8))).all()
    outcomes = ["Trust", "Expectations", *TW]
    assert w[outcomes].notna().all().all()
    return w


def code_country(key: str) -> pd.DataFrame:
    df, meta = read_sav()
    assert_labels(meta)
    w = wave3(df, meta)
    code, label, people = COUNTRIES[key]
    c = w[w["Country"] == code]
    pay = c["PAYMENT_MANIPULATION_W3"]
    if key == "uk":
        assert c[pay == 1]["ID"].nunique() == UK_PAID_PEOPLE
        c = c[pay == 0]
    else:
        assert pay.isna().all()
    assert c["ID"].nunique() == people, (key, c["ID"].nunique())
    assert (c["Trust_compr_W3"] == 3).all() and (c["Return_compr_W3"] == 2).all()
    if key == "us":
        c = c[c["conditions"] != US_DROPPED_CONDITION]
    assert c["Trust"].between(0, 5).all() and c["Expectations"].between(0, 15).all()
    for k, var in enumerate(TW, start=1):
        assert c[var].between(0, 3 * k).all(), var
    for var in ["Trust", "Expectations", *TW]:
        assert (c[var] == c[var].round()).all(), var
    assert c["ID"].notna().all() and (c["ID"] == c["ID"].round()).all()
    out = pd.DataFrame(
        {
            "pid": c["ID"].astype(int).astype(str).values,
            "partner": c["conditions"].astype(int).values,
            "trust": c["Trust"].astype(int).values,
            "expectations": c["Expectations"].astype(int).values,
            **{f"return_{k}": c[v].astype(int).values for k, v in enumerate(TW, start=1)},
            "gender": [None if pd.isna(v) else GENDER[int(v)] for v in c["newGENDER"]],
            "age": c["Age_W2"].astype("Int64").values,
            "social_value_orientation": [
                None if pd.isna(v) else SVO[int(v)] for v in c["SVO_type"]
            ],
            "country_of_residence": label,
        }
    )
    out = out.sort_values(["pid", "partner"], key=lambda s: s.astype(int)).reset_index(drop=True)
    assert not out.duplicated(["pid", "partner"]).any()
    return out


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------

TITLES = {
    "send": "Parochial trust: how much of 5 MU to send a partner from your own country, another "
    "country, an unknown country, the United States or China, who does or does not know where "
    "you are from, and how much you expect back (one-shot trust game, {where})",
    "return": "Parochial trust: how much to send back to a trust person from your own country, "
    "another country, an unknown country, the United States or China, for each amount they "
    "might send (one-shot trust game, strategy method, {where})",
}
WHERE = {"uk": "UK, hypothetical stakes", "us": "USA", "nz": "New Zealand"}


def conditions_for(key: str) -> list[int]:
    return [c for c in CONDITIONS if not (key == "us" and c == US_DROPPED_CONDITION)]


def notes(key: str, role: str) -> str:
    _, label, people = COUNTRIES[key]
    us = (
        " The United States partner (decision 13/14, .sav condition 6) is left out for these "
        "American respondents: it is the same partner as their own country, and the template "
        "gives no different screen, so what distinguished the two screens is not documented."
        if key == "us"
        else ""
    )
    uk = (
        " UK only: the paid arm (89 people, PAYMENT_MANIPULATION_W3 = 1) is not built; its "
        "screens stated the MU's cash value through the template's placeholders ('Each monetary "
        "unit is $$ cents', 'earn up to $$ dollars'), and the UK wording (the paper gives "
        "'$2.03') was not deposited. This recipe holds the hypothetical arm."
        if key == "uk"
        else ""
    )
    return (
        f"{PAPER}\n\nGENERATED by scripts/gen_osf_r8kwt.py; every judgement is in its docstring.\n\n"
        f"Nielsen online panel, wave 3, {label}: {people} people, every one of their trust-game "
        "decisions (role "
        + (
            "TRUST PERSON: amount sent and amount expected back"
            if role == "send"
            else "RETURN PERSON: amount returned for each of 1-5 MU sent, strategy method"
        )
        + "). The partner varies within person, one row per decision, in a random order not "
        "recorded and never stated." + uk + us + "\n\n"
        "TEXT. Word-for-word from Translations/Materials_english.docx, the English template "
        "(translator item numbers stripped, typography normalised). Its own country is Italy; "
        "where it names the respondent's own country the row reads '" + FILL + "' (added "
        "words, ours; the spelling each country's screen used is not in the deposit). The "
        "stakes are the consent form's [no payment condition] text, and 'earn [money]/[Monetary "
        "Units]' is filled 'Monetary Units' from the same branch. Left out: the rest of the "
        "consent form, 'The countries are listed below.' (a map picture), the paid-only MU "
        "value, the comprehension questions (all answered correctly), widget instructions, the "
        "role diagram and the flags. Each partner screen's thought bubble is quoted after one "
        "line of ours, 'The picture on the screen showed the RETURN PERSON (TRUST PERSON) "
        "thinking:'; the stranger's screens have no bubble.\n\n"
        "PERSONA. gender (newGENDER), age (Age_W2), social_value_orientation (SVO_type, proself "
        "or prosocial), country_of_residence (the .sav's Country label)."
    )


def recipe(key: str, role: str) -> dict[str, Any]:
    arms = []
    for i, code in enumerate(conditions_for(key)):
        _, partner, knowledge = CONDITIONS[code]
        arms.append(
            {
                "raw_values": {"partner": code},
                "condition_num": i,
                "factors": {"partner": partner, "partner_knows": knowledge},
                "text": situation(role, partner, knowledge),
            }
        )
    if role == "send":
        outcomes = [
            {"var": "trust", "task_num": 0, "question": TRUST_Q, "scale": {"min": 0, "max": 5}},
            {
                "var": "expectations",
                "task_num": 1,
                "question": f"{EXPECT_HEAD}\n{EXPECT_Q}",
                "scale": {"min": 0, "max": 15},
            },
        ]
        top = 15
    else:
        outcomes = [
            {
                "var": f"return_{k}",
                "task_num": k - 1,
                "question": tw_question(k),
                "scale": {"min": 0, "max": 3 * k},
            }
            for k in range(1, 6)
        ]
        top = 15
    return {
        "study_id": STUDY_ID,
        "experiment": f"{key}_{role}",
        "source": "osf",
        "title": TITLES[role].format(where=WHERE[key]),
        "data_file": f"{STUDY_ID}_{key}.csv",
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes(key, role),
        "condition": {
            "source_vars": ["partner"],
            "factors": ["partner", "partner_knows"],
            "considered_and_rejected": {
                "payment": "The UK/South Korea paid vs hypothetical manipulation. Only the "
                "hypothetical arm is built (the paid arm's MU value was a placeholder in the "
                "deposited template), so it does not vary here.",
                "decision_order": "The 14 decisions were randomised per person and the order "
                "was not recorded; no row states a position.",
            },
            "shared_context": shared_context(),
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(top + 1)},
        "missing_codes": [],
        "persona_map": {
            "gender": "gender",
            "age": "age",
            "social_value_orientation": "social_value_orientation",
            "country_of_residence": "country_of_residence",
        },
    }


def recipe_path(key: str, role: str) -> Path:
    return RECIPES / f"{STUDY_ID}_{key}_{role}.yaml"


def render(key: str, role: str) -> str:
    return yaml.safe_dump(recipe(key, role), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        for key in COUNTRIES:
            data = code_country(key)
            path = RAW / f"{STUDY_ID}_{key}.csv"
            data.to_csv(path, index=False)
            print(
                f"wrote {path.relative_to(REPO)} ({data['pid'].nunique()} people, {len(data)} decisions)"
            )
        return 0
    bad = 0
    for key in COUNTRIES:
        for role in ("send", "return"):
            text, path = render(key, role), recipe_path(key, role)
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
