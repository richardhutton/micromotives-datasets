#!/usr/bin/env python3
"""Write recipes/osf_hqnkr.yaml: how a COVID-19 vaccine's blood-clot risk is framed (a 'very low
risk' label, a comparison with road deaths or COVID-19 deaths, given in absolute or relative
terms) and whether UK adults would take the vaccine and how safe they think it is.

    uv run python -I scripts/gen_osf_hqnkr.py --prep    # check the files and write the coded CSV
    uv run python -I scripts/gen_osf_hqnkr.py           # write the recipe
    uv run python -I scripts/gen_osf_hqnkr.py --check   # exit 1 if the recipe differs

Sudharsanan N, Favaretti C, Hachaturyan V, Bärnighausen T & Vandormael A, "Effects of
side-effect risk framing strategies on COVID-19 vaccine intentions: a randomized controlled
trial", eLife 11: e78765 (2022), doi:10.7554/eLife.78765 (CC BY 4.0; PMC9381035). Data and
code: OSF hqnkr. Heidelberg Institute of Global Health, Heidelberg University; Prolific
participants in the US and the UK, run on Gorilla, July to October 2021 (99% between 30 July
and 10 August); registered DRKS00025551, protocol and analysis plan in Trials 22: 592 (2021).

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/osf_hqnkr/, gitignored; OSF and eLife, 18 Dec 2026)
  public_data.csv     the whole deposit's data: one row per person, 8,998 people (4,502 US,
                      4,496 UK), ten columns: labeled, comparison, relative_risk,
                      vaccine_willingness (the answer's own text), vaccine_safety, education,
                      country, vaccine_yes, female, age. No participant id; no other column.
  manuscript_code.R   the authors' analysis script (fixes the codes, below).
  article.xml, article.txt  the eLife article (elifesciences/elife-article-xml, v1).
  app1-fig4.jpg       Appendix 1, figure 4: "Screenshots of each experimental arm for UK
                      participants. Note that we have labeled the arms for the figure, but
                      participants were not shown this label."
  app1-fig1.jpg       Appendix 1, figure 1: "Screenshots of the online, Gorilla-based,
                      experiment content for 2 of the 10 possible experimental combinations":
                      two whole US pages, stimulus and both questions with their answer options.
  fig2.jpg, fig3.jpg  the article's figures 2 and 3 (the answer key, below).
The OSF node has no child components, no wiki and no other files.

LICENCE. The OSF node hqnkr states none (node_license empty; OSF API, read 18 Dec 2026). A
missing licence does not block a build (rich, 9 Nov 2026). The article is CC BY 4.0.

THE AUTHORITY ON THE WORDS. No questionnaire file is deposited. The authority is the
authors' screenshots of the fielded Gorilla pages, which are the instrument itself rather than
a quotation of it: Appendix 1 figure 4 shows each of the ten UK arms, and the caption says
the only thing not shown to participants is the "Arm n" heading. Transcribed word-for-word
from the figure (read at 2x, 18 Dec 2026). The second paragraph is set in italics on screen;
italics are typography and are not kept. The paragraph break between the two paragraphs is
lost in the row (shared_context and arm text are joined with a space).
  Kept as shown: "With regards to", "1/4th", "1/108th", and the one word that differs between
  the two relative road-death arms: arm 3 (no label) says "almost 1/4th", arm 8 (label) says
  "nearly 1/4th". That is what each arm's screenshot shows, so each arm carries its own word.
The UK screenshots are cropped to the stimulus. The questions are transcribed from Appendix 1
figure 1, whose two whole pages are US arms (the stimulus names the FDA and "Americans"); the
two questions name no country, and the article's Methods quote the first ("Would you take this
vaccine if it were made available to you?") and give the second's ends ("1 (extremely unsafe)
to 10 (extremely safe)") for the whole sample, so the UK pages are taken to ask them in the
same words. This is the build's riskiest judgement and is recorded in notes.
Not carried: the setup screen before the stimulus, which told participants "that we are going
to show them information on a hypothetical future COVID-19 vaccine" (the article's paraphrase;
its words are not deposited), and the demographic questions before it.

THE DESIGN (asserted in prep)
Between people, three factors randomised independently, stratified by country (Methods,
"Randomization and blinding"): label (labeled 0/1: "(very low risk)" after the rate or not),
comparison (0 none, 1 motor-vehicle deaths, 2 COVID-19 deaths) and, for those with a
comparison, framing (relative_risk 0 absolute, 1 relative; blank when there is no
comparison). Ten arms, numbered as the figure numbers them:
  arm 1-5 no label, arm 6-10 label; within each, none, road absolute, road relative, COVID
  absolute, COVID relative.
The codes are fixed by the authors' script and reproduced numbers: label_mv is
"labeled == 1 & comparison == 1" ("individuals who have received both a comparison to
motor-vehicle mortality and a risk label"), so comparison 1 is road deaths; and the
reproduced effects (below) have the article's signs only with comparison 1 = road, 2 = COVID
and relative_risk 1 = relative. relative_risk is blank exactly when comparison is 0.

WHO IS BUILT. The 4,496 people with country "UK" (the recorded column; the article's Table 1
gives 4,496 for the United Kingdom). The UK arm counts are 751 for each arm without a
comparison and 373-376 for the eight with one (asserted in the tests); the article prints counts
for both countries together only (Tables 2-4, Appendix 1 figure 2, reproduced in the tests).
Every UK person answered both questions (no blanks in the file).

OUTCOMES (one page, the stimulus then both questions; neither order is said to vary)
  0 willingness  vaccine_willingness, held as the answer's text: "Would you take this vaccine
                 if it were made available to you (even if you have already been vaccinated,
                 please answer as if you were not yet vaccinated)?" Four options, shown in
                 this order: Yes, Unsure - leaning towards yes, Unsure - leaning towards no,
                 No; coded 1-4 in that order. OURS: the four options are listed under the
                 question, numbered with their codes, as other recipes list shown options.
                 The underlining of "please answer as if you were not yet vaccinated" is
                 typography. The authors' vaccine_yes equals "Yes" for every person
                 (asserted).
  1 safety       vaccine_safety: "How safe do you think this vaccine is, on a scale of 1
                 (=Extremely unsafe) to 10 (=Extremely safe)?" 1-10, ends "Extremely unsafe"
                 and "Extremely safe" (the labels printed beside the buttons).

PERSONA (all asked before the stimulus; none names the manipulation)
  - gender <- female: 1 Female, 0 Male or other. The article's Table 1 (UK) has Female 2,216,
    Male 2,236 and Other 44; female is 1 for exactly 2,216 and 0 for 2,280 = 2,236 + 44. The
    deposit merges male and other, so the merged label stays merged.
  - age <- age, in years. One UK person has 0, which no adult can be: left blank. Table 1's
    UK bands (18-30 1,859, 30-45 1,531, 45-60 776, 60+ 330) are matched by ages below 30, 30-44,
    45-59 and 60 or over with the 0 counted in the first, as the authors' banding evidently did.
  - education_level <- education: codes 1-5 are Table 1's five labels in order (UK counts 498,
    1,217, 1,014, 1,182, 585, each equal to one code's count). Table 1 uses one set of labels
    for both countries ("Some college" included); kept under its own name, not mapped to the
    education crosswalk, since what the UK question offered is not deposited.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls, and none were approved for this
build. Its four questions are answered from the files: the assignment is the three factor
columns (checked against the authors' script and the reproduced numbers); the persona is the
three above; there are no non-answer codes (the file holds no blanks or refusals in the built
columns); the stimulus holds no directives.

REFERENCE (tests/test_gen_osf_hqnkr.py). No UK-only effects are printed. The article's
full-sample numbers are reproduced from the deposit (both countries, as the article computes
them): Figure 2's average marginal effects on "Yes" (3.0, 2.4, 0.8, 1.3 points) and its
safety coefficients (0.11, 0.14, -0.02, 0.03), Appendix 1 table 1's no-covariate linear
probability effects (3.0, 2.4, 0.7, 1.3) and Table 5's 6.1 points for both strategies against
neither (n = 3,002, control mean 63%), and Figure 3's UK-vs-US interactions in log odds (0.10,
-0.06, 0.07, -0.03), which are the only UK-specific numbers the article gives. From the
BUILT rows: the UK persona counts equal Table 1, and every UK answer equals the deposit's.
"""

