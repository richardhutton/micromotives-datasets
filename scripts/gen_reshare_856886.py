#!/usr/bin/env python3
"""Write recipes/reshare_856886.yaml: which of two life-saving policies do people choose, when
the policies differ in area, lives saved, cost, and whether they pay off within the
respondent's lifetime, shortly after it, or long after it?

    uv run python scripts/gen_reshare_856886.py --prep    # check the files and write the coded CSV
    uv run python scripts/gen_reshare_856886.py           # write the recipe
    uv run python scripts/gen_reshare_856886.py --check   # exit 1 if the recipe differs

Barnfield M, "Policy discounting across and beyond the lifespan", European Journal of Political
Research 64(2), 915-929 (2025), doi:10.1111/1475-6765.12719 (open access, CC BY). Data: UK Data
Service ReShare record 856886, "Policy Discounting Across and Beyond the Lifespan, 2023"
(access category "open": "available to any user without the requirement for registration";
data file CC BY, documentation CC BY-SA; read from the record's JSON export 16 Dec 2026). Survey
transcript and the author's R code: OSF project rge8v. Preregistration: OSF n6kcm (13 Apr 2023).
Prolific, UK, 17 April 2023, 2,405 respondents in three age-blocked samples (20-34, 35-54, 55+).

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/reshare_856886/, gitignored; downloaded 16 Dec 2026)
  data/856886_data/856886_data_ukds.csv  the ReShare deposit: one row per PROFILE (two per
        choice task), 38,396 rows; attribute levels as the words piped into the screen.
  doc/856886_documentation/codebook_ukds.csv, pis2.docx, consent2.docx; 856886_readme_ukds.docx.
  reshare_record.json  the record's JSON export (licence and access, asserted).
  osf_rge8v/discounting_transcript.docx  the Qualtrics transcript of the fielded survey ("Discounting
        Lifespan (55+)"): THE AUTHORITY ON EVERY FIXED WORD BELOW. 1_analysis.R, 2_supplementary.R:
        the author's code. mon_quant_*.rds: the author's brms fits (used only to establish that the
        quantitative arm's delays cannot be joined back; see QUANTITATIVE ARM).
  osf_n6kcm_registration.json  the preregistration (OSF API).
  paper/paper.pdf, paper.txt; paper/si.pdf, si.txt (pdftotext -layout); paper/shot-000.png and
        shot-001.png (pdfimages of the SI's Figure 4, the example screens); paper/tab1.png (the
        article's Table 1, an image). Cambridge Core copy of the article and its SI.

THE DESIGN (transcript survey flow; preregistration; article). After consent: temporal focus,
left-right self-placement, impartial beneficence, and three "longtermism" items (two of them
with their own randomised fills, whose answers the deposit does not hold). Then the intro page
`conjoint_intro1`, then a BlockRandomizer showed ONE of two blocks: `conjoint`
(`conjoint_discounting`, the QUANTITATIVE arm, delay in years) or `conjoint_other`
(`conjoint_qualitative`, the QUALITATIVE arm, delay relative to the respondent's lifetime). In
either, eight paired-profile tasks (loop and merge). Each profile is one sentence with four
fills, each level drawn independently: policy area (4), lives saved (5), delay (3 qualitative),
total cost (4). Recorded as `version` (constant per person, asserted): qualitative 1,168
people, quantitative 1,237.

THIS RECIPE IS THE QUALITATIVE ARM ONLY. The deposit's `qualdelay` is the word string piped into
the qualitative screen ("within your lifetime", "shortly after the end of your lifetime", "far in
the future, long after the end of your lifetime"); the SI's Figure 4 screenshot (shot-000.png,
read by eye 16 Dec 2026) shows exactly those words in the sentence, and the article's Table 1
lists the same three levels. The preregistration wrote "not long after the end of your
lifetime" for the middle level; it is a pre-fielding plan, the screenshot and the data agree
with each other, so "shortly after" stands.

QUANTITATIVE ARM: NOT BUILT (19,742 profile rows, 9,871 tasks, 1,237 people). Its screen said
"10 years from now" ... "100 years from now" (preregistration; SI Figure 4's second screenshot),
but the ReShare deposit holds only `qualdelay`, the author's RECODE of those years by age group
(preregistration's schema), never the years shown: within one age group several year values map
to one recode, so the delay a person read cannot be recovered. The author's brms fits on OSF hold
`delay_ord` but under other person ids (43 of 412 ids coincide in the 55+ fit) and without task
or profile numbers, so they cannot be joined to the deposit's rows without a guessed match.
Putting the recode's words in the condition would show those respondents a sentence they never
read. Cannot determine from source.

WHAT EACH ROW SAYS (the condition)
  1. `conjoint_intro1`, word-for-word: "Imagine that the UK government ... which you prefer."
     The last sentence describes the task ("different pairs of proposals"), cites no position or
     count, and is true for every row, so it stays (the osf_64x73 "In the following steps"
     precedent).
  2. The two profiles under the table's own column headings "Policy A" and "Policy B", each the
     transcript's sentence word-for-word with its four fills: "It is estimated that this policy
     in the area of {policy} will save a total of approximately {lives} British lives {delay}.
     The policy will cost the UK {cost} to implement." The transcript's no-break spaces after
     "of" and "UK" are plain spaces (CONVENTIONS, typography). The order of the four fills is
     the sentence's own, fixed, so no attribute order needs recording. The transcript is the
     55+ sample's; the other two samples' transcripts are not deposited. The SI says both
     screenshots show "the task presented to respondents"; no evidence of a different wording.
  OURS: only the line breaks between the intro, the headings and the sentences. No words.
  Bold type on screen (the fills, "Policy A", "Policy B" in the question) is not rendered.

ARMS. A sparse template with eight dimensions (policy, lives, delay, cost; for A, then B), codes
ours (below), level texts the deposit's strings word-for-word, which are the piped words; every
level of every dimension occurs. The full product is 240 x 240 = 57,600 cells; `cells_drawn`
lists the ones the deposit holds (8,590 distinct over 9,327 screens). 45 screens show two
identical profiles: a genuine draw (each profile drawn independently, nothing in the transcript
or plan forbids it); built as shown.

REPEATED PROMPT. One person met the identical pair twice (the draw is independent per task). QC
rule 24 fails a person answering one prompt twice, so `repeated_prompts` keeps the earlier task
and drops 1 (CONVENTIONS, "A prompt shown twice by chance").

OUTCOME. `conjoint_qualitative`'s question, word-for-word, "If you had to choose between Policy A
and Policy B, which proposal would you choose?", then OURS: '1 means "Policy A"; 2 means "Policy
B".' (the DEL aid-conjoint convention), nominal 1-2. Response = the deposit's `choice` (1 profile
A chosen, 2 profile B, codebook; `chosen` agrees on every row, asserted). Eight slots, task_num =
task - 1 (the deposit's task number). 17 people have seven tasks (one task absent from the
deposit; the plan excludes skipped tasks); their missing slot is blank and builds no row.

PERSONA (all asked BEFORE the conjoint, or from the Prolific profile)
  - age: the deposit's `age` (Prolific profile; the samples were blocked on it). 7 blank.
  - gender <- `gender`, 0 "Man", 1 "Woman". The codebook gives no labels; the SI prints, per age
    sample, "Men constituted 45.51% of this sample, women constituted 53.37%" (20-34), 50.31 /
    49.19 (35-54), 49.12 / 50.75 (55+). Code 0's share and code 1's share reproduce all six
    printed percentages to two decimals, and the reverse fits none (asserted). "Man"/"Woman" are
    the SI's words in the singular. 14 blank.
  - left_right_self_placement <- `lr`, the 0-10 answer the codebook says was divided by 10
    (every stored value is a tenth, asserted), rendered as the osf_drvsa precedent does: "<n> on
    a scale from 0 (Very left) to 10 (Very right)" (the transcript's endpoint labels; "on a scale
    from ... to" is ours). 8 blank. Asked before a stimulus that names no party (rich, 16 Dec
    2026, allows it).
  LEFT OUT: `tf`, `ib` and the tercile groups: the author's normalised scale SCORES, not answers;
  temporal focus is also the outcome's own construct (time preference). `age_grp`: implied by
  age. Ethnicity: not in the deposit.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls and none were approved. Its four
questions are answered from the files: the assignment is the attribute levels per profile plus
`version` for the arm; the persona is above; the non-answers are blank ("NA") cells; the texts
carry no directives (the transcript's ${lm://Field/n} fills are resolved from the deposit).

ANSWER KEY (tests/test_gen_reshare_856886.py, from the BUILT rows): the author's estimator,
cregg::amce and cregg::mm(chosen ~ qualdelay + lives + policy + cost, id = ~id) on the
qualitative data (1_analysis.R), run once in R on the deposit and pinned; and the article's
printed qualitative AMCEs, -0.08 (shortly after) and -0.14 (long after), to two decimals.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import zipfile
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "reshare_856886"
RAW = REPO / "data" / "raw" / STUDY_ID
DEPOSIT = RAW / "data" / "856886_data" / "856886_data_ukds.csv"
CODEBOOK = RAW / "doc" / "856886_documentation" / "codebook_ukds.csv"
RECORD = RAW / "reshare_record.json"
TRANSCRIPT = RAW / "osf_rge8v" / "discounting_transcript.docx"
PREREG = RAW / "osf_n6kcm_registration.json"
PAPER_TXT = RAW / "paper" / "paper.txt"  # pdftotext -layout paper/paper.pdf
SI_TXT = RAW / "paper" / "si.txt"  # pdftotext -layout paper/si.pdf
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"

N_ROWS = 38396
N_PEOPLE = 2405
N_QUAL = 1168
SLOTS = tuple(range(1, 9))
SIDES = ("A", "B")
ATTRS = ("policy", "lives", "delay", "cost")  # the sentence's own order
DEPOSIT_COL = {"policy": "policy", "lives": "lives", "delay": "qualdelay", "cost": "cost"}

# --- the words (transcript; asserted in check_instrument) -----------------------------------
INTRO = (
    "Imagine that the UK government is considering adopting a new policy focused on saving "
    "lives. The total cost of the policy would be paid out immediately, but the benefits would "
    "not be felt until later. You will now be provided information about different pairs of "
    "proposals for such a program and will be asked to choose which you prefer."
)
SENTENCE = (
    "It is estimated that this policy in the area of {policy} will save a total of "
    "approximately {lives} British lives {delay}. The policy will cost the UK {cost} to "
    "implement."
)
# The transcript's fills for Policy A and Policy B: ${lm://Field/n}.
FIELD = {"A": {"policy": 1, "lives": 5, "delay": 7, "cost": 3}}
FIELD["B"] = {"policy": 2, "lives": 6, "delay": 8, "cost": 4}
HEADING = {"A": "Policy A", "B": "Policy B"}
QUESTION = "If you had to choose between Policy A and Policy B, which proposal would you choose?"
OPTIONS = {1: "Policy A", 2: "Policy B"}
ENUMERATION = '1 means "Policy A"; 2 means "Policy B".'
OUTCOME_QUESTION = f"{QUESTION} {ENUMERATION}"
LR_QUESTION = (
    "In politics people sometimes talk of left and right. Where would you place yourself on the "
    "following scale, where 0 indicates that you are very left-wing and 10 indicates that you "
    "are very right-wing?"
)
LR_ENDS = "0 (Very left) to 10 (Very right)"

# code -> (short level name, the deposit's string = the words piped into the screen)
LEVELS: dict[str, dict[int, tuple[str, str]]] = {
    "policy": {
        1: ("environmental protection", "environmental protection"),
        2: ("healthcare", "healthcare"),
        3: ("natural disaster prevention", "natural disaster prevention"),
        4: ("security", "security"),
    },
    "lives": {
        1: ("500", "500"),
        2: ("1,000", "1,000"),
        3: ("5,000", "5,000"),
        4: ("10,000", "10,000"),
        5: ("100,000", "100,000"),
    },
    "delay": {
        1: ("within lifetime", "within your lifetime"),
        2: ("shortly after lifetime", "shortly after the end of your lifetime"),
        3: ("long after lifetime", "far in the future, long after the end of your lifetime"),
    },
    "cost": {
        1: ("£10 million", "£10 million"),
        2: ("£50 million", "£50 million"),
        3: ("£100 million", "£100 million"),
        4: ("£500 million", "£500 million"),
    },
}
CODE = {a: {text: c for c, (_, text) in lv.items()} for a, lv in LEVELS.items()}

# --- persona ----------------------------------------------------------------------------------
GENDER = {0: "Man", 1: "Woman"}
# SI section 4.1, per age sample: (N, men %, women %) as printed.
SI_GENDER = {"20-34": (802, 45.51, 53.37), "35-54": (803, 50.31, 49.19)}
SI_GENDER["55+"] = (800, 49.12, 50.75)
PERSONA_FIELDS = ["age", "gender", "left_right_self_placement"]


def norm(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


@cache
def transcript() -> list[str]:
    """The transcript's paragraphs as plain text, typography normalised."""
    xml = zipfile.ZipFile(TRANSCRIPT).read("word/document.xml").decode("utf-8")
    return [norm(html.unescape(re.sub(r"<[^>]+>", "", p))) for p in xml.split("</w:p>")]


