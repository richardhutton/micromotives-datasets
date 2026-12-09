"""When each experiment was run: data/catalog/study_dates.json (rich, 9 Dec 2026).

    uv run scripts/study_dates.py

For temporal grounding: people answer differently in different years. The export carries the
result as two columns, `date` and `date_source`; no prompt changes.

- `date`: ISO 8601 at the precision the source supports, never more: a day range
  ("2015-06-12/2015-08-08"), a month or month range ("2017-10", "2017-04/2017-05"), or a year.
- `date_source`: `fielded` (the study's own fielding dates) or `published` (only the paper's or
  the deposit's year is known, so the study ran no later than that).
- `source`: where the date came from, for a reader to check.

In order of preference:
1. The data file's own interview timestamps (TESS's tm_start/tm_finish, STARTDT/ENDDT and the
   like): the first and last interview day. Aggregates only; no respondent value is printed.
2. The fielding month in backgrounds.json (`when`), which is sourced there.
3. MANUAL: read by hand from a field report or the paper, with the place it was read.
A recipe with none of these gets no entry. Never a guess.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "catalog" / "study_dates.json"
BACKGROUNDS = ROOT / "data" / "catalog" / "backgrounds.json"
STUDY_OF_RECIPE = ROOT / "data" / "catalog" / "splits" / "study_of_recipe.json"

# Interview timestamp variables, by exact name (case-insensitive), with optional wave suffix.
# Only start and end times of the interview itself: STARTDT_TAX and the like are questions.
STAMP = re.compile(
    r"^(tm_start|tm_finish|startdt|enddt|dt_start|dt_end|respdate|startdate|"
    r"enddate|date_t\d*beg|date_t\d*end)(_\d+)?$",
    re.I,
)

MONTHS = {
    m: i
    for i, m in enumerate(
        [
            "January",
            "February",
            "March",
            "April",
            "May",
            "June",
            "July",
            "August",
            "September",
            "October",
            "November",
            "December",
        ],
        1,
    )
}

# Read by hand (rich asked for every study, 9 Dec 2026). Each with where it was read.
MANUAL: dict[str, dict[str, str]] = {
    "y9nb7": {
        "date": "2021-01-21/2021-02-22",
        "date_source": "fielded",
        "source": "8041.074 TESS Wolbrecht Project Report.pdf: 'in field from Thursday, "
        "January 21, 2021 through Monday, February 22, 2021'",
    },
    "4w9pz": {
        "date": "2020-12-28/2021-03-23",
        "date_source": "fielded",
        "source": "8041.70 TESS HECHT Project Report.pdf: 'in field from Monday, December "
        "28, 2020 through Tuesday, March 23rd'",
    },
    "5vm8g": {
        "date": "2017-06-20/2017-07-10",
        "date_source": "fielded",
        "source": "8041.007 TESS Haaland Field Report v1.pdf (dated July 11, 2017): 'in "
        "field from Tuesday, June 20th through Monday, July 10th'",
    },
    "6esdw_namegen": {
        "date": "2016-09-08/2016-10-05",
        "date_source": "fielded",
        "source": "TESS3_214_Lee_Combined_Final_Data.sav, tm_start/tm_finish "
        "(the recipe reads a derived file without them)",
    },
    "6esdw_politics": {
        "date": "2016-09-08/2016-10-05",
        "date_source": "fielded",
        "source": "TESS3_214_Lee_Combined_Final_Data.sav, tm_start/tm_finish "
        "(the recipe reads a derived file without them)",
    },
    "zenodo6572717": {
        "date": "2021-02",
        "date_source": "fielded",
        "source": "recipe notes, from the deposit and Nicholson et al. 2023: "
        "'Qualtrics research panels, February 2021'",
    },
    "osf_ct8ae_maxdiff": {
        "date": "2023-10-24/2023-10-25",
        "date_source": "fielded",
        "source": "recipe notes, from Liang, Glover & Hawkins 2026 "
        "(Experiment 1b): 'QuestionPro survey on Prolific, 24-25 "
        "Oct 2023'",
    },
    "PMV0TG": {
        "date": "2021",
        "date_source": "published",
        "source": "Duch et al., PNAS 2021; the fielding dates are not stated in the deposit",
    },
    "zenodo10641548": {
        "date": "2024",
        "date_source": "published",
        "source": "Hare et al., Proc. R. Soc. B 291 (2024); fielding dates not "
        "stated in the deposit or paper",
    },
    "figshare_32935409_maxdiff": {
        "date": "2026",
        "date_source": "published",
        "source": "Figshare deposit 10.48420/32935409, 29 July 2026; "
        "no paper found and no fielding date stated",
    },
}


# TESS 082, 083 and 084 were fielded in one NORC AmeriSpeak omnibus (their recipe notes, from the
# project report header): 28 May to 21 June 2021.
OMNIBUS_2021 = {
    "date": "2021-05-28/2021-06-21",
    "date_source": "fielded",
    "source": "recipe notes, from the NORC project report 8041.082-084: 'fielded 28 May - 21 "
    "June 2021' (one omnibus for TESS 082 Utych, 083 Fahey, 084 Groenendyk)",
}
for _r in ("9tv2b", "ncs7k", "ar9e3_interest", "ar9e3_pre"):
    MANUAL[_r] = OMNIBUS_2021

# ResearchBox: the built files are derived and carry no interview dates. Where the box names a
# published paper, its year is a "no later than" date (from each recipe's notes). Boxes naming
# no paper (124, 2057, 2170, 482, 547, 809) and 3520 (no year stated) get no date.
RESEARCHBOX_PUBLISHED = {
    "researchbox1032": ("2024", "Evangelidis 2024, Marketing Science 43(2)"),
    "researchbox108": ("2024", "Barnes & Shavitt 2024, Journal of Consumer Research 51(2)"),
    "researchbox196": ("2024", "Mehr & Simmons 2024, Journal of Consumer Research 51(4)"),
    "researchbox231": ("2022", "De La Rosa & Tully 2022, Journal of Consumer Research 48(6)"),
    "researchbox2562": ("2026", "Evangelidis 2026, Journal of Consumer Research"),
    "researchbox3251": ("2025", "Cheng & Stadler Blank 2025, Journal of Marketing Research 62(3)"),
    "researchbox3299": ("2025", "Gaertig & Simmons 2025, Journal of Consumer Research"),
    "researchbox348": ("2022", "Chin et al. 2022, J. Experimental Psychology: Applied 28(4)"),
    "researchbox402": ("2022", "Gunadi & Evangelidis 2022, Journal of Marketing Research 59(3)"),
    "researchbox755": ("2026", "Hu, Moon & VanEpps 2026, Psychological Science"),
}


def stamp_range(recipe: dict[str, Any]) -> tuple[str, str] | None:
    """First and last interview day from the data file's own timestamps, or None."""
    raw = ROOT / "data" / "raw" / recipe["study_id"]
    name = Path(str(recipe.get("data_file", ""))).name
    files = [p for p in raw.rglob("*") if p.name == name] if raw.exists() and name else []
    if not files:
        return None
    f = files[0]
    try:
        if f.suffix.lower() == ".sav":
            _, meta = pyreadstat.read_sav(str(f), metadataonly=True)
            cols = [c for c in meta.column_names if STAMP.match(c)]
            if not cols:
                return None
            df, _ = pyreadstat.read_sav(str(f), usecols=cols)
        elif f.suffix.lower() == ".dta":
            df = pd.read_stata(f, convert_categoricals=False)
            df = df[[c for c in df.columns if STAMP.match(c)]]
        elif f.suffix.lower() in (".csv", ".tab", ".tsv"):
            head = pd.read_csv(f, nrows=0, sep=None, engine="python")
            cols = [c for c in head.columns if STAMP.match(str(c))]
            if not cols:
                return None
            df = pd.read_csv(f, usecols=cols, sep=None, engine="python")
        else:
            return None
    except Exception:
        return None
    days = []
    for c in df.columns:
        s = df[c].dropna()
        if s.empty:
            continue
        d = (
            pd.to_datetime(s.astype(str), errors="coerce", format="mixed")
            if not pd.api.types.is_datetime64_any_dtype(s)
            else s
        )
        d = d.dropna()
        d = d[(d.dt.year >= 1990) & (d.dt.year <= 2026)]
        if len(d) >= 0.5 * len(s):
            days += [d.min(), d.max()]
    if not days:
        return None
    return str(min(days).date()), str(max(days).date())


