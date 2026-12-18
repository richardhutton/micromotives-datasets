"""The osf_n3r5g image recipes (Brick, McDowell & Freeman 2020: fact box or text, ear
infections or the flu jab, YouGov UK) and their checks.

- the recipes, coded CSVs and image-catalogue entries are what the generator writes;
- the generator's instrument check fails when a picture, a number or a wording is wrong;
- within a topic the two arms share every word up to the evidence, and differ only by it;
- every built answer, arm and persona value equals the .sav, read here independently;
- the authors' own knitted results (deposit/baseline markdown output.html) are reproduced
  from the BUILT rows: comprehension by format and topic (the primary outcome), and the
  decision, informed and engagement means by topic and format. Means cannot see the words of
  the condition (ledger: EFXNLX); they check the assignment, the item mapping and the coding.

Tests needing the gitignored deposit or the build skip without them.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

from micromotives_datasets import images as images_mod
from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_n3r5g.py"
RECIPE = {t: REPO / "recipes" / "images" / f"osf_n3r5g_{t}.yaml" for t in ("ear", "flu")}
BUILT = {t: REPO / "data" / "processed" / "images" / f"osf_n3r5g_{t}.parquet" for t in RECIPE}


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_n3r5g", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.SAV.exists(), reason="osf_n3r5g not fetched")
needs_built = pytest.mark.skipif(
    not (all(p.exists() for p in BUILT.values()) and gen.SAV.exists()),
    reason="osf_n3r5g not built",
)

# Written out here, not read from the generator.
SPLIT = {("ear", 0): 1, ("ear", 1): 2, ("flu", 0): 3, ("flu", 1): 4}
# task_num -> the authors' item number (page order in the fielded script).
ITEM_OF_TASK = [1, 9, 10, 2, 3, 4, 12, 5, 6, 11, 7, 8]
# The .sav variable for each item, per arm: c_<topic>_<f|t><k>[x].
OPEN_ITEMS = {"ear": {1, 8, 9, 10}, "flu": {1, 4, 8, 9, 10}}
# The authors' scoring (baseline.Rmd, "Score comprehension items"), copied as written,
# including its flu item 8: scored correct when the response is 1 (the true answer is 62);
# for the fact-box arm item 8 was first recoded to 1 when the free text was a correct form.
KEY = {
    "ear": {1: 1, 7: 1, 11: 1, 12: 1, 2: 3, 3: 3, 4: 3, 5: 3, 6: 4, 8: 7, 9: 26, 10: 40},
    "flu": {5: 1, 7: 1, 8: 1, 11: 1, 2: 3, 3: 3, 12: 3, 6: 4, 1: 9, 4: 9, 9: 132, 10: 68},
}
FLU_F8_CORRECT = {"62", "62 more", "71 compared to 9", "71 to 9"}
DECISION = {("ear", 0): "decision_ear", ("ear", 1): "decision_eart"}
DECISION |= {("flu", 0): "decision_flu", ("flu", 1): "decision_flut"}
CONFLICT = {
    ("ear", 0): ["conflict_ear1", "conflict_ear2", "conflict_ear3"],
    ("ear", 1): ["conflict_eart1", "conflict_eart2", "conflict_eart3"],
    ("flu", 0): ["conflict_flu1", "conflict_flu2", "conflict_flu3"],
    ("flu", 1): ["conflict_flu1t", "conflict_flu2t", "conflict_flu3t"],
}


def _sav_var(topic: str, arm: int, item: int) -> str:
    letter = "f" if arm == 0 else "t"
    if topic == "flu" and arm == 0 and item == 8:
        return "c_flu_f8"
    x = "x" if item in OPEN_ITEMS[topic] else ""
    return f"c_{topic}_{letter}{item}{x}"


@pytest.fixture(scope="module")
def sav() -> pd.DataFrame:
    import pyreadstat

    df, _ = pyreadstat.read_sav(str(gen.SAV), apply_value_formats=False)
    return df.set_index(df["ID"].astype(int))


@pytest.fixture(scope="module")
def rows() -> dict[str, pd.DataFrame]:
    out = {}
    for t, p in BUILT.items():
        r = pd.read_parquet(p)
        assert r["participant_id"].str.startswith("osf_n3r5g:").all()
        r["pid"] = r["participant_id"].str.split(":").str[1].astype(int)
        r["v"] = r["response"].astype(float)
        out[t] = r
    return out


# ---------------------------------------------------------------------------
# The recipes as text, and the generator's own checks
# ---------------------------------------------------------------------------


@needs_raw
def test_generator_reproduces_recipes_data_and_catalogue() -> None:
    for path, text in gen.outputs().items():
        assert path.read_text() == text, path
    assert gen.catalogue_matches()


@needs_raw
def test_instrument_check_catches_wrong_pictures_numbers_and_words(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    gen.check_instrument()  # the real thing passes
    # The ear photograph swapped for the ear fact box.
    monkeypatch.setitem(gen.PHOTO, "ear", ("rId5", "ear.png"))
    with pytest.raises(AssertionError):
        gen.check_instrument()
    monkeypatch.undo()
    # One number in the fact box's transcription changed (11 placebo children -> 12).
    bad = gen.TEXT_IN_IMAGE["ear"].replace(" / 11 / 9 / ", " / 12 / 9 / ")
    assert bad != gen.TEXT_IN_IMAGE["ear"]
    monkeypatch.setitem(gen.TEXT_IN_IMAGE, "ear", bad)
    with pytest.raises(AssertionError):
        gen.check_instrument()
    monkeypatch.undo()
    # A number the text arm does not state.
    monkeypatch.setitem(gen.NUMBERS, "flu", [(85, 31), (68, 52), (11, 9), (37, 132), (9, 72)])
    with pytest.raises(AssertionError):
        gen.check_instrument()
    monkeypatch.undo()
    # The wrong summary page for an arm (a question page of the same module).
    monkeypatch.setitem(gen.SUMMARY_PAGE, ("flu", "text"), "flu4x")
    with pytest.raises(AssertionError):
        gen.check_instrument()


def test_arms_share_everything_but_the_evidence() -> None:
    cat = images_mod.load()
    for topic, path in RECIPE.items():
        rec = load(path)
        fb, tx = sorted(rec.condition.arms, key=lambda a: a.condition_num)
        assert (fb.raw, tx.raw) == (SPLIT[(topic, 0)], SPLIT[(topic, 1)])
        assert fb.factors == {"format": "fact_box"} and tx.factors == {"format": "text"}
        assert fb.images == [f"osf_n3r5g_{topic}_photo", f"osf_n3r5g_{topic}_factbox"]
        assert tx.images == [f"osf_n3r5g_{topic}_photo"]
        words = cat[fb.images[1]].text_in_image or ""
        tail = f'The table: "{words}" {images_mod.IMAGE_MARKER}'
        assert fb.text.endswith(tail)
        head = fb.text[: -len(tail)]
        assert tx.text.startswith(head) and head.startswith(images_mod.IMAGE_MARKER)
        rest = tx.text[len(head) :]
        assert rest.startswith("Benefits: ") and "\n\nHarms: " in rest
        assert "following pages" not in fb.text + tx.text
        assert "First, please indicate" not in (rec.condition.shared_context or "")
        assert len(rec.outcomes) == 21


# ---------------------------------------------------------------------------
# Built rows against the .sav
# ---------------------------------------------------------------------------


def _answer(topic: str, arm: int, item: int, v: Any) -> int | None:
    """What a row should carry for this raw answer, or None for no row."""
    if topic == "flu" and arm == 0 and item == 8:
        s = str(v).strip()
        return int(s) if s.isdigit() else None
    if pd.isna(v):
        return None
    if item not in OPEN_ITEMS[topic] and int(v) == 5:  # I don't know
        return None
    return int(v)


@needs_built
def test_every_answer_and_arm_is_the_sav(rows: dict[str, pd.DataFrame], sav: pd.DataFrame) -> None:
    for topic, r in rows.items():
        people = r.groupby("pid")["condition_num"].agg(["first", "nunique"])
        assert (people["nunique"] == 1).all()
        raw = sav[sav["Cambridgesplit"].isin([SPLIT[(topic, 0)], SPLIT[(topic, 1)]])]
        assert set(people.index) == set(raw.index) - {913}
        assert (
            people["first"].map(lambda a, t=topic: SPLIT[(t, a)]).to_numpy()
            == raw.loc[people.index, "Cambridgesplit"].to_numpy()
        ).all()
        arm_of = people["first"]
        n_rows = 0
        for task in range(21):
            got = r[r["task_num"] == task].set_index("pid")["v"]
            assert got.index.is_unique
            want = {}
            for pid, arm in arm_of.items():
                if task < 12:
                    item = ITEM_OF_TASK[task]
                    v = _answer(topic, arm, item, sav.at[pid, _sav_var(topic, arm, item)])
                elif task == 12:
                    v = sav.at[pid, DECISION[(topic, arm)]]
                elif task < 16:
                    v = sav.at[pid, CONFLICT[(topic, arm)][task - 13]]
                elif task < 19:
                    v = sav.at[pid, f"engagementx{task - 15}"]
                else:
                    v = sav.at[pid, f"trust{task - 18}"]
                if v is not None and not pd.isna(v):
                    want[pid] = float(v)
            assert got.to_dict() == want, (topic, task)
            n_rows += len(want)
        assert n_rows == len(r)
    assert (len(rows["ear"]), len(rows["flu"])) == (24106, 22982)


@needs_built
def test_persona_is_the_sav(rows: dict[str, pd.DataFrame], sav: pd.DataFrame) -> None:
    grade = dict(enumerate(["A", "B", "C1", "C2", "D", "E"], 1))
    for r in rows.values():
        first = r.drop_duplicates("pid").set_index("pid")
        p = first["persona"].map(json.loads)
        raw = sav.loc[p.index]
        assert (p.map(lambda x: x["age"]).to_numpy() == raw["age"].to_numpy()).all()
        assert (
            p.map(lambda x: x["gender"]).to_numpy()
            == raw["gender"].map({1: "Male", 2: "Female"}).to_numpy()
        ).all()
        sg = p.map(lambda x: x.get("social_grade")).to_numpy()
        assert (sg == raw["social_grade"].map(grade).to_numpy()).all()
        eu = p.map(lambda x: x["extra"].get("eu_referendum_vote"))
        want = raw["pastvote_EURef"].map(
            {1: "I voted to Remain", 2: "I voted to Leave", 3: "I did not vote"}
        )
        assert (eu.fillna("-").to_numpy() == want.fillna("-").to_numpy()).all()
        edu = p.map(lambda x: x.get("education"))
        assert edu.isna().sum() == raw["profile_education_level"].isin([19, 20]).sum()


# ---------------------------------------------------------------------------
# The authors' numbers from the built rows
# ---------------------------------------------------------------------------


def _people(rows: dict[str, pd.DataFrame], sav: pd.DataFrame) -> pd.DataFrame:
    """One line per person: topic, format, comprehension score (authors' key), decision,
    informed, engagement. Built rows only, except the four flu fact-box free-text answers the
    authors score correct that are not a single number ('62 more' twice, '71 compared to 9',
    '71 to 9'), read from the .sav because no row can carry them."""
    out = []
    for topic, r in rows.items():
        people = r.groupby("pid")["condition_num"].first().to_frame("arm")
        people["topic"] = topic
        comp = pd.Series(0.0, index=people.index)
        for task, item in enumerate(ITEM_OF_TASK):
            s = r[r["task_num"] == task].set_index("pid")
            if topic == "flu" and item == 8:
                ok = np.where(s["condition_num"] == 0, s["v"] == 62, s["v"] == 1)
            else:
                ok = (s["v"] == KEY[topic][item]).to_numpy()
            comp = comp.add(pd.Series(ok.astype(float), index=s.index), fill_value=0)
        if topic == "flu":
            fb = people.index[people["arm"] == 0]
            f8 = sav.loc[fb, "c_flu_f8"].astype(str).str.strip()
            extra = f8.isin(FLU_F8_CORRECT) & ~f8.str.isdigit()
            assert extra.sum() == 4
            comp = comp.add(extra.astype(float), fill_value=0)
        people["comp"] = comp

        def mean_of(tasks: list[int], r: pd.DataFrame = r) -> pd.Series:
            return r[r["task_num"].isin(tasks)].groupby("pid")["v"].mean()

        dec = r[r["task_num"] == 12].set_index("pid")["v"]
        people["decision_treatment"] = (dec == 1).astype(float)
        people["inform"] = mean_of([13, 14, 15])
        people["engage"] = mean_of([16, 17, 18])
        out.append(people)
    w = pd.concat(out)
    w["format"] = w["arm"].map({0: "Fact box", 1: "Text"})
    return w


def _sd(x: pd.Series) -> float:
    """The SD as the authors computed it: over their long file, twelve copies of each
    person's line (one per comprehension item), so n is 12 times the people."""
    return float(np.repeat(x.to_numpy(dtype=float), 12).std(ddof=1))


@needs_built
def test_comprehension_by_format_and_topic(
    rows: dict[str, pd.DataFrame], sav: pd.DataFrame
) -> None:
    """The knitted output's three tables, 'Comprehension by format, topic / format / topic':
    M (SD) of the 0-12 score and of its percentage (SD over the authors' long file). ID 913
    (dropped here) is in the authors' flu fact-box cell; the tables hold to their printed
    rounding without them."""
    w = _people(rows, sav)
    w["perc"] = w["comp"] / 12 * 100
    want = {
        ("Fact box", "ear"): (10.0, 2.7, 83.7, 22.7),
        ("Fact box", "flu"): (9.1, 2.7, 75.5, 22.8),
        ("Text", "ear"): (8.8, 3.3, 73.7, 27.5),
        ("Text", "flu"): (7.5, 3.0, 62.9, 25.2),
    }
    for (fmt, topic), vals in want.items():
        c = w[(w["format"] == fmt) & (w["topic"] == topic)]
        got = (c["comp"].mean(), _sd(c["comp"]), c["perc"].mean(), _sd(c["perc"]))
        assert tuple(round(x, 1) for x in got) == vals, (fmt, topic, got)
    # The marginal tables need ID 913, whom the authors keep in the flu fact-box cell (their
    # flu answers, scored with their key from the .sav; no row carries them). Without that
    # one person the fact-box percentage prints 79.7, not 79.6.
    r913 = sav.loc[913]
    score = 0
    for item, right in KEY["flu"].items():
        v = r913[_sav_var("flu", 0, item)]
        score += int(v in FLU_F8_CORRECT) if item == 8 else int(v == right)
    assert score == 6
    one = pd.DataFrame({"topic": ["flu"], "format": ["Fact box"], "comp": [float(score)]})
    w = pd.concat([w, one], ignore_index=True)
    w["perc"] = w["comp"] / 12 * 100
    by_format = {"Fact box": (9.6, 2.8, 79.6), "Text": (8.2, 3.2, 68.4)}
    for fmt, vals in by_format.items():
        c = w[w["format"] == fmt]
        got = (c["comp"].mean(), _sd(c["comp"]), c["perc"].mean())
        assert tuple(round(x, 1) for x in got) == vals, fmt
    by_topic = {"ear": (9.5, 3.1, 78.8), "flu": (8.3, 3.0, 69.3)}
    for topic, vals in by_topic.items():
        c = w[w["topic"] == topic]
        got = (c["comp"].mean(), _sd(c["comp"]), c["perc"].mean())
        assert tuple(round(x, 1) for x in got) == vals, topic
    # The knitted output's Cohen's d for format (effsize::cohen.d over the long file):
    # "d estimate: 0.4469014 (small)".
    fb = np.repeat(w.loc[w["format"] == "Fact box", "comp"].to_numpy(dtype=float), 12)
    tx = np.repeat(w.loc[w["format"] == "Text", "comp"].to_numpy(dtype=float), 12)
    pooled = np.sqrt(
        ((len(fb) - 1) * fb.var(ddof=1) + (len(tx) - 1) * tx.var(ddof=1)) / (len(fb) + len(tx) - 2)
    )
    assert round((fb.mean() - tx.mean()) / pooled, 7) == 0.4469014
    # The fact box beats text in both topics (H1), and swapping the arms would break it.
    m = w.groupby(["topic", "format"])["comp"].mean()
    assert m["ear", "Fact box"] > m["ear", "Text"] and m["flu", "Fact box"] > m["flu", "Text"]


@needs_built
def test_decision_informed_and_engagement(rows: dict[str, pd.DataFrame], sav: pd.DataFrame) -> None:
    """The knitted output's tibble: M (SD) of choosing the treatment, informed (mean of the
    three conflict items) and engagement, by topic and format, to two decimals."""
    w = _people(rows, sav)
    want = {
        ("ear", "Fact box"): (0.47, 0.50, 5.39, 1.13, 3.65, 0.93),
        ("ear", "Text"): (0.43, 0.49, 5.34, 1.11, 3.45, 0.97),
        ("flu", "Fact box"): (0.80, 0.40, 5.64, 1.16, 3.75, 0.92),
        ("flu", "Text"): (0.81, 0.39, 5.53, 1.22, 3.45, 1.03),
    }
    for (topic, fmt), vals in want.items():
        c = w[(w["topic"] == topic) & (w["format"] == fmt)]
        got = []
        for col in ("decision_treatment", "inform", "engage"):
            got += [c[col].mean(), _sd(c[col])]
        assert tuple(round(x, 2) for x in got) == vals, (topic, fmt, got)