from __future__ import annotations

import argparse
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_hqnkr"
RAW = REPO / "data" / "raw" / STUDY_ID
DATA = "public_data.csv"
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"
N_ALL, N_UK = 8998, 4496

LICENCE = (
    "None stated: the OSF project hqnkr has no licence (node_license empty; OSF API, read 18 "
    "Dec 2026). The article (eLife 2022;11:e78765) is CC BY 4.0; that covers the paper, not "
    "the data. A missing licence does not block a build (rich, 9 Nov 2026)."
)
PAPER = (
    'Sudharsanan N, Favaretti C, Hachaturyan V, Bärnighausen T & Vandormael A, "Effects of '
    "side-effect risk framing strategies on COVID-19 vaccine intentions: a randomized "
    'controlled trial", eLife 11: e78765 (2022), doi:10.7554/eLife.78765. Data and code: OSF '
    "hqnkr."
)

# --- the texts (Appendix 1 figure 4, the UK screenshots) ------------------------------------
SHARED = (
    "The Medicines and Healthcare products Regulatory Agency (MHRA) has just approved a new "
    "COVID-19 vaccine. Based on clinical trials, this vaccine is 95% effective against "
    "infection from SARS-CoV-2 (the virus that causes COVID-19), including against the Delta "
    "variant."
)
_RATE = "With regards to side effects, 1 out of 100,000 vaccinated individuals may develop serious blood clots"
_ROAD_ABS = (
    "As a reference, 2.6 out of every 100,000 individuals in the UK died in a motor vehicle "
    "accident based on data from the past year."
)
_COVID_ABS = (
    "As a reference, 108 out of every 100,000 unvaccinated individuals in the UK died of "
    "COVID-19 based on data from the past year."
)
_COVID_REL = (
    "As a reference, this is 1/108th of the risk of COVID-19 mortality among unvaccinated "
    "individuals in the UK based on data from the past year."
)