def month_text(when: str) -> str | None:
    """'October 2017' -> 2017-10; 'April to May 2017' (en dash) -> 2017-04/2017-05;
    'August to November 2003' likewise; a bare year -> the year. Anything else: None."""
    w = when.replace("–", "-").strip()
    m = re.fullmatch(r"([A-Z][a-z]+)\s+(\d{4})", w)
    if m and m.group(1) in MONTHS:
        return f"{m.group(2)}-{MONTHS[m.group(1)]:02d}"
    m = re.fullmatch(r"([A-Z][a-z]+)\s*-\s*([A-Z][a-z]+)\s+(\d{4})", w)
    if m and m.group(1) in MONTHS and m.group(2) in MONTHS:
        y = int(m.group(3))
        a, b = MONTHS[m.group(1)], MONTHS[m.group(2)]
        y0 = y - 1 if a > b else y  # 'November-February 2013' spans the new year
        return f"{y0}-{a:02d}/{y}-{b:02d}"
    m = re.fullmatch(r"([A-Z][a-z]+)\s+(\d{4})\s*-\s*([A-Z][a-z]+)\s+(\d{4})", w)
    if m and m.group(1) in MONTHS and m.group(3) in MONTHS:
        return f"{m.group(2)}-{MONTHS[m.group(1)]:02d}/{m.group(4)}-{MONTHS[m.group(3)]:02d}"
    if re.fullmatch(r"\d{4}", w):
        return w
    return None


