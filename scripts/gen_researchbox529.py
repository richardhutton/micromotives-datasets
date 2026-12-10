#!/usr/bin/env python3
"""Write recipes/researchbox529_reader.yaml: readers rate other people's recommendations.

ResearchBox 529, "The objectivity illusion and online reviews" (https://researchbox.org/529),
Janina Steinmetz, City, University of London (the pre-registrations and the consent screen).
No paper in the deposit, and none is cited here. CC BY 4.0 ("All content posted to ResearchBox
is under a CC By 4.0 License", the ResearchBox terms every box carries). MTurk samples,
2021-2022 (the pre-registrations).

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

THE DEPOSIT. Three studies, four surveys, each a Qualtrics Word export (.docx, no .qsf), an
SPSS file with a codebook, SPSS syntax and an AsPredicted pre-registration:
- Study 1 (#85856), in two waves. Wave 1, "Reviewer": people look at posts from four
  Instagram accounts, pick one to recommend to other MTurk workers, write the recommendation,
  rate how persuasive it is, then answer the 11-item objectivism scale. Wave 2, "Reader":
  new people read ten recommendations drawn at random from the 162 that wave 1 wrote, rate
  each one's persuasiveness and its writer's likeability, then pick an account to see.
- Study 2 (#90067): the objectivism scale, then a review of Chocolate M&Ms, then how
  persuasive it is and whether it may be shown to others.
- Study S1 (#82439): the objectivism scale, then a negative review of a product the person
  disliked, then how persuasive and how objective it is.

WHAT IS BUILT: reader, the Reader wave of Study 1. It is the only randomised design in the
box: "Each participant will read 10 randomly selected reviews out of a set of 162" (the
pre-registration). The stimulus is another participant's recommendation, shown word-for-word.
It is in the deposit three times over and all three agree, for all 162 (asserted, after
typography): the Reader .docx's question text (the wording authority), the Reader .sav's
variable labels, and the Reviewer .sav's free-text answer Q14 for the reviewer whose
review_number is the question's number. So each condition is text a real person wrote,
assigned to a real reader in the data. Each recommendation's account in its header is the
account that reviewer chose (Q22, asserted; the header spells @lizzie.bear as @lizziebear 4
times, kept word-for-word).

THE ASSIGNMENT. The block's display-order columns (productrecommendation_DO_R1 .. _R162) give
each recommendation's position, 1-10, for the ten a person was shown and are blank for the
other 152; the authors' own syntax reads them the same way (`productrecommendation_DO_Rk <
11`). Every person has exactly ten positions or none (asserted), and no rating is filled for
a recommendation the person was not shown (asserted).

ORDER, AND WHY ONLY THE FIRST RECOMMENDATION IS BUILT. The ten were shown in a random order
that IS recorded. CONVENTIONS ("Repeated measures within one block"): a later screen's row is
everything shown in the block up to and including its own screen, in that respondent's order;
and rich's ruling on researchbox196 (recorded orders become factors and are rendered) built
only the first position where narrating the rest would make close to one condition per
person. Here a row for position k would carry k-1 other people's recommendations and their
rating screens, about 1,800 near-unique conditions. So one recommendation per person is
built: the one at position 1, which only the instructions precede. Not built: positions 2-10
(counted in the notes). Only the recommendations someone saw first are declared as arms (QC
warns on a declared arm with no rows): 111 of the 162, as 110 arms, because R82 and R124 are
the same words ("Recommendation for @lizzie.bear: These dogs are so beautiful", written by two
reviewers) and so one condition, one arm keyed on both codes. Which of their two columns is
which is decided by the export's column order, R1 .. R162 for every other recommendation
(asserted), and the authors' own per-review means confirm it (the test).

THE SCREEN. The instructions (Q14) are the shared context, word-for-word: what the four
accounts are, that other MTurk workers wrote the recommendations, that the reader will choose
an account afterwards. Then the recommendation, "Recommendation for @<account>:" and the
text, which is the matrix question's own text; the arm is that, word-for-word. Its two
statements are the outcomes, 1 = not at all to 7 = extremely (the .sav's value labels; middle
points unlabelled; the .docx agrees): "How persuasive do you think this recommendation is?"
and "How relatable/likeable do you think the writer of this recommendation is?". Both are on
the same screen, so neither row narrates the other. Typography: line breaks and runs of
spaces become one space (the .docx and .sav break the header from the text in some
recommendations and not others), curly quotes straightened. No words added.

US WORDING, FLAGGED. The instructions say "other MTurkers" (Amazon Mechanical Turk, a US
crowd-work platform); the accounts and recommendations are not US-specific.

PICTURES. The Word export drops pictures without trace: the Reviewer's account choice (Q22)
shows only "@poorlydrawnlines (1)" in its .docx while its .sav display-order labels hold each
choice's <img> tag, and the post pages (Q25 .. Q47, Q185 .. Q231) are empty. So the .docx
cannot prove a recommendation screen had no picture. What the deposit does show: every
drawing in the Reader .docx is a Qualtrics icon (recode, randomisation, validation;
asserted), the recommendation questions' .sav labels are text only, the Reader's own account
choice (Q21) has text-only display-order labels where the Reviewer's carried <img>, and the
pre-registration describes reading reviews. The posts readers looked at come after both
ratings and after the choice, and are not part of any built row.

NOT BUILT.
- Reader Q21 (which account to see posts from): asked after all ten recommendations, so its
  condition is a person's own ten in their order, not expressible as arms.
- The Reviewer wave: the stimulus is the four accounts' posts, pictures not in the deposit;
  every question follows them, and the ratings (Q15, Q48, Q16_1, Q51) are of the person's own
  recommendation, which a row could carry only by narrating their own earlier answer.
- Study 2 and Study S1: correlational, as both pre-registrations say ("No between-
  participants conditions"). Their predictor, the objectivism scale, is a measured
  individual difference (not built as an outcome, as researchbox108's culture items and
  researchbox4018's Pay_Freq); everything else rates the person's own free-text review (S1's
  persuasive, Q18-Q21; Study 2's persuasive and Q16, share my review or not), which a row
  could carry only by narrating their own earlier answer. Study 2's Q15 (ever had Chocolate
  M&Ms) is the authors' exclusion screen.
- Free text everywhere, consent, the captcha, completion codes.

EXCLUSIONS. None pre-registered ("No exclusions or outliers"). The deposit's 215 rows have
the authors' two test rows already removed (their syntax: "delete 2 test trials (age =
999)"; no age 999 is left, asserted). Every person with an answer at position 1 is kept,
finished or not: 203 of the 207 who reached the block and were assigned ten recommendations
(the other 4 answered nothing at position 1).

PERSONA. Age (typed; 20-71 here, asserted within 18-100) and gender, labels from the .sav's
own value labels (Male, Female, Other). Four people stopped after the block, before the
demographics; their rows are kept with no persona (8 rows). Jev (scripts/recipe_prep.py) was not run: this build
was briefed to make no paid API calls, and the three questions it asks have no live
alternative here (the assignment is the display-order columns, asserted mechanically; the
persona is two plainly labelled questions; no value label is a non-answer).

    uv run python scripts/gen_researchbox529.py --prep   # code the data
    uv run python scripts/gen_researchbox529.py          # write the recipe
    uv run python scripts/gen_researchbox529.py --check  # exit 1 if the recipe differs
"""

