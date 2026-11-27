"""Derive which day-word each h84nt (TESS2 059, Bryan) respondent saw: DAY_FILL.

Every V/N item reads "[tomorrow's/today's] election". Q's programming note: show
"tomorrow's" if the survey was completed before local midnight on 1/2 November 2010 and
"today's" after, "taking into account timezone differences" (it lists NY, PA, CT, NJ as
GMT-5 and MO as GMT-6). The deposit does not record which word was shown, so it is
inferred here from `tm_finish` and the state.

TIME-ZONE RULE (an inference, not a record). `tm_finish` is read as UTC: the earliest
Missouri start is 19:00:40 (= 2:00pm CDT) and the earliest elsewhere 18:25 (= 2:25pm EDT),
matching Q's "recruited from 2pm local". Local midnight on 2 Nov is then 04:00 UTC in the
four Eastern states and 05:00 UTC in Missouri (daylight time ended on 7 Nov 2010). Q's own
offsets (GMT-5/GMT-6) would put each cut-off one hour later, so both readings are kept:
  earlier cut-off  04:00 UTC (MO 05:00)   later cut-off  05:00 UTC (MO 06:00)
The V/N block comes shortly before the finish, so a 10-minute margin is added on both sides
of the uncertain band:
  1 = tomorrow's   finished more than 10 minutes before the earlier cut-off
  2 = today's      finished 10 minutes or more after the later cut-off
  3 = ambiguous    anything in between (the screen could have shown either)

Everything else in the file is copied unchanged; nothing is dropped.

Run:  uv run python scripts/derive_h84nt.py
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import pyreadstat

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
RAW = REPO / "data" / "raw" / "h84nt"
SRC = RAW / "Tess2_059_Bryan_Client.sav"
DST = RAW / "h84nt_derived.sav"

EASTERN = {21.0, 23.0, 16.0, 22.0}  # NY, PA, CT, NJ (PPSTATEN codes)
MISSOURI = 43.0
MARGIN = pd.Timedelta(minutes=10)


def day_fill(finish: pd.Timestamp, state: float) -> int:
    if state in EASTERN:
        earlier = pd.Timestamp("2010-11-02 04:00:00")
    elif state == MISSOURI:
        earlier = pd.Timestamp("2010-11-02 05:00:00")
    else:
        raise AssertionError(f"state {state} is outside the five sampled states")
    later = earlier + pd.Timedelta(hours=1)
    if finish < earlier - MARGIN:
        return 1
    if finish >= later + MARGIN:
        return 2
    return 3


def main() -> None:
    ds = spss.read(SRC)
    df = ds.df
    if df["tm_finish"].isna().any():
        raise AssertionError("a respondent has no finish time")
    fill = [day_fill(f, s) for f, s in zip(df["tm_finish"], df["PPSTATEN"], strict=True)]
    out = df.copy()
    out["DAY_FILL"] = pd.Series(fill, index=df.index).astype(float)
    counts = out["DAY_FILL"].value_counts().sort_index().to_dict()
    print(f"DAY_FILL: {counts}")

    labels = {c: ds.column_labels.get(c) or c for c in df.columns}
    labels["DAY_FILL"] = "Derived: day-word shown (1 tomorrow's, 2 today's, 3 ambiguous)"
    vlabels = {c: v for c, v in ds.value_labels.items() if v and c in df.columns}
    vlabels["DAY_FILL"] = {1.0: "tomorrow's", 2.0: "today's", 3.0: "ambiguous"}
    pyreadstat.write_sav(
        out,
        str(DST),
        column_labels=[labels[c] for c in out.columns],
        variable_value_labels=vlabels,
    )
    print(f"wrote {DST} ({len(out)} rows, {len(out.columns)} columns)")


if __name__ == "__main__":
    main()
