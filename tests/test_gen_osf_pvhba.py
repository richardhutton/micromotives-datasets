"""The osf_pvhba recipe (Recchia, Schneider & Freeman 2021, BMJ Open): a COVID-19 test result
for 'John', positive or negative, with no explanation or one of four.

The generator reads each person's arm from the two Qualtrics randomisers and the texts from the
BMJ Open supplement. These tests stop a hand edit drifting from it and check, from the BUILT
rows, the numbers the article prints:

- Table 4: the ten cell counts;
- Table 7: mean agreement that John should isolate, in all ten cells (two decimals);
- Table 9: how many answered 0, 100 and 48-52 on the chance item, in all ten cells;
- Table 5: means by result (chance, quality rescaled to 1-7, the trustworthiness index,
  isolation); Table 6: the index and isolation by explanation.

The article's numbers are transcribed here, not imported from the generator, so a change there
cannot pass silently. Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_pvhba.py"
BUILT = REPO / "data" / "processed" / "osf_pvhba.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_pvhba", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_pvhba"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()

WORDING = {"none": "Control", "cdc": "USA", "nhs": "UK", "nz_ministry_of_health": "NZ",
           "nhs_experimental": "Experimental"}  # fmt: skip
# Table 4: wording -> (positive, negative).
TABLE4 = {"Control": (156, 200), "USA": (165, 177), "UK": (165, 178), "NZ": (186, 159),
          "Experimental": (200, 158)}  # fmt: skip
# Table 7: mean agreement with 'John should now isolate himself', (positive, negative).
TABLE7 = {"Control": (88.07, 46.38), "USA": (87.62, 54.10), "UK": (83.27, 48.84),
          "NZ": (85.44, 57.46), "Experimental": (83.62, 49.81)}  # fmt: skip
# Table 9: (result, wording) -> (n answering 48-52, n answering 0, n answering 100).
TABLE9 = {
    ("positive", "Control"): (25, 0, 24), ("positive", "USA"): (37, 1, 26),
    ("positive", "NZ"): (30, 0, 12), ("positive", "UK"): (39, 1, 40),
    ("positive", "Experimental"): (57, 2, 28),
    ("negative", "Control"): (59, 15, 3), ("negative", "USA"): (61, 14, 1),
    ("negative", "NZ"): (36, 7, 1), ("negative", "UK"): (58, 27, 0),
    ("negative", "Experimental"): (41, 11, 0),
}  # fmt: skip
# Table 5: (positive, negative) means. Q1 chance, Q2 quality (1-7), Q3 index, Q4 isolate.
TABLE5 = {"Q1": (72.96, 38.38), "Q2": (5.21, 4.83), "Q3": (5.17, 4.75), "Q4": (85.50, 51.09)}
# Table 6: means by wording, Q3 index and Q4 isolate.
TABLE6 = {
    "Q3": {"Control": 4.96, "USA": 4.96, "NZ": 4.81, "UK": 5.10, "Experimental": 4.96},
    "Q4": {"Control": 64.65, "USA": 70.27, "NZ": 72.54, "UK": 65.40, "Experimental": 68.70},
}


def test_recipe_is_generated() -> None:
    assert gen.RECIPE.read_text() == gen.render()


def test_coded_file_is_generated() -> None:
    if not (gen.RAW / gen.DATA).exists():
        pytest.skip("osf_pvhba not fetched")
    on_disk = pd.read_csv(gen.RAW / gen.DATA_FILE)
    fresh = gen.prep()
    fresh.to_csv(tmp := gen.RAW / ".fresh.csv", index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


def test_arm_texts() -> None:
    cond = gen.recipe()["condition"]
    assert cond["shared_context"].endswith(
        "John takes the COVID-19 (swab) test to see whether he currently has the virus, and it is"
    )
    arms = {(a["factors"]["result"], a["factors"]["explanation"]): a["text"] for a in cond["arms"]}
    assert len(arms) == 10
    assert arms[("positive", "none")] == "positive."
    assert arms[("negative", "none")] == "negative."
    for (result, _wording), text in arms.items():
        assert text.startswith(f"{result}.")
        assert text.count("positive.") + text.count("negative.") >= 1
    # The four explanations are distinct, and each arm pair shares its explanation.
    bodies = {w: arms[("positive", w)][len("positive.") :] for _, w in arms}
    assert len(set(bodies.values())) == 5
    for w in bodies:
        assert arms[("negative", w)][len("negative.") :] == bodies[w]
    assert "almost certainly had coronavirus" in bodies["nhs_experimental"]
    assert "almost certainly" not in bodies["nhs"]
    assert "No viral test is 100% accurate." in bodies["nz_ministry_of_health"]
    assert "you probably were not infected" in bodies["cdc"]


def test_word_counts_match_the_supplement() -> None:
    # The supplement's reading-time table: 225, 443, 548, 613 words.
    printed = {"cdc": 225, "nhs": 443, "nz_ministry_of_health": 548, "nhs_experimental": 613}
    for level, _block, _sfx, text, _n in gen.WORDINGS.values():
        if level in printed:
            words = [w for w in text.split() if w not in {"•", "–"}]
            assert len(words) == printed[level], level


@pytest.fixture(scope="module")
def wide() -> pd.DataFrame:
    if not BUILT.exists():
        pytest.skip("osf_pvhba not built")
    b = pd.read_parquet(BUILT)
    f = pd.json_normalize(b["factors"].tolist())
    b = b.assign(result=f["result"].to_numpy(), wording=f["explanation"].map(WORDING).to_numpy())
    w = b.pivot_table(
        index=["participant_id", "result", "wording"],
        columns="task_num",
        values="response_num",
        aggfunc="first",
    ).reset_index()
    assert w["participant_id"].is_unique and len(w) == 1744
    w["index"] = (1 + 6 * w[2] / 100 + w[3] + w[4] + w[5]) / 4
    w["quality7"] = 1 + 6 * w[1] / 100
    return w


def test_table4_cells(wide: pd.DataFrame) -> None:
    n = wide.groupby(["wording", "result"]).size()
    for wording, (pos, neg) in TABLE4.items():
        assert (n[(wording, "positive")], n[(wording, "negative")]) == (pos, neg), wording


def test_table7_isolation_means(wide: pd.DataFrame) -> None:
    m = wide.groupby(["wording", "result"])[6].mean()
    for wording, (pos, neg) in TABLE7.items():
        assert round(m[(wording, "positive")], 2) == pos, wording
        assert round(m[(wording, "negative")], 2) == neg, wording


def test_table9_categorical_and_midpoint_counts(wide: pd.DataFrame) -> None:
    for (result, wording), want in TABLE9.items():
        c = wide.loc[(wide["result"] == result) & (wide["wording"] == wording), 0]
        got = (int(c.between(48, 52).sum()), int(c.eq(0).sum()), int(c.eq(100).sum()))
        assert got == want, (result, wording)


def test_table5_and_table6_means(wide: pd.DataFrame) -> None:
    by_result = wide.groupby("result")
    cols = {"Q1": 0, "Q2": "quality7", "Q3": "index", "Q4": 6}
    for q, (pos, neg) in TABLE5.items():
        m = by_result[cols[q]].mean()
        assert (round(m["positive"], 2), round(m["negative"], 2)) == (pos, neg), q
    for q, want in TABLE6.items():
        m = wide.groupby("wording")[cols[q]].mean().round(2).to_dict()
        assert m == want, q


def test_every_person_once_with_all_outcomes(wide: pd.DataFrame) -> None:
    b = pd.read_parquet(BUILT)
    assert len(b) == 1744 * 9 - 2 - 3  # communicators 2 blank, policy 3 blank
    assert b.groupby("task_num").size().to_dict() == {
        **dict.fromkeys(range(7), 1744),
        7: 1742,
        8: 1741,
    }