def _para(prefix: str) -> str:
    hits = [p for p in transcript() if p.startswith(prefix)]
    assert len(hits) == 1, (prefix, len(hits))
    return hits[0]


def check_record() -> None:
    rec = json.loads(RECORD.read_text())
    assert rec["access_category"] == "open"
    assert "without the requirement for registration" in rec["access_notes"]
    lic = {d["main"]: (d["security"], d["license"]) for d in rec["documents"]}
    assert lic["856886_data.zip"] == ("public", "cc_by"), lic
    assert lic["856886_documentation.zip"] == ("public", "cc_by_sa"), lic
    assert rec["collection_dates"] == {"date_from": "2023-04-17", "date_to": "2023-04-17"}
    assert rec["country"] == ["United Kingdom"]


def check_instrument() -> None:
    """Every fixed word is the transcript's; the order of the blocks is as described."""
    paras = transcript()
    assert paras[0] == "Discounting Lifespan (55+)"
    assert _para("conjoint_intro1 ") == f"conjoint_intro1 {INTRO}"
    filled = dict.fromkeys(SIDES, SENTENCE)
    for s in SIDES:
        for a in ATTRS:
            filled[s] = filled[s].replace("{" + a + "}", "${lm://Field/" + str(FIELD[s][a]) + "}")
    for block in ("conjoint_discounting", "conjoint_qualitative"):
        want = f"{block} Policy A Policy B {filled['A']} {filled['B']} {QUESTION}"
        assert _para(block + " ") == want, block
        i = paras.index(_para(block + " "))
        assert paras[i + 1 : i + 3] == ["Policy A (1)", "Policy B (2)"], block
    # The survey flow: one of the two conjoint blocks, at random, after the intro; the
    # left-right question before both.
    flow = [re.sub(r" \(.*", "", p) for p in paras if p.startswith(("Standard:", "Block"))]
    assert flow[-8:] == [
        "Standard: politics",
        "Standard: utilitarianism",
        "Standard: longtermism",
        "Standard: conjoint_intro",
        "BlockRandomizer: 1 -",
        "Standard: conjoint",
        "Standard: conjoint_other",
        "Standard: debrief",
    ], flow
    lr = _para("lr Now, a question about your political opinions.")
    assert lr.endswith(LR_QUESTION)
    i = paras.index(lr)
    assert paras[i + 2 : i + 4] == ["Very left", "Very right"]
    assert i < paras.index(_para("conjoint_intro1 "))
    # The SI reprints the intro, and says the screenshots show the task in both versions.
    si = norm(SI_TXT.read_text())
    assert INTRO in si
    assert (
        "example of the task presented to respondents in both the quantitative and qualitative"
        in si
    )
    # The preregistration's levels: the qualitative middle level differs from the fielded one.
    pre = json.loads(PREREG.read_text())["data"]["attributes"]["registration_responses"]
    cond = pre["conditions"]
    for a in ("policy", "lives", "cost"):
        for _, text in LEVELS[a].values():
            assert f'"{text}"' in cond, text
    assert '"not long after the end of your lifetime"' in cond
    assert '"far in the future, long after the end of your lifetime"' in cond
    assert '"within your lifetime"' in cond
    assert "shortly after" not in cond
    for years in (10, 30, 50, 65, 100):
        assert f'"{years} years from now"' in cond