from __future__ import annotations

import argparse
import html
import re
import zipfile
from collections import Counter
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "researchbox529"
RAW = REPO / "data" / "raw" / STUDY_ID
BOX = RAW / "ResearchBox 529"
MATERIALS = BOX / "Materials"
DATA = BOX / "Data"
RECIPES = REPO / "recipes"
READER_DOCX = MATERIALS / "Instagram_study_Reader_85856.docx"
READER_SAV = DATA / "Instagram+study+Reader #85856.sav"
REVIEWER_SAV = DATA / "Instagram+study+Reviewer.sav"
LICENCE = (
    'CC BY 4.0: "All content posted to ResearchBox is under a CC By 4.0 License" (ResearchBox '
    "terms, carried by every box; box page https://researchbox.org/529)."
)
SOURCE = (
    'ResearchBox 529, "The objectivity illusion and online reviews" (https://researchbox.org/'
    "529), Janina Steinmetz, City, University of London. Study 1, wave 2 (Reader), "
    "pre-registered 21 Jan 2022, AsPredicted #85856."
)
N_RECOMMENDATIONS = 162
SHOWN = 10
ACCOUNTS = {1: "poorlydrawnlines", 2: "artbymoga", 3: "lizzie.bear", 4: "buzzfeedparents"}
ICONS = {
    "WordQuestionRecodeOptions.png",
    "WordQuestionRandomization.png",
    "WordQuestionValidation.png",
}

# ---------------------------------------------------------------------------
# Text
# ---------------------------------------------------------------------------

_TYPO = {"\xa0": " ", "​": "", "’": "'", "‘": "'", "“": '"', "”": '"'}


