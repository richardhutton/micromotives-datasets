"""Derive the name-generator outcome for 6esdw (TESS3 214, Lee) and join its two files.

Two problems the recipe schema cannot solve on its own:

1. The deposit ships the study in TWO .sav files: `TESS3_214_Lee_Combined_Final_Data.sav`
   (1,055 respondents, all eight arms, 8 Sep - 5 Oct 2016) and
   `TESS3_214_Lee_Extra_Interviews.sav` (276 more, arms 5-8 only, 27-28 Sep 2016).
   CaseIDs do not overlap. A recipe names one `data_file`, so this script stacks them.

2. The study's own outcome is the size of the discussion network a respondent named:
   one name box at Q6 (or the box "I have not discussed ... with anyone"), then up to
   five "Anyone else?" screens, Q7_1..Q7_5 (code 1 "Add additional name in the box",
   2 "I have no more names to add"). That is not one column. `names_count` is
   (Q6 == 1) + the number of Q7_k == 1, i.e. 0-6. Q9 of the questionnaire offers six
   name slots, which is why the file holds no Q7_6.

Verified before writing (`_verify`): `names_count` equals the number of non-blank name
strings (Q6_Name, Q7_k_Name) for every one of the 1,331 respondents, and nobody has a
Q7_k answered without having added a name on every earlier screen. The name strings
themselves are NOT written to the derived file: they are respondents' contacts' names and
the recipe needs only their number.

Every original value label and column label is carried through (`pyreadstat.write_sav`),
taking the Combined file's labels where the two differ (XTESS214 says "After Debate" in
one and "Around" in the other; the codes agree).

Run:  uv run python scripts/derive_6esdw.py
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import pyreadstat

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
RAW = REPO / "data" / "raw" / "6esdw"
SRC_MAIN = RAW / "TESS3_214_Lee_Combined_Final_Data.sav"
SRC_EXTRA = RAW / "TESS3_214_Lee_Extra_Interviews.sav"
DST = RAW / "6esdw_derived.sav"

NAME_COLS = ["Q6_Name"] + [f"Q7_{k}_Name" for k in range(1, 6)]


def _count(df: pd.DataFrame) -> pd.Series:
    n = (df["Q6"] == 1).astype(int)
    for k in range(1, 6):
        n += (df[f"Q7_{k}"] == 1).astype(int)
    return n


def _verify(df: pd.DataFrame, n: pd.Series) -> None:
    typed = pd.concat(
        [(df[c].fillna("").astype(str).str.strip() != "").astype(int) for c in NAME_COLS], axis=1
    ).sum(axis=1)
    bad = int((typed != n).sum())
    if bad:
        raise AssertionError(f"{bad} respondents: names_count disagrees with the name strings")
    # Q7_k is only asked after a name was added on every earlier screen.
    prev_added = df["Q6"] == 1
    for k in range(1, 6):
        asked = df[f"Q7_{k}"].notna()
        if bool((asked & ~prev_added).any()):
            raise AssertionError(f"Q7_{k} answered without a name added on the screen before")
        prev_added = df[f"Q7_{k}"] == 1
    if df["Q6"].isna().any():
        raise AssertionError("a respondent never answered Q6")
    print(f"OK: names_count agrees with the typed names for all {len(df)} respondents")


def main() -> None:
    main_ds = spss.read(SRC_MAIN)
    extra_ds = spss.read(SRC_EXTRA)
    if set(main_ds.df["CaseID"]) & set(extra_ds.df["CaseID"]):
        raise AssertionError("CaseIDs overlap between the two files")
    df = pd.concat([main_ds.df, extra_ds.df], ignore_index=True)
    n = _count(df)
    _verify(df, n)

    keep = [c for c in main_ds.df.columns if c not in NAME_COLS]
    keep = [
        c for c in keep if df[c].dtype != object and not str(df[c].dtype).startswith("datetime")
    ]
    out = df[keep].copy()
    out["names_count"] = n.astype(float)
    out["source_file"] = [1.0] * len(main_ds.df) + [2.0] * len(extra_ds.df)

    col_labels = {c: main_ds.column_labels.get(c) or c for c in keep}
    col_labels["names_count"] = "Derived: number of names given at Q6/Q7_1-Q7_5 (0-6)"
    col_labels["source_file"] = "Derived: 1 Combined_Final_Data, 2 Extra_Interviews"
    vlabels = {c: v for c, v in main_ds.value_labels.items() if c in keep and v}
    pyreadstat.write_sav(
        out,
        str(DST),
        column_labels=[col_labels[c] for c in out.columns],
        variable_value_labels=vlabels,
    )
    print(f"wrote {DST} ({len(out)} rows, {len(out.columns)} columns)")


if __name__ == "__main__":
    main()
