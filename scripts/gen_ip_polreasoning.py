#!/usr/bin/env python3
"""Derive the data file for IP 9.40 — a petition with or without a Brexit cue.

Wave 16 (2023). Self-completion module `scapoliticalreasoning_ip16`. Everyone read a
petition to make verified ID a requirement for opening a social media account and
was asked how far they supported it. Households were allocated by thirds
(`ff_polreasoningw16` on `p_hhsamp_ip`): 1 = Control, 2 = Remain version, 3 = Leave
version. The two cued versions add one sentence saying the petition "was popular in
areas that voted Remain [Leave] in the Brexit referendum".

The four CRT-2 items asked just before it are identical in every arm and come BEFORE
the only words that vary, so the allocation cannot reach them (the User Guide: "The
CRT questions are not experimentally manipulated"). They are not outcomes of this
experiment and are not written out.

This script does what a recipe cannot: it joins the household allocation onto each
respondent, and `--check` verifies (a) every respondent with a petition answer has a
household row, (b) the recipe's shared text and each cued sentence occur word-for-word
in the extracted wave 16 questionnaire, each cue under its own routing code, and (c)
reports, as counts, the answers from households with no allocation (excluded).

**`pidp` is never written out.**

    uv run python scripts/gen_ip_polreasoning.py --check
    uv run python scripts/gen_ip_polreasoning.py --write
"""

from __future__ import annotations

import argparse
import hashlib
import re
import warnings
from pathlib import Path

import pandas as pd
import pyreadstat

from micromotives_datasets import recipe
from micromotives_datasets.sources import spss

warnings.filterwarnings("ignore")

REPO = Path(__file__).resolve().parents[1]
STATA = REPO / "data" / "raw" / "ukds_6849" / "stata" / "stata13_se"
OUT = REPO / "data" / "raw" / "ukds_6849"
QUEX = OUT / ".triage_text" / "6849_ip_wave_16_questionnaire.txt"
RECIPE = REPO / "recipes" / "ukds_6849_polreasoning_w16.yaml"
W, WAVE, YEAR = "p", 16, 2023
ALLOCATION = f"{W}_ff_polreasoningw16"
ARMS = (1, 2, 3)

PERSONA = (
    "dvage",
    "sex",
    "gor_dv",
    "jbstat",
    "hiqual_dv",
    "mastat_dv",
    "racel_dv",
    "nchild_dv",
)


def person_hash(pidp: int) -> str:
    """Same construction as `scripts/build_profiles.py`. Never the raw `pidp`."""
    return "ip_" + hashlib.sha256(f"ukds6849:{pidp}".encode()).hexdigest()[:12]


def derived_name() -> str:
    return f"polreasoning_w{WAVE}-derived.sav"


def _joined() -> tuple[pd.DataFrame, dict]:
    ind = spss.read(STATA / f"{W}_indresp_ip.dta")
    hh = spss.read(STATA / f"{W}_hhsamp_ip.dta").df[[f"{W}_hidp", ALLOCATION]]
    df = ind.df.merge(hh, on=f"{W}_hidp", how="left", validate="many_to_one")
    if df[ALLOCATION].isna().any():
        raise ValueError(f"{int(df[ALLOCATION].isna().sum())} respondents with no household row")
    return df, ind.value_labels


def derive() -> tuple[pd.DataFrame, dict[str, dict[float, str]]]:
    df, value_labels = _joined()
    out = pd.DataFrame({"person": [person_hash(int(p)) for p in df["pidp"]]})
    out["version"] = df[ALLOCATION].to_numpy().astype(float)
    out["petition"] = df[f"{W}_petition"].to_numpy().astype(float)
    for v in PERSONA:
        out[v] = df[f"{W}_{v}"].to_numpy()
    out["wave"] = WAVE
    out["year"] = YEAR
    labels: dict[str, dict[float, str]] = {}
    for v in PERSONA:
        got = value_labels.get(f"{W}_{v}")
        if got:
            labels[v] = dict(got)
    labels["version"] = {1.0: "Control", 2.0: "Remain version", 3.0: "Leave version"}
    return out, labels


def _flat(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def wording_problems() -> list[str]:
    """The recipe's words against the questionnaire's PETITION block."""
    quex = QUEX.read_text()
    start = quex.index("Question: scapoliticalreasoning_ip16.PETITION")
    block = _flat(quex[start : quex.index("Use:        Ask PETITION", start)])
    rec = recipe.load(RECIPE)
    problems = []
    shared = _flat(rec.condition.shared_context or "")
    if not shared or f"Text: {shared}" not in block:
        problems.append("shared context is not the start of PETITION's Text")
    for arm in rec.condition.arms:
        text = _flat(arm.text)
        if arm.raw == 1:
            if text:
                problems.append("the control arm carries text")
            continue
        if f"{text} {{if ff_polreasoningw16 = {arm.raw}}}" not in block:
            problems.append(f"arm {arm.raw}: not under its own routing code")
    for o in rec.outcomes:
        for code, label in ((o.scale.min, o.scale.min_label), (o.scale.max, o.scale.max_label)):
            if f"{code} {label} {label}" not in block:
                problems.append(f"task {o.task_num}: option {code} {label!r} not in the options")
        # A page number may fall between the question and its options.
        if not re.search(re.escape(_flat(o.question)) + r" (\d+ )?Options:", block):
            problems.append(f"task {o.task_num}: question not found before the options")
    return problems


def check() -> int:
    df, _ = _joined()
    answered = df[f"{W}_petition"] > 0
    by_arm = df[answered].groupby(ALLOCATION).size().to_dict()
    unallocated = int(sum(n for a, n in by_arm.items() if a not in ARMS))
    print(f"  answers by allocation: {by_arm}")
    print(f"  {unallocated} answers from households with no allocation (excluded)")
    problems = wording_problems()
    for p in problems:
        print(f"  WORDING: {p}")
    print(f"  wording against the questionnaire: {'AGREES' if not problems else 'DISAGREES'}")
    return len(problems)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="verify join and wording")
    ap.add_argument("--write", action="store_true", help="write the derived .sav file")
    args = ap.parse_args()
    if args.check and check():
        raise SystemExit("the recipe's wording disagrees with the questionnaire")
    df, labels = derive()
    usable = df["version"].isin(ARMS) & (df["petition"] > 0)
    print(f"wave {WAVE}: {len(df):,} respondents, {int(usable.sum()):,} allocated answers")
    if args.write:
        path = OUT / derived_name()
        pyreadstat.write_sav(df, str(path), variable_value_labels=labels)
        print(f"  wrote {path.relative_to(REPO)}")


if __name__ == "__main__":
    main()
