"""The zenodo19740275 recipe (present bias over effort: real-effort job sliders over three days).

The generator holds every word of the condition and outcome; these tests stop a hand edit
drifting from it, and check the words and numbers the rows rest on:

- the recipe and the coded file are what the generator writes;
- every slider stem and label is the Qualtrics export's own question text, and every passage
  taken from the typed transcription is in it word for word once its wrong dates are read
  as our date clause;
- every built answer is re-derived here from the three raw exports, linked by Prolific ID in
  the authors' id order, without the generator's code;
- the slider disagrees with the survey script's embedded copy exactly where counted, and
  agrees with the authors' file wherever slider and copy agree;
- the authors' Table 2 (fixed effects, 80 people, 3,600 answers) is reproduced from their long
  file, and rerun with the built answers on the same people.

Tests needing the gitignored deposit, the build or pdftotext skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
BUILT = REPO / "data" / "processed" / "zenodo19740275.parquet"


def _module(name: str) -> Any:
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / f"{name}.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _module("gen_zenodo19740275")
needs_raw = pytest.mark.skipif(not gen.EXPORT[1].exists(), reason="zenodo19740275 not fetched")
needs_built = pytest.mark.skipif(not BUILT.exists(), reason="zenodo19740275 not built")
needs_pdf = pytest.mark.skipif(
    not gen.PDFS[1].exists() or shutil.which("pdftotext") is None,
    reason="instruction PDFs or pdftotext not available",
)

# The raw export column of each screen's sliders, written out here rather than read from the
# generator, so a swapped screen in the generator cannot pass by agreeing with itself.
RAW_COLUMNS = {
    "j13": (1, "e13"),
    "j12": (1, "e12"),
    "j11": (1, "e11"),
    "pj22": (1, "p22"),
    "pj23": (1, "p23"),
    "j23": (2, "e23"),
    "j22": (2, "e22"),
    "pj33": (2, "p33"),
    "j33": (3, "Q570"),
}
SCREEN_ORDER = ["j13", "j12", "j11", "pj22", "pj23", "j23", "j22", "pj33", "j33"]


@needs_raw
def test_recipe_and_coded_file_are_generated() -> None:
    gen.check_instrument()
    wide = gen.derive()
    assert gen.DERIVED.read_text() == gen._csv(wide)
    assert gen.RECIPE.read_text() == gen.render()


@needs_raw
def test_coded_file_holds_no_prolific_id() -> None:
    text = gen.DERIVED.read_text()
    prolific = pd.read_csv(gen.PROLIFIC)["participant_id"].astype(str)
    assert not any(pid in text for pid in prolific)
    assert "PROLIFIC" not in text.upper()


def test_fixed_words_cite_no_page_position_or_slider_mechanics() -> None:
    texts = [a["text"] for a in gen.ARMS] + list(gen.STEMS.values())
    for text in texts:
        assert "next page" not in text
        assert "click the slider" not in text
        assert "Prediction 1" not in text and "Prediction 2" not in text
        assert "July" not in text and "Monday" not in text
        assert not re.search(r"\[|\$\{", text), text[:80]


@needs_pdf
def test_transcribed_passages_are_the_pdf_word_for_word_dates_aside() -> None:
    """Every line we take from the PDFs is in them, once their dates read as our clause."""
    pdf = ""
    for path in gen.PDFS.values():
        pdf += subprocess.run(
            ["pdftotext", "-raw", str(path), "-"], capture_output=True, text=True, check=True
        ).stdout
    pdf = " ".join(pdf.split())
    for date in gen.PDF_DATES:
        pdf = pdf.replace(f"({date})", gen.DATE).replace(date, gen.DATE)
    ours = [
        gen.WORKED_TODAY,
        *gen.DAY3_WORKED.values(),
        gen.PRACTICE,
        gen.DAY1_DECIDED,
        gen.DAY2_DECIDED,
        gen.DAY2_RECAP_WORKED,
        gen.DAY2_RECAP,
        gen.DAY3_RECAP,
        gen.EXAMPLE,
        # From the export's Q599_2 (checked there); the PDF ends the lead with ":" and
        # breaks the run-in heading, and lays the table out without separators.
        "Relationship between Transcription Tasks and Jobs The number of transcription tasks "
        "you need to complete for each number of jobs is calculated in the following table.",
        "What is a Transcription Task? Here is an example:",
        *gen.table_lines(),
    ]
    checked = 0
    for arm in gen.ARMS:
        for line in arm["text"].split("\n"):
            for words in ours:
                if words:
                    line = line.replace(words, "")
            if not line.strip():
                continue
            assert line.strip() in pdf, line
            checked += 1
    assert checked > 200


@needs_raw
def test_instrument_check_fails_on_a_changed_stem(monkeypatch: pytest.MonkeyPatch) -> None:
    gen.check_instrument()
    monkeypatch.setitem(gen.STEMS, "j12", gen.STEMS["j12"].replace("tomorrow,", "tomorrow"))
    with pytest.raises(AssertionError):
        gen.check_instrument()


def _independent_answers() -> pd.DataFrame:
    """Every slider answer, read from the raw exports with no generator code."""
    rd = {d: pd.read_excel(gen.EXPORT[d], header=0, skiprows=[1]) for d in (1, 2, 3)}
    d3 = rd[3]
    f3 = d3[(d3["Status"] != "Survey Preview") & (d3["Finished"] == True)]  # noqa: E712
    pids = f3["PROLIFIC_PID"].tolist()[1:]
    assert len(pids) == 159
    by_day = {}
    for d in (1, 2):
        x = rd[d][(rd[d]["Status"] == "IP Address") & (rd[d]["Finished"] == True)]  # noqa: E712
        by_day[d] = x.drop_duplicates("PROLIFIC_PID").set_index("PROLIFIC_PID").loc[pids]
    by_day[3] = f3.set_index("PROLIFIC_PID").loc[pids]
    rows = []
    for i, _pid in enumerate(pids):
        t = 0
        for screen in SCREEN_ORDER:
            day, col = RAW_COLUMNS[screen]
            for k in range(1, 6):
                rows.append((i + 1, t, int(by_day[day][f"{col}_{k}"].iloc[i])))
                t += 1
    return pd.DataFrame(rows, columns=["pid", "task_num", "answer"])


@needs_raw
@needs_built
def test_every_built_answer_is_the_raw_slider() -> None:
    built = pd.read_parquet(BUILT)
    assert len(built) == 7155 and built["participant_id"].nunique() == 159
    built = built.assign(
        pid=built["participant_id"].astype(str).str.extract(r"(\d+)$")[0].astype(int)
    )
    got = built[["pid", "task_num", "response"]].assign(
        response=lambda d: d["response"].astype(int)
    )
    want = _independent_answers()
    merged = want.merge(got, on=["pid", "task_num"], how="outer", validate="1:1")
    assert merged["response"].notna().all() and merged["answer"].notna().all()
    assert (merged["response"] == merged["answer"]).all()


@needs_raw
@needs_built
def test_rows_carry_their_stage_their_history_and_their_slider() -> None:
    built = pd.read_parquet(BUILT)
    built["pid"] = built["participant_id"].astype(str).str.extract(r"(\d+)$")[0].astype(int)
    coded = pd.read_csv(gen.DERIVED).set_index("pid")
    stage_of = {o["task_num"]: o["condition_var"] for o in gen.outcomes()}
    text_of = {a["code"] - 1: a["text"] for a in gen.ARMS}
    w1, w2 = (s.to_numpy() for s in gen.worked(gen.sample()[1]))
    assert (w1.sum(), w2.sum(), (w1 & w2).sum()) == (150, 150, 149)
    for t, g in built.groupby("task_num"):
        want = coded.loc[g["pid"], stage_of[t]].to_numpy() - 1
        assert (g["condition_num"].to_numpy() == want).all()
        assert (g["condition"] == g["condition_num"].map(text_of)).all()
        did = g["condition"].str.contains(gen.WORKED_TODAY, regex=False)
        if t >= 15 and t < 25:
            assert (did.to_numpy() == w1[g["pid"].to_numpy() - 1]).all()
        if t >= 35 and t < 40:
            assert (did.to_numpy() == w2[g["pid"].to_numpy() - 1]).all()
        screen = SCREEN_ORDER[t // 5]
        wage = gen.WAGES[t % 5]
        assert set(g["outcome"].str.split("\n").str[-1].str.split(" Only return").str[0]) == {
            gen.FIELD.format(label=gen.label_for(screen, wage))
        }
    assert set(built["scale_min"]) == {3} and set(built["scale_max"]) == {13}


@needs_raw
def test_slider_copy_and_authors_disagree_exactly_where_counted() -> None:
    _pids, recs = gen.sample()
    ours = gen.answers(recs)
    copy = gen.copies(recs)
    theirs = pd.read_csv(gen.CLEANED)
    cols = list(ours.columns)
    w = ours[cols].to_numpy(float)
    c = copy[cols].to_numpy(float)
    a = theirs[cols].to_numpy(float)
    assert np.isnan(c).sum() == 388
    differ = (w != c) & ~np.isnan(c)
    assert differ.sum() == 493 and differ.any(axis=1).sum() == 78
    agree = (w == c) & ~np.isnan(a)
    assert agree.sum() == 6240 and (a[agree] == w[agree]).all()
    # The copy, not the slider, decided day 1's work (where the draw was recorded).
    d1 = recs[1]
    drawn = pd.to_numeric(d1["Random1-7Tuesday"], errors="coerce").to_numpy()
    jobs = pd.to_numeric(d1["JobsDay1"], errors="coerce").to_numpy()
    ok = ~np.isnan(jobs) & ~np.isnan(drawn)
    idx = drawn[ok].astype(int) - 1
    j11 = [f"j11_{k}" for k in range(1, 6)]
    assert ok.sum() == 150
    assert (copy[j11].to_numpy()[ok, :][np.arange(ok.sum()), idx] == jobs[ok]).all()
    assert (ours[j11].to_numpy()[ok, :][np.arange(ok.sum()), idx] == jobs[ok]).sum() == 141


FE_X = ["wage", "efnp", "efp", "mfnp", "mfp", "distance"]
# The accepted manuscript's Table 2, Jobs column (two decimals as printed).
TABLE2 = {"wage": 0.42, "efnp": 0.52, "efp": 0.33, "mfnp": -0.05, "mfp": -0.07, "distance": 0.12}


def _fe(d: pd.DataFrame, y: str) -> dict[str, float]:
    cols = [*FE_X, y]
    dm = d[cols] - d.groupby("id")[cols].transform("mean")
    b, *_ = np.linalg.lstsq(dm[FE_X].to_numpy(float), dm[y].to_numpy(float), rcond=None)
    return dict(zip(FE_X, b.tolist(), strict=True))


def _screen(row: pd.Series) -> str:
    dd, de = int(row["decisionday"]), int(row["distance_effort"])
    if row["prediction"]:
        return f"pj{dd + 1}{dd + 1 + de}"
    return f"j{dd}{dd + de}"


@needs_raw
@needs_built
def test_table2_reproduced_and_rerun_on_the_built_answers() -> None:
    long = pd.read_csv(gen.LONG)
    sel = pd.read_csv(gen.PKG / "analysis" / "step3_stata" / "selection90.csv")
    d = long[long["id"].isin(sel.loc[sel["selection"] == 1, "id"])].copy()
    assert d["id"].nunique() == 80 and len(d) == 3600
    d["distance"] = d["distance_money"] - d["distance_effort"]
    theirs = _fe(d, "effort")
    for k, v in TABLE2.items():
        assert round(theirs[k], 2) == v, (k, theirs[k])

    built = pd.read_parquet(BUILT)
    built["pid"] = built["participant_id"].astype(str).str.extract(r"(\d+)$")[0].astype(int)
    built["var"] = [f"{SCREEN_ORDER[t // 5]}_{t % 5 + 1}" for t in built["task_num"]]
    ours = built.set_index(["pid", "var"])["response"].astype(int)
    d["var"] = [f"{_screen(r)}_{(int(r['wage']) + 1) // 2}" for _, r in d.iterrows()]
    d["built"] = [ours[(i, v)] for i, v in zip(d["id"], d["var"], strict=True)]
    # On these 80 people the authors' values and the slider agree on all but a few answers.
    assert (d["built"] != d["effort"]).sum() == 130
    rerun = _fe(d, "built")
    assert rerun["efnp"] > 0.3 and rerun["efp"] > 0.15  # present bias over effort survives
    assert {k: round(v, 3) for k, v in rerun.items()} == RERUN


# The same regression on the built (slider) answers: present bias over effort and partial
# sophistication remain, money stays near zero.
RERUN = {
    "wage": 0.433,
    "efnp": 0.677,
    "efp": 0.367,
    "mfnp": -0.136,
    "mfp": 0.006,
    "distance": 0.197,
}


@needs_built
def test_persona_is_day_one_demographics_and_prolific_age() -> None:
    built = pd.read_parquet(BUILT)
    text = built["persona_text"]
    assert text.str.contains("Gender:").all()
    assert text.str.contains("Age:").sum() == 43 * 45
    assert not text.str.contains("CONSENT REVOKED").any()
