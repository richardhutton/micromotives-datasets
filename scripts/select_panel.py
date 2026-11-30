"""Pick the British panel of 1,062 from the Innovation Panel, matched to Census 2021.

Design: docs/UK_PANEL_SERIES.md, Part 5. England and Wales only, no party quota (rich,
30 Nov 2026). Each person has at least five experiments, is 18 or over at their latest
wave, and has every quota attribute recorded within the five years up to their latest wave (ethnic group in any year), as
their profile states them. Each is chosen at most once, the hardest
group to fill first.

Each attribute is the person's value at the latest wave that records it. Census
categories the panel does not separate are merged, never split (CLAUDE.md, "Harmonising
persona attributes may only MERGE"): the panel's "GCSE etc" covers census Level 1 and
Level 2, and its "Other qualification" covers Apprenticeship and Other. Marital status is
legal status, as the census counts it; for people living as a couple it comes from the
legal-status questions of the same wave.

Writes data/profiles/panel_selection.json (gitignored: hashed ids and categories) and
prints aggregate counts only: pool, target and achieved per category.

    uv run scripts/select_panel.py
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_panel_profiles as b

N = 1062
MIN_EXPERIMENTS = 5
# The profile builder reads the questionnaires of waves 8 and 10 to 17 (waves 1 to 7 and 9
# use a layout it does not parse), so people last interviewed long ago get thin profiles.
# Wave 11 (2019) is the cut-off: from wave 13 the "No qualifications" quota cannot be filled
# (167 of 190); from wave 11 every quota fills within a few places (rich, 30 Nov 2026).
MIN_LATEST_WAVE = 11
OUT = b.REPO / "data" / "profiles" / "panel_selection.json"

# Census 2021, adults 18+, England and Wales (UK_PANEL_SERIES Part 5), as shares.
TARGETS: dict[str, dict[str, float]] = {
    "age": {
        "18-24": 10.5,
        "25-34": 17.1,
        "35-44": 16.4,
        "45-54": 16.8,
        "55-64": 15.9,
        "65+": 23.4,
    },
    "sex": {"Female": 51.6, "Male": 48.4},
    "region": {
        "South East": 15.5,
        "London": 14.6,
        "North West": 12.4,
        "East of England": 10.6,
        "West Midlands": 9.9,
        "South West": 9.8,
        "Yorkshire and the Humber": 9.2,
        "East Midlands": 8.2,
        "Wales": 5.3,
        "North East": 4.5,
    },
    "ethnicity": {"White": 83.9, "Asian": 8.6, "Black": 3.7, "Other": 2.0, "Mixed": 1.9},
    "education": {
        "Degree or Level 4+": 34.7,
        "Level 3 (A levels)": 17.3,
        "Level 1 or 2 (GCSEs)": 12.3 + 9.6,
        "Apprenticeship or other": 5.4 + 2.8,
        "No qualifications": 17.9,
    },
    "work": {"In employment": 58.5, "Unemployed": 3.3, "Economically inactive": 38.2},
    "marital": {
        "Married or civil partnership": 45.9,
        "Never married": 36.1,
        "Divorced": 9.4,
        "Widowed": 6.3,
        "Separated": 2.3,
    },
}

REGION = {
    1: "North East",
    2: "North West",
    3: "Yorkshire and the Humber",
    4: "East Midlands",
    5: "West Midlands",
    6: "East of England",
    7: "London",
    8: "South East",
    9: "South West",
    10: "Wales",
}
SEX = {1: "Male", 2: "Female"}
# racel_dv. Census 2021 counts Roma (18) as White.
ETHNICITY = {
    **dict.fromkeys([1, 2, 3, 4, 18], "White"),
    **dict.fromkeys([5, 6, 7, 8], "Mixed"),
    **dict.fromkeys([9, 10, 11, 12, 13], "Asian"),
    **dict.fromkeys([14, 15, 16], "Black"),
    **dict.fromkeys([17, 97], "Other"),
}
EDUCATION = {
    1: "Degree or Level 4+",
    2: "Degree or Level 4+",
    3: "Level 3 (A levels)",
    4: "Level 1 or 2 (GCSEs)",
    5: "Apprenticeship or other",
    9: "No qualifications",
}
# jbstat. Census "in employment" includes people temporarily away from a job.
WORK = {
    **dict.fromkeys([1, 2, 5, 9, 10, 11, 12, 13, 14, 15], "In employment"),
    3: "Unemployed",
    **dict.fromkeys([4, 6, 7, 8, 97], "Economically inactive"),
}
# Legal marital status codes (mlstat, ff_marstat, and mastat_dv 1-9 share them).
LEGAL = {
    1: "Never married",
    2: "Married or civil partnership",
    3: "Married or civil partnership",
    4: "Separated",
    7: "Separated",
    5: "Divorced",
    8: "Divorced",
    6: "Widowed",
    9: "Widowed",
}
# marstat names only these legal states unambiguously.
MARSTAT = {1: "Never married", 5: "Divorced", 8: "Divorced", 6: "Widowed", 9: "Widowed"}
LIVING_AS_COUPLE = 10


def age_band(age: int) -> str | None:
    if age < 18:
        return None
    for top, band in ((25, "18-24"), (35, "25-34"), (45, "35-44"), (55, "45-54"), (65, "55-64")):
        if age < top:
            return band
    return "65+"


def valid(x: object) -> int | None:
    v = pd.to_numeric(x, errors="coerce")
    return None if pd.isna(v) or v < 0 else int(v)


def marital(row: pd.Series, w: str) -> str | None:
    m = valid(row.get(f"{w}_mastat_dv"))
    if m is None:
        return None
    if m != LIVING_AS_COUPLE:
        return LEGAL.get(m)
    for col, scheme in (
        (f"{w}_mlstat", LEGAL),
        (f"{w}_ff_marstat", LEGAL),
        (f"{w}_marstat", MARSTAT),
    ):
        code = valid(row.get(col))
        if code is not None and code in scheme:
            return scheme[code]
    return None


def attributes(pool: set[str], min_latest: int = MIN_LATEST_WAVE) -> dict[str, dict[str, str]]:
    """Person -> quota dimension -> category, each from the latest wave that records it."""
    found: dict[str, dict[str, str]] = defaultdict(dict)
    seen: dict[str, dict[str, int]] = defaultdict(dict)  # person -> dimension -> wave
    last: dict[str, int] = {}
    wanted = ["dvage", "sex", "gor_dv", "racel_dv", "hiqual_dv", "jbstat", "mastat_dv"]
    wanted += ["mlstat", "ff_marstat", "marstat"]
    for wv, w in enumerate(b.WAVES, 1):  # oldest first, so later waves overwrite
        f = b.STATA / f"{w}_indresp_ip.dta"
        have = pd.io.stata.StataReader(f).variable_labels()
        cols = [f"{w}_{v}" for v in wanted if f"{w}_{v}" in have]
        d = pd.read_stata(f, columns=["pidp", *cols], convert_categoricals=False)
        d["h"] = d["pidp"].astype(int).map(b.person_hash)
        for _, row in d[d["h"].isin(pool)].iterrows():
            p = found[row["h"]]
            last[row["h"]] = wv
            age = valid(row.get(f"{w}_dvage"))
            values = {
                "age": age_band(age) if age is not None else None,
                "sex": SEX.get(valid(row.get(f"{w}_sex")) or -1),
                "region_code": valid(row.get(f"{w}_gor_dv")),
                "ethnicity": ETHNICITY.get(valid(row.get(f"{w}_racel_dv")) or -1),
                "education": EDUCATION.get(valid(row.get(f"{w}_hiqual_dv")) or -1),
                "work": WORK.get(valid(row.get(f"{w}_jbstat")) or -1),
                "marital": marital(row, w),
            }
            for k, v in values.items():
                if v is not None:
                    p[k] = v  # type: ignore[assignment]
                    seen[row["h"]][k] = wv
    out = {}
    for h, p in found.items():
        # The same window the profile's facts come from (build_panel_profiles.WINDOW), so
        # the profile can state every attribute it was chosen on. Ethnicity is the one
        # taken from any year, as in the profile.
        if last[h] < min_latest:
            continue
        start = last[h] - b.WINDOW + 1
        if any(w < start for k, w in seen[h].items() if k != "ethnicity"):
            continue
        code = p.pop("region_code", None)
        if code is None:
            continue
        p["region"] = REGION.get(int(code))  # type: ignore[assignment]
        if all(p.get(dim) for dim in TARGETS):
            out[h] = {dim: p[dim] for dim in TARGETS}
    return out


def quotas(n: int) -> dict[tuple[str, str], int]:
    """Whole-number targets per category, largest remainder so each dimension sums to n."""
    q = {}
    for dim, shares in TARGETS.items():
        total = sum(shares.values())
        exact = {c: n * s / total for c, s in shares.items()}
        whole = {c: int(x) for c, x in exact.items()}
        spare = n - sum(whole.values())
        for c in sorted(exact, key=lambda c: whole[c] - exact[c])[:spare]:
            whole[c] += 1
        q.update({(dim, c): k for c, k in whole.items()})
    return q


def select(people: dict[str, dict[str, str]], per: pd.Series, n: int) -> list[str]:
    """Greedy quota fill: the category with the least slack (candidates left per place
    left) goes first; within it, the person who fills the most other open places, then
    the most experiments, then the id."""
    need = quotas(n)
    left = dict(people)
    chosen: list[str] = []
    while len(chosen) < n and left:
        avail = Counter((d, c) for p in left.values() for d, c in p.items())
        open_ = [k for k, v in need.items() if v > 0 and avail[k] > 0]
        if not open_:
            break
        hardest = min(open_, key=lambda k: (avail[k] / need[k], k))
        cands = [h for h, p in left.items() if p[hardest[0]] == hardest[1]]

        def score(h: str) -> tuple[int, int, str]:
            fills = sum(need[(d, c)] > 0 for d, c in left[h].items())
            return (-fills, -int(per[h]), h)

        best = min(cands, key=score)
        chosen.append(best)
        for d, c in left.pop(best).items():
            need[(d, c)] -= 1
    return improve(chosen, people, quotas(n))


def improve(
    chosen: list[str], people: dict[str, dict[str, str]], target: dict[tuple[str, str], int]
) -> list[str]:
    """Swap a chosen person for an unchosen one while that lowers the total distance from
    target, summed over every category. The greedy fill ends with the last places taken by
    whoever is left; this repairs that. Deterministic: swaps are tried in id order."""
    got = Counter((d, c) for h in chosen for d, c in people[h].items())
    inside = set(chosen)
    outside = sorted(set(people) - inside)
    changed = True
    while changed:
        changed = False
        for a in sorted(inside):
            pa = people[a]
            for b_ in outside:
                pb = people[b_]
                delta = 0
                for d in TARGETS:
                    ca, cb = pa[d], pb[d]
                    if ca == cb:
                        continue
                    ka, kb = (d, ca), (d, cb)
                    delta += abs(got[ka] - 1 - target[ka]) - abs(got[ka] - target[ka])
                    delta += abs(got[kb] + 1 - target[kb]) - abs(got[kb] - target[kb])
                if delta < 0:
                    for d in TARGETS:
                        got[(d, pa[d])] -= 1
                        got[(d, pb[d])] += 1
                    inside.remove(a)
                    inside.add(b_)
                    outside.remove(b_)
                    outside.append(a)
                    outside.sort()
                    changed = True
                    break
    return [h for h in chosen if h in inside] + sorted(inside - set(chosen))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--n", type=int, default=N)
    ap.add_argument("--min-experiments", type=int, default=MIN_EXPERIMENTS)
    ap.add_argument("--min-latest-wave", type=int, default=MIN_LATEST_WAVE)
    args = ap.parse_args()

    rows = b.experiment_rows()
    per = rows.groupby("person")["experiment"].nunique()
    pool = set(per[per >= args.min_experiments].index)
    people = attributes(pool, args.min_latest_wave)
    chosen = select(people, per, args.n)

    need = quotas(args.n)
    got = Counter((d, c) for h in chosen for d, c in people[h].items())
    have = Counter((d, c) for p in people.values() for d, c in p.items())
    print(
        f"people with {args.min_experiments}+ experiments: {len(pool)}; "
        f"last interviewed in wave {args.min_latest_wave}+, England/Wales, 18+, all attributes: "
        f"{len(people)}; chosen: {len(chosen)}"
    )
    print(f"{'dimension':10} {'category':30} {'pool':>5} {'target':>6} {'achieved':>8}")
    for (d, c), t in need.items():
        print(f"{d:10} {c:30} {have[(d, c)]:5d} {t:6d} {got[(d, c)]:8d}")
    off = sum(abs(got[k] - t) for k, t in need.items())
    print(f"total places off target, all dimensions: {off}")

    OUT.write_text(
        json.dumps(
            {
                "n": len(chosen),
                "min_experiments": args.min_experiments,
                "people": [{"id": h, **people[h]} for h in chosen],
            },
            indent=1,
        )
    )
    print(f"written to {OUT}")


if __name__ == "__main__":
    main()