def _road_rel(word: str) -> str:
    return (
        f"As a reference, this is {word} 1/4th of the risk of dying in a motor vehicle accident "
        "based on data from the past year."
    )


def _arm(label: bool, comparison: str | None) -> str:
    head = _RATE + (" (very low risk)." if label else ".")
    return f"{head} {comparison}" if comparison else head


# arm -> (labeled, comparison, relative_risk or None, factors, text), as the figure numbers them.
ARMS: dict[int, tuple[int, int, int | None, dict[str, str], str]] = {
    1: (0, 0, None, {"label": "none", "comparison": "none", "framing": "none"}, _arm(False, None)),
    2: (0, 1, 0, {"label": "none", "comparison": "motor_vehicle", "framing": "absolute"},
        _arm(False, _ROAD_ABS)),
    3: (0, 1, 1, {"label": "none", "comparison": "motor_vehicle", "framing": "relative"},
        _arm(False, _road_rel("almost"))),
    4: (0, 2, 0, {"label": "none", "comparison": "covid19", "framing": "absolute"},
        _arm(False, _COVID_ABS)),
    5: (0, 2, 1, {"label": "none", "comparison": "covid19", "framing": "relative"},
        _arm(False, _COVID_REL)),
    6: (1, 0, None, {"label": "very_low_risk", "comparison": "none", "framing": "none"},
        _arm(True, None)),
    7: (1, 1, 0, {"label": "very_low_risk", "comparison": "motor_vehicle", "framing": "absolute"},
        _arm(True, _ROAD_ABS)),
    8: (1, 1, 1, {"label": "very_low_risk", "comparison": "motor_vehicle", "framing": "relative"},
        _arm(True, _road_rel("nearly"))),
    9: (1, 2, 0, {"label": "very_low_risk", "comparison": "covid19", "framing": "absolute"},
        _arm(True, _COVID_ABS)),
    10: (1, 2, 1, {"label": "very_low_risk", "comparison": "covid19", "framing": "relative"},
         _arm(True, _COVID_REL)),
}  # fmt: skip