def norm(raw: str) -> str:
    """One line of plain text. Typography only: quotes straightened, whitespace collapsed."""
    s = raw or ""
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


@cache
def docx_xml(path: Path) -> str:
    return zipfile.ZipFile(path).read("word/document.xml").decode("utf8")


def paragraphs(path: Path) -> list[str]:
    """The .docx's paragraphs as text; a line break or tab inside one becomes a space."""
    out = []
    for para in re.findall(r"<w:p[ >].*?</w:p>", docx_xml(path), flags=re.S):
        para = re.sub(r"<w:br/>|<w:tab/>|<w:cr/>", "<w:t> </w:t>", para)
        out.append(html.unescape("".join(re.findall(r"<w:t(?:\s[^>]*)?>(.*?)</w:t>", para))))
    return out


def drawings(path: Path) -> Counter[str]:
    return Counter(re.findall(r'<wp:docPr [^>]*name="([^"]+)"', docx_xml(path)))


# ---------------------------------------------------------------------------
# The Reader questionnaire
# ---------------------------------------------------------------------------

PERSUASIVE = "How persuasive do you think this recommendation is?"
LIKEABLE = "How relatable/likeable do you think the writer of this recommendation is?"
SCALE = (1, 7, "not at all", "extremely")


@dataclass
class Recommendation:
    number: int  # R1 .. R162: the question's name, the DO column's and the review_number
    account: str  # as the header spells it
    text: str  # "Recommendation for @<account>: <text>", as shown


def recommendations() -> dict[int, Recommendation]:
    """The block's 162 questions, read from the .docx, with their statements and scale."""
    paras = [norm(p) for p in paragraphs(READER_DOCX)]
    start = paras.index("Start of Block: product recommendation")
    end = paras.index("End of Block: product recommendation")
    block = [p for p in paras[start + 1 : end] if p]
    out: dict[int, Recommendation] = {}
    i = 0
    while i < len(block):
        m = re.fullmatch(r"R(\d+) (Recommendation for @([^:]+):) ?(.*)", block[i])
        assert m, block[i][:80]
        k, head, account, body = int(m[1]), m[2], m[3], m[4]
        assert body, k
        rest = block[i + 1 : i + 10]
        assert rest[0] == "not at all (1)" and rest[6] == "extremely (7)", (k, rest)
        assert [r.strip() for r in rest[1:6]] == [f"({n})" for n in range(2, 7)], (k, rest)
        tag = "R1" if k <= 5 else "R6"  # the export tags the .docx prints, as the .sav has
        assert rest[7] == f"{PERSUASIVE} ({tag}_1)", (k, rest[7])
        assert rest[8] == f"{LIKEABLE} ({tag}_2)", (k, rest[8])
        out[k] = Recommendation(k, account, f"{head} {body}")
        i += 10
    assert sorted(out) == list(range(1, N_RECOMMENDATIONS + 1))
    return out


INSTRUCTIONS_TAG = "Q14 "


def instructions() -> str:
    """Q14, the instructions screen before the block, word-for-word."""
    paras = [norm(p) for p in paragraphs(READER_DOCX)]
    start = paras.index("Start of Block: instructions")
    end = paras.index("End of Block: instructions")
    block = [p for p in paras[start + 1 : end] if p]
    assert block[1] == (
        "Q18 Please go ahead to the next page to read the recommendations. Please read them "
        "carefully!"
    ), block[1]  # survey mechanics, not built
    assert len(block) == 2 and block[0].startswith(INSTRUCTIONS_TAG)
    return block[0][len(INSTRUCTIONS_TAG) :]


def check_pictures() -> None:
    """Every drawing in the Reader .docx is a Qualtrics question icon, not a stimulus."""
    names = drawings(READER_DOCX)
    assert set(names) <= ICONS, names


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


@cache
def _reader() -> tuple[pd.DataFrame, Any]:
    return pyreadstat.read_sav(str(READER_SAV))


def reader() -> pd.DataFrame:
    """The Reader file as it is, with each person's row number (1-based) as `row`."""
    df = _reader()[0].copy()
    df.insert(0, "row", range(1, len(df) + 1))
    return df