@cache
def deposit() -> pd.DataFrame:
    return pd.read_csv(DEPOSIT, encoding="utf-8-sig", dtype=str, keep_default_na=False)


def check_deposit(df: pd.DataFrame) -> None:
    assert len(df) == N_ROWS and df["id"].nunique() == N_PEOPLE
    cb = pd.read_csv(CODEBOOK, encoding="utf-8-sig")
    assert list(cb["Variable name"]) == list(df.columns)
    per_person = ["age", "age_grp", "gender", "lr", "ib", "tf", "version"]
    assert (df.groupby("id")[per_person].nunique() == 1).all().all()
    people = df.drop_duplicates("id")
    assert people["version"].value_counts().to_dict() == {
        "quantitative": 1237,
        "qualitative": N_QUAL,
    }
    # `chosen` agrees with `choice` and `profile` on every row; two profiles per task.
    a_won = df["choice"].eq("1") == df["profile"].eq("A")
    assert (df["chosen"].eq("1") == a_won).all()
    assert (df.groupby(["id", "task"])["profile"].agg(lambda s: "".join(sorted(s))) == "AB").all()
    assert (df.groupby(["id", "task"])["choice"].nunique() == 1).all()
    # The level strings are exactly the declared ones.
    for a in ATTRS:
        assert set(df[DEPOSIT_COL[a]]) == set(CODE[a]), a
    # Persona: age within its block; lr a tenth; gender shares as the SI prints them.
    known = people[people["age"].ne("NA")]
    ages = known["age"].astype(int)
    grp = known["age_grp"]
    assert (
        (grp.eq("20-34") & ages.between(20, 34))
        | (grp.eq("35-54") & ages.between(35, 54))
        | (grp.eq("55+") & ages.ge(55))
    ).all()
    lr = people.loc[people["lr"].ne("NA"), "lr"].astype(float)
    assert ((lr * 10).round(9) % 1 == 0).all() and lr.between(0, 1).all()
    assert set(people["gender"]) == {"0", "1", "NA"}
    for g, (n, men, women) in SI_GENDER.items():
        sub = people[people["age_grp"].eq(g)]
        assert len(sub) == n, g
        share = {c: round(100 * sub["gender"].eq(c).sum() / n, 2) for c in ("0", "1")}
        assert share == {"0": men, "1": women}, (g, share)
        assert share != {"0": women, "1": men}, g


