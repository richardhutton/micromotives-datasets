"""The osf_7ze84 image recipes (Oakley et al., web links in NHS booster invitation emails):
three UK experiments, each person shown one email picture and asked two questions.

The generator reads the words from the fielded surveys' Word exports and each person's block
and answers from the UK .sav files. These tests stop a hand edit drifting from it and check
the facts the rows rest on:

- each recipe and coded file is what the generator writes;
- each arm cites its own email picture, quotes that picture's catalogued words, and the arms
  differ only in the booking line;
- from the BUILT rows, the appendix's preregistered one-way ANOVAs (trust and booking F in
  each experiment) and the paper's sample sizes, the independent reference.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest
from scipy import stats

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_7ze84.py"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_7ze84", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_7ze84"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
EXPS = list(gen.EXPERIMENTS)

# Multimedia Appendix ("further analyses"), sections D, K and O: the preregistered one-way
# ANOVAs of trust in the email and of booking intention by link, and the sample sizes.
# Transcribed here, not imported, so a change to the generator cannot pass silently.
PUBLISHED = {
    "e1": {"n": 569, "trust_F": 41.88, "book_F": 39.59},
    "e2": {"n": 596, "trust_F": 7.68, "book_F": 5.84},
    "e3": {"n": 1993, "trust_F": 40.32, "book_F": 39.26},
}


def built(exp: str) -> pd.DataFrame:
    path = REPO / "data" / "processed" / "images" / f"osf_7ze84_{exp}.parquet"
    if not path.exists():
        pytest.skip("osf_7ze84 not built")
    return pd.read_parquet(path)


def published_f(exp: str, task: int) -> float:
    """One-way F of the built answers to one outcome, across the arms."""
    d = built(exp)
    d = d[d["task_num"] == task]
    groups = [g["response_num"].to_numpy() for _, g in d.groupby("condition_num")]
    return float(stats.f_oneway(*groups).statistic)


@pytest.mark.parametrize("exp", EXPS)
def test_recipe_is_generated(exp: str) -> None:
    assert gen.recipe_path(exp).read_text() == gen.render(exp)


@pytest.mark.parametrize("exp", EXPS)
def test_coded_file_is_generated(exp: str) -> None:
    if not (gen.RAW / f"{exp}.sav").exists():
        pytest.skip("osf_7ze84 not fetched")
    on_disk = pd.read_csv(gen.RAW / gen.data_file(exp))
    fresh = gen.prep(exp)
    fresh.to_csv(tmp := gen.RAW / f".fresh_{exp}.csv", index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


@pytest.mark.parametrize("exp", EXPS)
def test_arms_quote_their_own_picture(exp: str) -> None:
    catalog = json.loads((REPO / "data" / "catalog" / "images.json").read_text())
    rec = gen.recipe(exp)
    for arm in rec["condition"]["arms"]:
        (iid,) = arm["images"]
        assert arm["text"] == f'"{catalog[iid]["text_in_image"]}" <image>'
    # The arms differ only after the last body paragraph.
    head = {a["text"].split(gen.BODY[-1])[0] for a in rec["condition"]["arms"]}
    assert len(head) == 1
    tails = [a["text"].split(gen.BODY[-1])[1] for a in rec["condition"]["arms"]]
    assert len(set(tails)) == len(tails)


@pytest.mark.parametrize("exp", EXPS)
def test_published_anova(exp: str) -> None:
    d = built(exp)
    ref = PUBLISHED[exp]
    assert d["participant_id"].nunique() == ref["n"]
    assert len(d) == 2 * ref["n"]
    assert round(published_f(exp, 0), 2) == ref["trust_F"]
    assert round(published_f(exp, 1), 2) == ref["book_F"]


@pytest.mark.parametrize("exp", EXPS)
def test_built_rows_follow_the_raw_blocks(exp: str) -> None:
    """Each person's arm and answers, read straight from the .sav, equal the built row."""
    if not (gen.RAW / f"{exp}.sav").exists():
        pytest.skip("osf_7ze84 not fetched")
    d, _ = gen.read_sav(exp)
    expect = {}
    for code, (_link, _q, trust, book) in gen.EXPERIMENTS[exp]["arms"].items():
        for _, r in d[d[trust].notna()].iterrows():
            pid = f"osf_7ze84:{exp}_{r['ResponseId']}"
            expect[(pid, 0)] = (code, int(r[trust]) + 3)
            expect[(pid, 1)] = (code, int(r[book]))
    b = built(exp)
    got = {
        (pid, task): (cond, int(resp))
        for pid, task, cond, resp in zip(
            b["participant_id"], b["task_num"], b["condition_num"], b["response_num"], strict=True
        )
    }
    assert got == expect
