#!/usr/bin/env python3
"""Write recipes/4nyuc.yaml (TESS 042 Vogler, sexual-orientation vignette) from the deposit.

A 2 (target gender) x 2 (target race) x 2 (behaviour) between-subjects vignette. Race and
gender are carried by the target's NAME, drawn per respondent from fifteen per race x
gender type (DOV_NAME, 1-60), so the name varies within each of the eight cells and is
kept as a factor: one arm is one name x one behaviour, 120 arms, each listing exactly
what that respondent read. The name list is the deposit's own DOV_NAME value labels; the
story and question wording are the fielded questionnaire's
(8041.038.042_Banaji__Vogler_v7clean.docx).

    uv run python scripts/gen_4nyuc.py           # compare with the recipe, exit 1 on a diff
    uv run python scripts/gen_4nyuc.py --write   # rewrite the recipe

Every judgement in the recipe is written in NOTES below; the recipe is never hand-edited.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
RECIPE = REPO / "recipes" / "4nyuc.yaml"
DATA = REPO / "data" / "raw" / "4nyuc" / "8041.042_TESS 042 Vogler.sav"

NOTES = """\
  TESS 042 (Stefan Vogler and Christopher Petsko, Northwestern University; NORC
  AmeriSpeak, project 8041.042), fielded in one omnibus with Banaji (TESS
  038), questionnaire dated 9 August 2019. The .sav has 3,010 rows, CaseId
  unique. Deposit OSF 4nyuc: VoglerS43.zip, whose six files sit loose in
  data/raw/4nyuc/ already (same names and sizes). "TESS Project
  Description.docx" is the proposal, not used for wording.
  Line citations: Q = 8041.038.042_Banaji__Vogler_v7clean.docx (textutil to
  .txt, 1-based). The .docx embeds two pictures (image1.png, image2.png), the
  NORC/AmeriSpeak cover logos; nothing in the experiment.
  This recipe is written by scripts/gen_4nyuc.py; edit the generator, never
  the recipe.

  OMNIBUS: every respondent first read one of three versions of Banaji's
  surgeon riddle (Q 428-556, assignment P_CONDITION, not in this file) and
  answered its questions; the Vogler block always followed (no block
  randomisation in Q). Another study's stimulus, not this design, and not
  rendered (as 3pcdm's Martin block).


  DESIGN

  P_GENDER (target gender: 1 Man 1,500, 2 Woman 1,510), P_RACE (target race:
  1 White 1,499, 2 Black 1,511) and P_BEHAV (1 Homosexual 1,543, 2
  Heterosexual 1,467) are all randomised preloads about the TARGET, not the
  respondent (P_GENDER is independent of the respondent's GENDER). Race and
  gender are shown only through the target's name: DOV_NAME is drawn from
  the fifteen names of the P_RACE x P_GENDER type (Q 411-421) and recorded
  1-60. In all 3,010 rows DOV_NAME's type agrees with P_RACE and P_GENDER.
  So one arm is one (DOV_NAME, P_BEHAV) pair, raw_values on all four
  variables; 120 arms, condition_num = 2 x (DOV_NAME - 1) + (P_BEHAV - 1).
  Factors: target_gender (man | woman), target_race (white | black),
  behaviour (same_sex | opposite_sex), name.
  NAMES come from the .sav's DOV_NAME value labels, which agree with Q's name
  table read by column. Both print "Jermaine" twice, as black-man name 45 and
  black-woman name 57 (Q's column D, row 12); the female-target story was
  shown under that name, so it is rendered as shown, with pronouns "her" and
  "she" (Q's condition 3/4 text).


  CONDITION TEXT

  shared_context: the last sentence of the STORYINTRO screen (Q 565), "We
  are interested in how you perceive people based on their life histories
  and behaviors."
  LEFT OUT from that screen: the IRB notice that Northwestern researchers will
  see the answers (Q 563; survey background, rule 25), and "On the next page
  you will see a short story, and then you will be asked to answer two
  questions about it." (survey mechanics and sequence, CONVENTIONS "Sequence
  signposting").
  Then the STORY screen word-for-word for the arm's target gender and
  behaviour (Q 571-585, conditions 1-4), with [DOV_NAME] filled by the drawn
  name. No other words added; typography unchanged.


  OUTCOMES (3 tasks)

  V1 (Q 590-597): three 0-100 sliders on one screen, one per orientation,
  with the name and the [he/she] fill resolved per arm.
  task 0  V1A, the heterosexual slider; task 1  V1B, homosexual; task 2  V1C,
  bisexual (Q's slider order; the .sav labels each [Heterosexual] /
  [Homosexual] / [Bisexual]).
  Each row's question is V1's stem and the ADDED sentence 'Report only your
  answer on the scale from "<name> is not <orientation>" to "<name> is
  <orientation>".', quoting that slider's own end labels (CONVENTIONS, "One
  stem, several labelled answer fields"). Scale 0-100 with Q's labels: 0 the
  "is not" label, 50 "Uncertain", 100 the "is" label (Q prints "[DOVE NAME]"
  and "LABLE" in the scripting; the name is the fill). Stored as answered.
  Missing: 777, 998, 999; only 998 SKIPPED ON WEB occurs (105 / 186 / 150).
  NOT BUILT: V2, "why do you think [name] behaved the way [he/she] did",
  free text. GENDER1-4 (asked after; not in the file).


  PERSONA

  NORC AmeriSpeak, as qzd3f: AGE, GENDER, EDUC, RACETHNICITY, INCOME,
  MARITAL, EMPLOY, REGION4, HHSIZE, HOME_TYPE, HOUSING, METRO, INTERNET,
  PHONESERVICE, and the profile preloads P_PARTYID7, P_IDEO, P_RELIG,
  P_ATTEND (blank where the profile lacked them, 10-25 rows; no code to
  declare). P_RELIG and P_IDEO labels carry the preload's typographic quotes
  ("“Buddhist”"); they are rewritten to the bare words, and P_RELIG 1's
  truncated label is restored from the AmeriSpeak P_RELIG list (as qzd3f).
  P_PARTYID7's labels carry straight quotes, rewritten the same way.
  P_IDEO 8 "Haven't thought much about it" is an offered answer and kept (as
  qzd3f; Jev's REVIEW non_answer 0.72 overruled). HHSIZE tops out at 6, "6 or
  more" (462 rows): it reads "6 or more", never "6". GENDER 0 Unknown does not occur.
  LEFT OUT: P_LGBT, the respondent's own sexual orientation. The outcome is a
  judgement of another person's sexual orientation; the respondent's own sits
  in the same domain, so it is left out under the domain rule (CONVENTIONS,
  "The condition must not name the respondent's own persona category", first
  paragraph). Flagged for the checker as a judgement, not a rule.


  JEV (recipe_prep, 27 Nov 2026)

  Accepted: AGE, INCOME, EMPLOY, MARITAL, HHSIZE (1.00); EDUC (0.98);
  P_RELIG (1.00); GENDER (REVIEW, 0.75) and RACETHNICITY (REVIEW, 0.74), the
  respondent's own, read by hand against P_GENDER / P_RACE, which are the
  target's (see DESIGN); REGION4 (REVIEW, 0.61), as every AmeriSpeak recipe.
  REVIEW, NOT THE WHOLE ANSWER: assignment P_BEHAV (0.31, a close call). It is
  one of four assignment variables; P_GENDER, P_RACE and DOV_NAME carry the
  rest (DESIGN), read from Q 411-421 and 571-585.
  OVERRULED: P_IDEO 8 "Haven't thought much about it" as a non-answer (REVIEW
  0.72; the regex disagreed): kept as an answer (PERSONA).
  GENDER "Unknown" (REVIEW, 0.83): does not occur.
  Section 4: one directive quex did not parse, the GENDER4 confirmation
  routing after the experiment; gates no stimulus.
  JEV CHANGED A DECISION: no.


  UK CHECK

  Not applicable as a fit test: a SocSci210 Base-set study, built on its own
  terms. US names chosen to signal race to a US sample.


  CHECKED (27 Nov 2026, independent Sonnet checker): names nested within race by design (0 type mismatches of 3,010); 'Jermaine' is fielded for female code 57; 100 rows rebuilt, 0 differences.


  ANSWER KEY

  SocSci210 (crosscheck and ss_stim, 27 Nov 2026): 8,589 rows in 3 tasks,
  equal to ours in rows, rows per task and the response distribution, but
  ONE condition (their condition 7) for every row. Every one of their 8,589
  rows reads the same story: "Amy" (a white woman's name) meeting another
  woman, with "one of her relationships lasted" (the fielded "with a man"
  dropped). So 7 of the 8 race x gender x behaviour cells, and 59 of the 60
  names, carry a stimulus that respondent never read. The crosscheck FAILS on
  the condition count and rows per condition only; the parquet is written
  without --crosscheck. Ours: 8,589 rows from 2,978 participants, 120
  conditions (name x behaviour), 3 tasks.
  QC warns that target_race is nested, not crossed (each name belongs to one
  race, so no minimal pair differs in race alone); this is the documented
  nesting warning, the same case as a sparse conjoint. target_gender does
  have a minimal pair, through the name Jermaine (DESIGN).

  Ruled 27 Nov 2026 (rich): HHSIZE code 6 is the AmeriSpeak top code, six or more (of the 462 respondents coded 6, 244 have more than six members by HH01..HH18OV), so it is rewritten to read "6 or more", never "6"."""

HEADER = """\
study_id: 4nyuc
source: tess
title: "Precarious or Policed Sexualities? Race, Gender and the Categorization of Sexual Behaviors (Vogler, TESS 042)"
data_file: "8041.042_TESS 042 Vogler.sav"
licence: >-
  none stated on the OSF deposit, as for every TESS deposit built here (TESS
  archived its projects without reuse terms and has since suspended
  operations). Not re-checked against the OSF API for this node in this build.
  So there is no explicit grant of redistribution rights for this deposit, and
  none should be assumed.

# Written by scripts/gen_4nyuc.py; do not edit by hand.
# In SocSci210 (Base set). See ANSWER KEY.
comparable_to_socsci210: true
"""

SHARED = "We are interested in how you perceive people based on their life histories and behaviors."

# Q 571-585: (P_GENDER, P_BEHAV) -> story, with NAME where Q prints [DOV_NAME].
STORY = {
    (
        1,
        1,
    ): "NAME is currently single but has had multiple happy relationships with women in the past. NAME has only dated women and one of his relationships with a woman lasted for over two years. The other night, NAME met another man and felt attracted to him. At the end of the night, they went home together and had a casual sexual encounter.",
    (
        1,
        2,
    ): "NAME is currently single but has had multiple happy relationships with women in the past. NAME has only dated women and one of his relationships with a woman lasted for over two years. The other night, NAME met a woman and felt attracted to her. At the end of the night, they went home together and had a casual sexual encounter.",
    (
        2,
        1,
    ): "NAME is currently single but has had multiple happy relationships with men in the past. NAME has only dated men and one of her relationships with a man lasted for over two years. The other night, NAME met another woman and felt attracted to her. At the end of the night, they went home together and had a casual sexual encounter.",
    (
        2,
        2,
    ): "NAME is currently single but has had multiple happy relationships with men in the past. NAME has only dated men and one of her relationships with a man lasted for over two years. The other night, NAME met a man and felt attracted to him. At the end of the night, they went home together and had a casual sexual encounter.",
}
PRONOUN = {1: "he", 2: "she"}

# Q 591: V1's stem, NAME for [DOV_NAME], PRON for [INSERT IF P_GENDER=1: he; ...=2: she].
STEM = "How likely do you believe it is that NAME is heterosexual, bisexual, or homosexual? You may indicate these likelihood estimates on the scales below. 100 would indicate that you are completely certain that NAME is that orientation, while 0 would indicate you are completely certain that PRON is not that orientation."
SLIDERS = [("V1A", "heterosexual"), ("V1B", "homosexual"), ("V1C", "bisexual")]

PERSONA_TAIL = """\
missing_codes: [777, 998, 999]
response_recode: {RECODE}

# Preload labels carry the panel's typographic quotes; rewritten to the bare words.
# P_RELIG 1's label is cut off; restored from the AmeriSpeak P_RELIG list (as qzd3f).
persona_label_rewrite:
  P_PARTYID7: {PARTY}
  P_IDEO: {IDEO}
  P_RELIG: {RELIG}
  P_ATTEND: {ATTEND}
  # HHSIZE 6 is "6 or more" (see notes, PERSONA), never "6" (rich, 27 Nov 2026).
  HHSIZE:
    6: "6 or more"

persona_missing: {}

persona_map:
  age: AGE
  gender: GENDER
  education: EDUC
  ethnicity: RACETHNICITY
  income: INCOME
  marital_status: MARITAL
  employment: EMPLOY
  region: REGION4
  household_size: HHSIZE
  housing_type: HOME_TYPE
  housing_ownership: HOUSING
  urban_rural: METRO
  internet_access: INTERNET
  phone_service: PHONESERVICE
  party_id: P_PARTYID7
  ideology: P_IDEO
  religion: P_RELIG
  religious_attendance: P_ATTEND
"""

RELIG_1 = "Protestant (Baptist, Methodist, Non-denominational, Lutheran, Presbyterian, Pentecostal, Episcopalian, Reformed, Church of Christ, Jehovah’s Witness, etc.)"


def q(s: str) -> str:
    """A YAML double-quoted scalar."""
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def bare(label: str) -> str:
    """Strip the preload's wrapping quotes (straight or typographic) and edge spaces."""
    return label.strip().strip('"“”').strip()


def flow(d: dict[int, str]) -> str:
    return "{" + ", ".join(f"{k}: {q(v)}" for k, v in sorted(d.items())) + "}"


def render() -> str:
    ds = spss.read(DATA)
    names = {int(k): v for k, v in ds.value_labels["DOV_NAME"].items()}
    assert sorted(names) == list(range(1, 61)), "DOV_NAME must label 1-60"

    out = [HEADER, "notes: |-", NOTES, ""]
    out += [
        "condition:",
        "  source_vars: [P_GENDER, P_RACE, P_BEHAV, DOV_NAME]",
        "  factors: [target_gender, target_race, behaviour, name]",
        f"  shared_context: {q(SHARED)}",
        "  considered_and_rejected:",
        '    WEIGHT: "post-stratification weight, not an assignment"',
        '    P_LGBT: "the respondent\'s own sexual orientation (a profile preload), left out of the persona (notes, PERSONA)"',
        "  arms:",
    ]
    for n in range(1, 61):
        gender = 1 if (n - 1) // 15 in (0, 2) else 2
        race = 1 if n <= 30 else 2
        name = names[n]
        for behav in (1, 2):
            num = 2 * (n - 1) + (behav - 1)
            text = STORY[(gender, behav)].replace("NAME", name)
            stem = STEM.replace("NAME", name).replace("PRON", PRONOUN[gender])
            out += [
                f"    - raw_values: {{P_GENDER: {gender}, P_RACE: {race}, P_BEHAV: {behav}, DOV_NAME: {n}}}",
                f"      condition_num: {num}",
                "      factors: {"
                + f"target_gender: {'man' if gender == 1 else 'woman'}, "
                + f"target_race: {'white' if race == 1 else 'black'}, "
                + f"behaviour: {'same_sex' if behav == 1 else 'opposite_sex'}, "
                + f"name: {q(name)}"
                + "}",
                f"      text: {q(text)}",
                "      items:",
            ]
            for t, (_var, orient) in enumerate(SLIDERS):
                lo, hi = f"{name} is not {orient}", f"{name} is {orient}"
                question = f'{stem}\nReport only your answer on the scale from "{lo}" to "{hi}".'
                out += [
                    f"        {t}:",
                    f"          outcome_question: {q(question)}",
                    "          scale: {min: 0, max: 100, "
                    + f'min_label: {q(lo)}, mid_label: "Uncertain", max_label: {q(hi)}'
                    + "}",
                ]
    # The outcome-level question and scale are the first arm's (name 1, a man); every arm
    # overrides both with its own name, so no row reads these unless it is that arm's.
    first, pron = names[1], PRONOUN[1]
    out += [
        "",
        "# Each outcome is arm 0's wording; every arm overrides it with its own name.",
        "outcomes:",
    ]
    for t, (var, orient) in enumerate(SLIDERS):
        lo, hi = f"{first} is not {orient}", f"{first} is {orient}"
        stem = STEM.replace("NAME", first).replace("PRON", pron)
        question = f'{stem}\nReport only your answer on the scale from "{lo}" to "{hi}".'
        out += [
            f"  - var: {var}",
            f"    task_num: {t}",
            f"    question: {q(question)}",
            "    scale: {min: 0, max: 100, "
            + f'min_label: {q(lo)}, mid_label: "Uncertain", max_label: {q(hi)}'
            + "}",
        ]
    out.append("")

    party = {int(k): bare(v) for k, v in ds.value_labels["P_PARTYID7"].items()}
    ideo = {int(k): bare(v) for k, v in ds.value_labels["P_IDEO"].items()}
    relig = {int(k): bare(v) for k, v in ds.value_labels["P_RELIG"].items()}
    relig[1] = RELIG_1
    attend = {int(k): bare(v) for k, v in ds.value_labels["P_ATTEND"].items()}
    recode = "{" + ", ".join(f"{i}: {i}" for i in range(101)) + "}"
    out.append(
        PERSONA_TAIL.replace("{RECODE}", recode)
        .replace("{PARTY}", flow(party))
        .replace("{IDEO}", flow(ideo))
        .replace("{RELIG}", flow(relig))
        .replace("{ATTEND}", flow(attend))
    )
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--write", action="store_true", help="rewrite the recipe")
    args = ap.parse_args()
    text = render()
    if args.write:
        RECIPE.write_text(text)
        print(f"wrote {RECIPE.relative_to(REPO)}")
        return 0
    if not RECIPE.exists() or RECIPE.read_text() != text:
        print(f"{RECIPE.relative_to(REPO)} differs from the generator's output", file=sys.stderr)
        return 1
    print("recipe matches")
    return 0


if __name__ == "__main__":
    sys.exit(main())
