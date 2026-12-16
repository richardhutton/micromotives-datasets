"""The osf_64x73 recipe (legitimation strategies of cybercriminals, UK discrete choice sample).

The generator reads the words from the codebook's English (UK) section, the 18 choice sets from
the authors' do-file, and each person's five choices from the authors' UK file. These tests stop
a hand edit drifting from it and check the facts the rows rest on:

- the recipe and the coded file are what the generator writes;
- every level text and the question are in the codebook's UK section under their own code,
  read here with this file's own code, and the fixed words cite no position or count;
- from the BUILT rows, each row's chosen scenario (its answer) carries exactly the levels the
  DEPOSIT records as chosen for that person and that set, read here without the generator;
- from the BUILT rows, the authors' estimator (hypothesis_testing.R: cregg::mm of `task` on
  the chosen scenario's attributes, UK sample) reproduces their marginal means, run once in R
  on their combined file and pinned below.

The estimator check cannot see the condition TEXT; the row-by-row test is what looks at that.
Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import functools
import importlib.util
import re
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_64x73.py"
RAW = REPO / "data" / "raw" / "osf_64x73"
DEPOSIT = RAW / "uk_numeric.dta"
CODEBOOK = RAW / "codebook.txt"
BUILT = REPO / "data" / "processed" / "osf_64x73.parquet"


def _load() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_64x73", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_64x73"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _load()
needs_raw = pytest.mark.skipif(not DEPOSIT.exists(), reason="osf_64x73 not fetched")
needs_built = pytest.mark.skipif(not BUILT.exists(), reason="osf_64x73 not built")

N = 350
ATTRS = ("harm", "media", "strategy", "apology")


@functools.cache
def _deposit() -> pd.DataFrame:
    return pd.read_stata(DEPOSIT, convert_categoricals=False)


@functools.cache
def _built() -> pd.DataFrame:
    return pd.read_parquet(BUILT)


def _squash(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"'}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", "", s)


@functools.cache
def _codebook_uk() -> str:
    """The codebook's UK section with page-number lines dropped, whitespace removed."""
    text = CODEBOOK.read_text().split("SURVEY CODEBOOK (ENGLISH VERSION – UK)\n")[1]
    lines = [ln for ln in text.replace("\f", "\n").split("\n") if not ln.strip().isdigit()]
    return _squash("\n".join(lines))


# --- the recipe is what the generator writes ------------------------------------------------