def rating_columns() -> dict[int, tuple[str, str]]:
    """Recommendation number -> its (persuasive, likeable) columns, tied by the label text.

    SPSS renamed the repeated export tags (R1_1, R1_1.0 .. R6_1.4B), so the column's own
    label, the recommendation's words and then the statement, is what ties it to R1 .. R162.
    """
    meta = _reader()[1]
    labels = meta.column_names_to_labels
    cols = [c for c in meta.column_names if re.fullmatch(r"R[16]_[12](\.\w+)?", c)]
    assert len(cols) == 2 * N_RECOMMENDATIONS
    recs = recommendations()
    by_text: dict[str, list[int]] = {}
    for k, r in recs.items():
        by_text.setdefault(norm(r.text).replace(": ", ":"), []).append(k)
    out: dict[int, tuple[str, str]] = {}
    for p, q in zip(cols[0::2], cols[1::2], strict=True):
        lp, lq = norm(labels[p]), norm(labels[q])
        assert lp.endswith(f" - {PERSUASIVE}") and lq.endswith(f" - {LIKEABLE}"), (p, q)
        stem = lp[: -len(f" - {PERSUASIVE}")]
        assert stem == lq[: -len(f" - {LIKEABLE}")], (p, q)
        # two recommendations share their words (R82, R124): the export's order decides
        k = by_text[stem.replace(": ", ":")].pop(0)
        out[k] = (p, q)
        for c in (p, q):
            assert meta.variable_value_labels[c] == {
                1.0: SCALE[2],
                **{float(n): "" for n in range(2, 7)},
                7.0: SCALE[3],
            }, c
    assert sorted(out) == list(range(1, N_RECOMMENDATIONS + 1))
    assert list(out) == sorted(out)  # the export's column order is R1 .. R162
    return out


def positions() -> pd.DataFrame:
    """Display position (1-10) of each recommendation for each person; blank if not shown."""
    df = reader()
    cols = {k: f"productrecommendation_DO_R{k}" for k in range(1, N_RECOMMENDATIONS + 1)}
    pos = df[list(cols.values())].set_axis(list(cols), axis=1)
    shown = pos.notna().sum(axis=1)
    assert set(shown) == {0, SHOWN}, Counter(shown)
    for _, row in pos[shown == SHOWN].iterrows():
        assert sorted(row.dropna().astype(int)) == list(range(1, SHOWN + 1))
    return pos


def check_ties() -> None:
    """The Reader's words for R<k> are the Reviewer's own Q14 text for review_number k."""
    recs = recommendations()
    rv, _ = pyreadstat.read_sav(str(REVIEWER_SAV))
    rv = rv.dropna(subset=["review_number"])
    assert sorted(rv["review_number"].astype(int)) == list(range(1, N_RECOMMENDATIONS + 1))
    for _, r in rv.iterrows():
        rec = recs[int(r["review_number"])]
        assert rec.text.split(": ", 1)[1] == norm(r["Q14"]), rec.number
        assert rec.account.replace("lizziebear", "lizzie.bear") == ACCOUNTS[int(r["Q22"])]


AGE_RANGE = (18, 100)
N_ASSIGNED = 207


def prep() -> pd.DataFrame:
    """One coded row per person with an answer at position 1: arm, two answers, persona."""
    df = reader()
    meta = _reader()[1]
    assert not (df["Q9"] == 999).any()  # the authors' test rows are already gone
    cols = rating_columns()
    pos = positions()
    first = pos.eq(1).idxmax(axis=1).where(pos.eq(1).any(axis=1))
    assert first.notna().sum() == N_ASSIGNED
    # nothing is filled for a recommendation the person was not shown
    for k, (p, q) in cols.items():
        assert not (df[[p, q]].notna().any(axis=1) & pos[k].isna()).any(), k
    out = pd.DataFrame({"pid": [f"reader_{r}" for r in df["row"]], "arm": first})
    out["persuasive"] = [
        df.at[i, cols[int(k)][0]] if pd.notna(k) else None for i, k in first.items()
    ]
    out["likeable"] = [df.at[i, cols[int(k)][1]] if pd.notna(k) else None for i, k in first.items()]
    age = pd.to_numeric(df["Q9"], errors="coerce")
    assert age.dropna().between(*AGE_RANGE).all()
    out["age"] = age.astype("Int64")
    labels = meta.variable_value_labels["Q7"]
    out["gender"] = [labels[g] if pd.notna(g) else None for g in df["Q7"]]
    out = out[out[["persuasive", "likeable"]].notna().any(axis=1)].reset_index(drop=True)
    out["arm"] = out["arm"].astype(int)
    for c in ("persuasive", "likeable"):
        out[c] = out[c].astype("Int64")
        assert out[c].dropna().between(SCALE[0], SCALE[1]).all()
    return out


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------