def persona(r: Any) -> dict[str, Any]:
    return {
        "age": None if r.age == "NA" else int(r.age),
        "gender": None if r.gender == "NA" else GENDER[int(r.gender)],
        "left_right_self_placement": (
            None if r.lr == "NA" else f"{round(float(r.lr) * 10)} on a scale from {LR_ENDS}"
        ),
    }


def var(a: str, side: str, slot: int) -> str:
    return f"{a}_{side}_k{slot}"


def condition_vars(slot: int) -> list[str]:
    return [var(a, s, slot) for s in SIDES for a in ATTRS]


def prep() -> pd.DataFrame:
    """One row per qualitative respondent: per task slot, the eight codes and the answer."""
    check_record()
    check_instrument()
    df = deposit()
    check_deposit(df)
    q = df[df["version"].eq("qualitative")]
    out = []
    for pid, g in q.groupby(q["id"].astype(int), sort=True):
        w: dict[str, Any] = {"id": pid}
        for slot in SLOTS:
            t = g[g["task"].eq(str(slot))]
            if t.empty:
                continue
            assert len(t) == 2
            for side in SIDES:
                (p,) = t[t["profile"].eq(side)].itertuples(index=False)
                for a in ATTRS:
                    w[var(a, side, slot)] = CODE[a][getattr(p, DEPOSIT_COL[a])]
            w[f"choice_k{slot}"] = int(t["choice"].iloc[0])
        w |= persona(next(g.itertuples(index=False)))
        out.append(w)
    cols = ["id"]
    for slot in SLOTS:
        cols += [*condition_vars(slot), f"choice_k{slot}"]
    frame = pd.DataFrame(out).reindex(columns=cols + PERSONA_FIELDS)
    for c in cols:
        frame[c] = frame[c].astype("Int64")
    frame["age"] = frame["age"].astype("Int64")
    assert len(frame) == N_QUAL
    return frame