def main() -> None:
    recipes = sorted(json.loads(STUDY_OF_RECIPE.read_text()))
    bg = json.loads(BACKGROUNDS.read_text())["recipes"]
    out: dict[str, dict[str, str]] = {}
    unparsed = []
    for name in recipes:
        path = ROOT / "recipes" / f"{name}.yaml"
        if not path.exists():
            continue
        recipe = yaml.load(path.read_text(), Loader=yaml.CSafeLoader)
        if name in MANUAL:
            out[name] = MANUAL[name]
            continue
        if recipe["study_id"] in RESEARCHBOX_PUBLISHED:
            year, paper = RESEARCHBOX_PUBLISHED[recipe["study_id"]]
            out[name] = {
                "date": year,
                "date_source": "published",
                "source": f"recipe notes: {paper}",
            }
            continue
        got = stamp_range(recipe)
        if got:
            a, b = got
            out[name] = {
                "date": a if a == b else f"{a}/{b}",
                "date_source": "fielded",
                "source": f"{recipe['data_file']}: first and last interview timestamp",
            }
            continue
        when = (bg.get(name) or {}).get("when")
        if when:
            iso = month_text(when)
            if iso:
                out[name] = {
                    "date": iso,
                    "date_source": "fielded",
                    "source": f"backgrounds.json: '{when}'",
                }
            else:
                unparsed.append((name, when))
    OUT.write_text(
        json.dumps(
            {
                "_about": __doc__.split("\n\n")[1].strip() if __doc__ else "",
                "recipes": out,
            },
            indent=1,
            ensure_ascii=False,
        )
        + "\n"
    )
    print(f"recipes {len(recipes)}, with a date {len(out)}, without {len(recipes) - len(out)}")
    print(
        "by source:",
        Counter(
            v["source"].split(":")[0] if "interview" not in v["source"] else "data timestamps"
            for v in out.values()
        ).most_common(5),
    )
    print("by kind:", Counter(v["date_source"] for v in out.values()))
    if unparsed:
        print("backgrounds 'when' not parsed:", unparsed)
    long_spans = [
        (k, v["date"])
        for k, v in out.items()
        if "/" in v["date"] and int(v["date"].split("/")[1][:4]) - int(v["date"][:4]) >= 1
    ]
    print("spans crossing a year:", long_spans)


if __name__ == "__main__":
    main()