@needs_raw
def test_coded_file_is_generated() -> None:
    on_disk = pd.read_csv(RAW / gen.DATA_FILE)
    fresh = gen.prep()
    fresh.to_csv(tmp := RAW / ".fresh.csv", index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


@needs_raw
def test_recipe_is_generated() -> None:
    assert gen.RECIPE.read_text() == gen.dump()


# --- the words ------------------------------------------------------------------------------

TAGS = {"harm": "A1_harm", "media": "A2_media", "strategy": "A3_strategy", "apology": "A4_apology"}


@needs_raw
def test_every_level_is_the_codebooks_under_its_own_code() -> None:
    cb = _codebook_uk()
    for attr, levels in gen.TEXTS.items():
        for code, text in levels.items():
            if attr == "apology" and code == 1:
                assert text == ""
                assert _squash("A4_apology_1 . A4_apology_2") in cb  # the "." placeholder
                continue
            assert _squash(f"{TAGS[attr]}_{code} {text}") in cb, (attr, code)
    for fixed in (gen.INTRO, gen.INCIDENT_1, gen.INCIDENT_2, gen.STEPS, gen.QUESTION):
        assert _squash(fixed) in cb


def test_fixed_words_cite_no_position_or_count() -> None:
    text = gen.template_text() + " " + gen.OUTCOME_QUESTION
    assert not re.search(r"\b(?:scenario|task|set)\s+#?\d", text, re.I)
    for banned in ("five", "5 times", "next", "previous", "realistic", "But first"):
        assert banned not in text, banned
    assert gen.template_text().count("First scenario\n") == 1
    assert gen.template_text().count("Second scenario\n") == 1


# --- the rows: each row's chosen scenario is the deposit's chosen profile -------------------


def _block_levels(block: str) -> dict[str, int]:
    """The level codes a rendered scenario block states, matched against the level texts."""
    _heading, harm, rest = block.split("\n")
    out = {"harm": next(c for c, t in gen.HARM.items() if t == harm)}
    media = [c for c, t in gen.MEDIA.items() if rest.startswith(t + " ")]
    assert len(media) == 1, rest[:80]
    out["media"] = media[0]
    rest = rest[len(gen.MEDIA[media[0]]) + 1 :]
    strat = [c for c, t in gen.STRATEGY.items() if rest.startswith(t)]
    assert len(strat) == 1, rest[:80]
    out["strategy"] = strat[0]
    tail = rest[len(gen.STRATEGY[strat[0]]) :]
    out["apology"] = {"": 1, gen.APOLOGY[2]: 2}[tail]
    return out


@needs_raw
@needs_built
def test_every_rows_chosen_scenario_is_the_deposits_chosen_profile() -> None:
    built = _built()
    assert len(built) == N * 5 and built["participant_id"].nunique() == N
    dep = _deposit()
    chosen: dict[int, list[tuple[int, dict[str, int]]]] = {}
    for r in dep.itertuples(index=False):
        side = int(r.task) + 1
        chosen.setdefault(int(r.id), []).append((side, {a: int(getattr(r, a)) for a in ATTRS}))
    seen: dict[int, list[tuple[int, dict[str, int]]]] = {}
    for r in built.itertuples(index=False):
        blocks = r.condition.split("\n\n")
        assert blocks[-2].startswith("First scenario\n")
        assert blocks[-1].startswith("Second scenario\n")
        resp = int(r.response_num)
        seen.setdefault(int(r.participant_id.split(":", 1)[1]), []).append(
            (resp, _block_levels(blocks[-3 + resp]))
        )
    assert set(seen) == set(chosen)
    key = lambda x: (x[0], sorted(x[1].items()))  # noqa: E731
    for pid, rows in seen.items():
        assert sorted(rows, key=key) == sorted(chosen[pid], key=key), pid


@needs_built
def test_every_row_is_a_two_option_unordered_choice() -> None:
    built = _built()
    assert (built["outcome_type"] == "binary_unordered").all()
    assert (built["n_options"] == 2).all()
    assert built["outcome"].str.startswith(gen.QUESTION).all()
    assert set(built["task_num"]) == {0, 1, 2, 3, 4}
    assert built["condition_num"].nunique() == 18
    # A person meets a set once: no condition twice for one person.
    assert not built.duplicated(["participant_id", "condition_num"]).any()


# --- the answer key ---------------------------------------------------------------------------

# cregg::mm(UK sample of for_hypotheses.RData, task ~ harm + media + strategy + apology,
# id = ~id)$estimate (hypothesis_testing.R), R with cregg, 16 Dec 2026. `task` is 1 when the
# second scenario was chosen; the attributes are the CHOSEN scenario's.
MM = {
    ("harm", 1): 0.568965517241379,
    ("harm", 2): 0.429118773946360,
    ("harm", 3): 0.512345679012349,
    ("media", 1): 0.422222222222222,
    ("media", 2): 0.430088495575227,
    ("media", 3): 0.679279279279279,
    ("strategy", 1): 0.310606060606061,
    ("strategy", 2): 0.358823529411766,
    ("strategy", 3): 0.497142857142857,
    ("strategy", 4): 0.0,
    ("strategy", 5): 0.688888888888889,
    ("strategy", 6): 1.0,
    ("strategy", 7): 0.0,
    ("strategy", 8): 0.808823529411764,
    ("strategy", 9): 0.630872483221477,
    ("strategy", 10): 1.0,
    ("strategy", 11): 0.335714285714286,
    ("apology", 1): 0.456043956043956,
    ("apology", 2): 0.560714285714286,
}


@needs_built
def test_built_rows_reproduce_the_authors_marginal_means() -> None:
    built = _built()
    names = {a: {v: k for k, v in gen.LEVEL_NAMES[a].items()} for a in ATTRS}
    recs = []
    for r in built.itertuples(index=False):
        side = "s1" if int(r.response_num) == 1 else "s2"
        rec = {a: names[a][r.factors[f"{a}_{side}"]] for a in ATTRS}
        rec["task"] = int(r.response_num) - 1
        recs.append(rec)
    df = pd.DataFrame(recs)
    ours = {(a, int(c)): m for a in ATTRS for c, m in df.groupby(a)["task"].mean().items()}
    assert set(ours) == set(MM)
    for level, ref in MM.items():
        assert ours[level] == pytest.approx(ref, abs=1e-9), level


@needs_built
def test_persona_is_complete_where_the_deposit_is() -> None:
    built = _built()
    text = built["persona_text"]
    assert not text.str.contains("Gender:", regex=False).any()  # dropped, 16 Dec 2026
    for label in ("Year of birth:", "Education level:", "Currently employed:"):
        assert text.str.contains(label, regex=False).all(), label
    assert text.str.contains("Country of residence:", regex=False).sum() == (N - 5) * 5
    assert text.str.contains("Household size:", regex=False).sum() == (N - 3) * 5
    assert text.str.contains("Household income monthly:", regex=False).sum() == (N - 1) * 5


@needs_raw
@needs_built
def test_persona_matches_the_deposit_person_by_person() -> None:
    """Read without the generator: no gender (undeterminable), 2025 minus their age, and the
    codebook's order of the four countries (1 England, 2 Northern Ireland, 3 Scotland, 4 Wales)."""
    people = _deposit().drop_duplicates("id").set_index("id")
    countries = {1: "England", 2: "Northern Ireland", 3: "Scotland", 4: "Wales"}
    built = _built().drop_duplicates("participant_id")
    assert len(built) == N
    for r in built.itertuples(index=False):
        p = people.loc[int(r.participant_id.split(":", 1)[1])]
        lines = dict(ln.split(": ", 1) for ln in r.persona_text.split("\n"))
        assert "Gender" not in lines  # direction undeterminable from the source (16 Dec 2026)
        assert lines["Year of birth"] == str(2025 - int(p["age"]))
        if pd.isna(p["region"]):
            assert "Country of residence" not in lines
        else:
            assert lines["Country of residence"] == countries[int(p["region"])]
        assert lines["Left right self placement"].startswith(f"{int(p['political_spectrum'])} ")