# --- rendering ------------------------------------------------------------------------------
def profile(side: str, codes: dict[str, int]) -> str:
    text = SENTENCE
    for a in ATTRS:
        text = text.replace("{" + a + "}", LEVELS[a][codes[a]][1])
    return f"{HEADING[side]}\n{text}"


def render(cell: dict[str, dict[str, int]]) -> str:
    return "\n\n".join([INTRO, *(profile(s, cell[s]) for s in SIDES)])


def dim(a: str, side: str) -> str:
    return f"{a}_{side}"


DIM_ORDER = [(a, s) for s in SIDES for a in ATTRS]  # = condition_vars order


def template_text() -> str:
    def block(side: str) -> str:
        text = SENTENCE
        for a in ATTRS:
            text = text.replace("{" + a + "}", "{" + dim(a, side) + "}")
        return f"{HEADING[side]}\n{text}"

    return "\n\n".join([INTRO, block("A"), block("B")])


def dimensions() -> dict[str, dict[str, Any]]:
    return {
        dim(a, s): {
            "var": var(a, s, 1),
            "levels": {c: {"level": name, "text": text} for c, (name, text) in LEVELS[a].items()},
        }
        for a, s in DIM_ORDER
    }


def cells(coded: pd.DataFrame) -> list[list[int]]:
    """Every pair the deposit holds, as eight codes in dimension order, each checked to render,
    through the template, exactly what `render` writes."""
    drawn: set[tuple[int, ...]] = set()
    for slot in SLOTS:
        sub = coded[condition_vars(slot)].dropna()
        drawn |= {tuple(int(x) for x in r) for r in sub.itertuples(index=False)}
    tpl = template_text()
    out = []
    for c in sorted(drawn):
        codes = dict(zip(DIM_ORDER, c, strict=True))
        filled = tpl
        for (a, s), code in codes.items():
            filled = filled.replace("{" + dim(a, s) + "}", LEVELS[a][code][1])
        cell = {s: {a: codes[(a, s)] for a in ATTRS} for s in SIDES}
        assert filled == render(cell), c
        out.append(list(c))
    return out