# --- outcomes (Appendix 1 figure 1) ---------------------------------------------------------
WILLING_OPTIONS = ["Yes", "Unsure - leaning towards yes", "Unsure - leaning towards no", "No"]
WILLING_Q = (
    "Would you take this vaccine if it were made available to you (even if you have already "
    "been vaccinated, please answer as if you were not yet vaccinated)?"
)
SAFETY_Q = (
    "How safe do you think this vaccine is, on a scale of 1 (=Extremely unsafe) to 10 "
    "(=Extremely safe)?"
)
OUTCOMES: list[dict[str, Any]] = [
    {
        "var": "willingness",
        "question": WILLING_Q
        + "\n"
        + "\n".join(f"({i}) {o}" for i, o in enumerate(WILLING_OPTIONS, start=1)),
        "scale": (1, 4, WILLING_OPTIONS[0], WILLING_OPTIONS[-1]),
    },
    {"var": "safety", "question": SAFETY_Q, "scale": (1, 10, "Extremely unsafe", "Extremely safe")},
]

# --- persona (the article's Table 1, United Kingdom) ----------------------------------------
GENDER = {1: "Female", 0: "Male or other"}
EDUCATION = {
    1: "Less than secondary education",
    2: "Completed secondary education",
    3: "Some college",
    4: "Bachelor's degree",
    5: "More than bachelor's degree",
}
TABLE1_UK = {
    "gender": {"Female": 2216, "Male or other": 2236 + 44},
    "education_level": {
        "Less than secondary education": 498,
        "Completed secondary education": 1217,
        "Some college": 1014,
        "Bachelor's degree": 1182,
        "More than bachelor's degree": 585,
    },
    # age bands: (lo, hi) -> n, hi exclusive; the one recorded 0 counted in the first.
    "age": {(0, 30): 1859, (30, 45): 1531, (45, 60): 776, (60, 200): 330},
}


# --- the data --------------------------------------------------------------------------------
@cache
def raw() -> pd.DataFrame:
    d = pd.read_csv(RAW / DATA)
    assert len(d) == N_ALL and d["country"].value_counts().to_dict() == {"USA": 4502, "UK": 4496}
    return d


def arm_of(d: pd.DataFrame) -> pd.Series:
    """The figure's arm number from the three factor columns; every person gets exactly one."""
    rel = d["relative_risk"]
    assert rel.isna().eq(d["comparison"].eq(0)).all()
    arm = pd.Series(pd.NA, index=d.index, dtype="Int64")
    for n, (lab, comp, r, _f, _t) in ARMS.items():
        hit = d["labeled"].eq(lab) & d["comparison"].eq(comp)
        hit &= rel.isna() if r is None else rel.eq(r)
        assert arm[hit].isna().all()
        arm[hit] = n
    assert arm.notna().all()
    return arm


def prep() -> pd.DataFrame:
    d = raw()
    assert (d["vaccine_willingness"].eq("Yes") == d["vaccine_yes"].eq(1)).all()
    uk = d[d["country"].eq("UK")]
    assert len(uk) == N_UK
    out = pd.DataFrame({"pid": "r" + uk.index.astype(str)}, index=uk.index)
    out["arm"] = arm_of(uk)
    assert set(uk["vaccine_willingness"]) == set(WILLING_OPTIONS)
    out["willingness"] = uk["vaccine_willingness"].map(
        {o: i for i, o in enumerate(WILLING_OPTIONS, start=1)}
    )
    s = uk["vaccine_safety"]
    assert s.between(1, 10).all() and (s % 1 == 0).all()
    out["safety"] = s.astype(int)
    assert set(uk["female"]) == set(GENDER) and set(uk["education"]) == set(EDUCATION)
    out["gender"] = uk["female"].map(GENDER)
    out["education_level"] = uk["education"].map(EDUCATION)
    age = uk["age"].astype("Int64")
    assert age.lt(18).sum() == 1 and age.min() == 0  # the one impossible age
    out["age"] = age.where(age.ge(18))
    for field in ("gender", "education_level"):
        assert out[field].value_counts().to_dict() == TABLE1_UK[field], field
    for (lo, hi), n in TABLE1_UK["age"].items():
        assert int(age.ge(lo).mul(age.lt(hi)).sum()) == n, (lo, hi)
    return out.reset_index(drop=True)