DATA_FILE = f"{STUDY_ID}_reader.csv"
RECIPE = RECIPES / f"{STUDY_ID}_reader.yaml"


@dataclass
class ArmSpec:
    numbers: list[int]  # the recommendations showing these words (two share theirs)
    text: str


def arms() -> list[ArmSpec]:
    """The recommendations someone saw first, in R order; identical words are one arm."""
    recs = recommendations()
    seen = sorted(set(prep()["arm"]))
    out: dict[str, ArmSpec] = {}
    for k in seen:
        out.setdefault(recs[k].text, ArmSpec([], recs[k].text)).numbers.append(k)
    return list(out.values())


def recipe() -> dict[str, Any]:
    coded = prep()
    n_pos1 = int(coded["persuasive"].notna().sum())
    n_pos1_like = int(coded["likeable"].notna().sum())
    df, pos = reader(), positions()
    cols = rating_columns()
    not_built = sum(
        int((df[list(pq)].notna() & pos[[k]].gt(1).to_numpy()).sum().sum())
        for k, pq in cols.items()
    )
    chosen = arms()
    notes = (
        f"{SOURCE}\n\nGENERATED by scripts/gen_researchbox529.py; every judgement is in its "
        "docstring. Wave 1 people (the reviewers) each looked at four Instagram accounts and "
        "wrote a recommendation of one for other MTurk workers; 162 were shown in wave 2. "
        "Each wave 2 person read ten of the 162, drawn at random, in a random order that the "
        "deposit records (productrecommendation_DO_R1 .. _R162), and rated each one's "
        "persuasiveness and its writer's likeability on one screen. A row for a later "
        "position would have to narrate the earlier ones (CONVENTIONS, repeated measures "
        "within one block), so only the recommendation each person read first is built: "
        f"{len(coded)} people, {len(chosen)} recommendations. Not built: the {not_built:,} "
        "ratings at positions 2-10, and the account choice after the block (its condition is "
        "all ten recommendations).\n\nWording from Instagram_study_Reader_85856.docx: the "
        "instructions screen (Q14) word-for-word as shared context, then the recommendation "
        "question's own text, word-for-word (each is a real reviewer's words, identical to "
        "that reviewer's answer in Instagram+study+Reviewer.sav, review_number = the R "
        'number). The instructions say "MTurkers" (a US crowd-work platform). Dropped: the '
        'screen after the instructions ("Please go ahead to the next page ..."), survey '
        "mechanics. The two statements are the outcomes, 1 = not at all to 7 = extremely, as "
        "answered (middle points unlabelled). Typography normalised (line breaks and runs of "
        "spaces to one space, curly quotes straightened). No words added. Persona: age "
        "(typed) and gender, labels from the .sav's own value labels. "
        f"{n_pos1} persuasiveness and {n_pos1_like} likeability answers at position 1."
    )
    return {
        "study_id": STUDY_ID,
        "source": "researchbox",
        "experiment": "reader",
        "title": "Another MTurk worker's recommendation of one of four Instagram accounts: how "
        "persuasive is it, and how likeable is its writer? (Study 1, Reader wave)",
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_vars": ["arm"],
            "shared_context": instructions(),
            "factors": ["recommendation"],
            "arms": [
                {
                    "raw_values": {"arm": a.numbers[0] if len(a.numbers) == 1 else a.numbers},
                    "condition_num": i,
                    "factors": {"recommendation": "/".join(f"R{k}" for k in a.numbers)},
                    "text": a.text,
                }
                for i, a in enumerate(chosen)
            ],
        },
        "outcomes": [
            {
                "var": var,
                "task_num": t,
                "question": q,
                "scale": {
                    "min": SCALE[0],
                    "max": SCALE[1],
                    "min_label": SCALE[2],
                    "max_label": SCALE[3],
                },
            }
            for t, (var, q) in enumerate([("persuasive", PERSUASIVE), ("likeable", LIKEABLE)])
        ],
        "response_recode": {k: k for k in range(SCALE[0], SCALE[1] + 1)},
        "missing_codes": [],
        "persona_map": {"age": "age", "gender": "gender"},
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    check_pictures()
    check_ties()
    if args.prep:
        path = RAW / DATA_FILE
        prep().to_csv(path, index=False)
        print(f"wrote {path.relative_to(REPO)}")
        return 0
    text = render()
    if args.check:
        same = RECIPE.exists() and RECIPE.read_text() == text
        print(("matches " if same else "DIFFERS ") + RECIPE.name)
        return 0 if same else 1
    RECIPE.write_text(text)
    print(f"wrote {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