def repeats(coded: pd.DataFrame) -> int:
    """How many later showings repeat a pair the same person already met."""
    n = 0
    for r in coded.itertuples(index=False):
        seen: set[tuple[int, ...]] = set()
        for slot in SLOTS:
            codes = [getattr(r, v) for v in condition_vars(slot)]
            if any(pd.isna(c) for c in codes):
                continue
            key = tuple(int(c) for c in codes)
            n += key in seen
            seen.add(key)
    return n


def outcomes() -> list[dict[str, Any]]:
    return [
        {
            "var": f"choice_k{k}",
            "task_num": k - 1,
            "question": OUTCOME_QUESTION,
            "scale": {"min": 1, "max": 2, "nominal": True},
            **({"condition_vars": condition_vars(k)} if k > 1 else {}),
        }
        for k in SLOTS
    ]


TITLE = (
    "Policy discounting across and beyond the lifespan: which of two life-saving UK government "
    "policies people choose, by policy area, lives saved, cost, and whether the benefits come "
    "within their lifetime, shortly after it or long after it (UK adults, Prolific, April 2023; "
    "qualitative-delay arm)"
)
LICENCE = (
    "UK Data Service ReShare record 856886: access category open, 'available to any user without "
    "the requirement for registration'; 856886_data.zip CC BY, 856886_documentation.zip and the "
    "readme CC BY-SA (record JSON export, read 16 Dec 2026). The article (doi:10.1111/1475-"
    "6765.12719) is open access under CC BY. The survey transcript is on OSF rge8v, which states "
    "no licence; only its fixed wording is used."
)