# --- the recipe ------------------------------------------------------------------------------
def recipe() -> dict[str, Any]:
    arms = [
        {"raw": n, "condition_num": n - 1, "factors": f, "text": t}
        for n, (_l, _c, _r, f, t) in ARMS.items()
    ]
    rejected = {
        "country USA": "the 4,502 US participants saw an FDA version with US figures (12 out "
        "of every 100,000 Americans, CDC data); this recipe is the UK subset",
        "vaccine_yes": "the authors' yes/other split of willingness, already carried in full",
        "setup screen": "the screen before the stimulus said the vaccine was hypothetical; "
        "only the article's paraphrase of it exists, so it is not carried",
    }
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_osf_hqnkr.py; every judgement is in its docstring.

Heidelberg Institute of Global Health, Heidelberg University. Prolific participants in the UK
(and the US, not built), run on Gorilla, 30 July to 10 August 2021 for 99% of them and to 4
October 2021 for the rest. 4,496 UK people, the article's UK sample (Table 1).

THE EXPERIMENT. One page: an MHRA approval of a new COVID-19 vaccine, 95% effective, and its
risk of serious blood clots, 1 in 100,000. Three factors between people: a "(very low risk)"
label or not; no comparison, a comparison with UK road deaths or with UK COVID-19 deaths among
the unvaccinated; and, with a comparison, absolute ("2.6 out of every 100,000") or relative
("almost 1/4th of the risk") framing. Ten arms.

WORDS. No questionnaire is deposited. The arm texts are transcribed word-for-word from the
authors' screenshots of every UK arm (eLife Appendix 1 figure 4; the "Arm n" headings were not
shown). Arm 3 reads "almost 1/4th" and arm 8 "nearly 1/4th", as the screenshots show. The two
questions and the four willingness options come from the screenshots of two whole pages
(Appendix 1 figure 1), which are US arms; the questions name no country and the article quotes
them for the whole sample, so the UK wording is taken to be the same. OURS: the numbered list
of the four options under the willingness question ("(1) Yes" to "(4) No"; the screen showed
them in that order without numbers). The italics of the second paragraph and the underlining in
the willingness question are typography, not kept; the paragraph break becomes a space. Not
carried: the setup screen saying the vaccine was hypothetical (paraphrased in the article only).

ASSIGNMENT. labeled, comparison (1 road deaths, 2 COVID-19 deaths) and relative_risk (1
relative; blank without a comparison), combined into the figure's arm number. Fixed by the
authors' script (label_mv = labeled 1 and comparison 1) and by reproducing the article's
effects with their signs.

OUTCOMES. Would you take this vaccine (Yes, Unsure - leaning towards yes, Unsure - leaning
towards no, No; 1-4 in the order shown) and how safe it is (1-10).

PERSONA. Gender (female 1 Female, 0 "Male or other": the deposit merges Table 1's Male and
Other), age in years (one recorded 0 left blank) and education (Table 1's five labels; codes
fixed by Table 1's UK counts).

Checked (tests/test_gen_osf_hqnkr.py): the article's Figure 2, Figure 3, Table 5 and Appendix 1
table 1 reproduced from the deposit on the full sample, as the article computes them (no UK-only
effects are printed beyond Figure 3's UK-vs-US interactions, also reproduced); Table 1's UK
counts and the deposit's UK answers from the built rows."""
    outcomes = []
    for i, o in enumerate(OUTCOMES):
        lo, hi, lo_lab, hi_lab = o["scale"]
        outcomes.append(
            {
                "var": o["var"],
                "task_num": i,
                "question": o["question"],
                "scale": {"min": lo, "max": hi, "min_label": lo_lab, "max_label": hi_lab},
            }
        )
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "title": (
            "A new COVID-19 vaccine's blood-clot risk, with or without a 'very low risk' label "
            "and with no comparison or a comparison with UK road deaths or COVID-19 deaths, "
            "absolute or relative: would you take it, and how safe is it (Prolific, UK, "
            "July-October 2021)"
        ),
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_var": "arm",
            "shared_context": SHARED,
            "factors": ["label", "comparison", "framing"],
            "considered_and_rejected": rejected,
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(1, 11)},
        "missing_codes": [],
        "persona_map": {"gender": "gender", "age": "age", "education_level": "education_level"},
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        prep().to_csv(RAW / DATA_FILE, index=False)
        print(f"wrote {(RAW / DATA_FILE).relative_to(REPO)}")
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