def notes(n_cells: int, n_repeats: int) -> str:
    return f"""\
Barnfield M, "Policy discounting across and beyond the lifespan", European Journal of Political
Research 64(2), 915-929 (2025), doi:10.1111/1475-6765.12719. Data: UK Data Service ReShare
856886; transcript and code: OSF rge8v; preregistration: OSF n6kcm.

GENERATED by scripts/gen_reshare_856886.py; every judgement is in its docstring.

Prolific, UK, 17 April 2023, 2,405 adults in three age-blocked samples (20-34, 35-54, 55+).
After an intro page, a block randomiser showed one of two versions of an eight-task paired
conjoint: two policies, each a sentence with four fills drawn at random (policy area, lives
saved, payoff delay, total cost). In the QUALITATIVE version (this recipe, {N_QUAL:,} people) the
delay reads "within your lifetime", "shortly after the end of your lifetime" or "far in the
future, long after the end of your lifetime". NOT BUILT: the QUANTITATIVE version (1,237 people),
whose delays in years ("10 years from now" ...) are not in the deposit, which holds only the
author's lifetime recode of them.

WORDING. The fielded Qualtrics transcript, word-for-word: the intro page, the table headings
"Policy A" / "Policy B", the profile sentence with its fills (the deposit's level strings, the
words piped in; the SI's example screenshot agrees), and the question. OURS: the line breaks,
and '1 means "Policy A"; 2 means "Policy B".' after the question. The preregistration's middle
level, "not long after the end of your lifetime", is not what was fielded.

CELLS. {n_cells:,} distinct pairs over the screens answered (of 57,600 possible); 45 screens show
two identical policies, as drawn. Repeats: {n_repeats} person met one pair twice; the later
showing is dropped (repeated_prompts). 17 people have seven tasks in the deposit.

OUTCOME. Policy A (1) or Policy B (2), nominal; eight slots, task_num = task number - 1.

PERSONA: age (Prolific), gender (0 Man, 1 Woman: the codebook gives no labels; the SI's printed
shares per age sample fix the direction), left-right self-placement 0-10 ("<n> on a scale from 0
(Very left) to 10 (Very right)", the joining words ours), asked before the conjoint. Left out:
the author's temporal-focus and impartial-beneficence scale scores (derived; temporal focus is
the outcome's own construct).

Reproduced from the built rows: the author's cregg AMCEs and marginal means on the qualitative
data, and the article's printed AMCEs (-0.08, -0.14)."""


def recipe() -> dict[str, Any]:
    # Built from the coded file --prep wrote, so the recipe consumes that step's output.
    coded = pd.read_csv(RAW / DATA_FILE)
    assert len(coded) == N_QUAL
    drawn = cells(coded)
    n_rep = repeats(coded)
    assert n_rep == 1, n_rep
    return {
        "study_id": STUDY_ID,
        "source": "reshare",
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": notes(len(drawn), n_rep),
        "condition": {
            "considered_and_rejected": {
                "version": "the arm between the two conjoints; this recipe is the qualitative "
                "arm. The quantitative arm's delays in years are not in the deposit (only the "
                "author's recode), so its condition cannot be written",
                "tf ib lr_cat tf_cat ib_cat": "the author's normalised scale scores and their "
                "terciles, not answers; temporal focus is the outcome's own construct",
                "pair": "the deposit's pair identifier; the person and task already key a screen",
            },
            "template": {
                "sparse": True,
                "text": template_text(),
                "dimensions": dimensions(),
                "cells_drawn": [_Flow(c) for c in drawn],
            },
        },
        "outcomes": outcomes(),
        "response_recode": {1: 1, 2: 2},
        "missing_codes": [],
        "repeated_prompts": {
            "keep": "first",
            "dropped": n_rep,
            "reason": "each task's two profiles are drawn independently at random from 240, so "
            "by chance one respondent met the identical pair twice; the earlier task is kept",
        },
        "persona_map": {field: field for field in PERSONA_FIELDS},
    }


class _Flow(list):  # type: ignore[type-arg]
    """A list dumped on one line."""


class _Dumper(yaml.SafeDumper):
    pass


def _flow(dumper: yaml.SafeDumper, data: _Flow) -> yaml.Node:
    return dumper.represent_sequence("tag:yaml.org,2002:seq", list(data), flow_style=True)


_Dumper.add_representer(_Flow, _flow)


def dump() -> str:
    return yaml.dump(recipe(), Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        path = RAW / DATA_FILE
        prep().to_csv(path, index=False)
        print(f"wrote {path.relative_to(REPO)}")
        return 0
    text = dump()
    if args.check:
        same = RECIPE.exists() and RECIPE.read_text() == text
        print(("matches " if same else "DIFFERS ") + RECIPE.name)
        return 0 if same else 1
    RECIPE.write_text(text)
    print(f"wrote {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
