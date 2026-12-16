"""The reshare_856886 recipe (Barnfield, EJPR 2025: policy discounting across and beyond the
lifespan; the qualitative-delay arm of a UK paired conjoint).

The generator reads the fixed words from the fielded Qualtrics transcript and each person's
eight screens from the ReShare deposit. These tests stop a hand edit drifting from it and check
the facts the rows rest on:

- the recipe and the coded file are what the generator writes;
- the intro, the profile sentence and the question are the transcript's, read here with this
  file's own code, and the fixed words cite no position or count;
- from the BUILT rows, every row's two policies, parsed back out of the condition TEXT, are
  the deposit's profiles A and B for that person and task, and its answer is their `choice`,
  read here without the generator; only quantitative-arm people are absent, plus the one
  declared repeat;
- from the BUILT rows (the one dropped repeat added back from the deposit), the author's
  estimator, cregg::amce and cregg::mm(chosen ~ qualdelay + lives + policy + cost, id = ~id) on
  the qualitative data (1_analysis.R), run once in R and pinned, and the article's printed
  AMCEs, -0.08 and -0.14.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import functools
import html
import importlib.util
import re
import sys
import zipfile
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_reshare_856886.py"
RAW = REPO / "data" / "raw" / "reshare_856886"
DEPOSIT = RAW / "data" / "856886_data" / "856886_data_ukds.csv"
TRANSCRIPT = RAW / "osf_rge8v" / "discounting_transcript.docx"
BUILT = REPO / "data" / "processed" / "reshare_856886.parquet"


def _load() -> Any:
    spec = importlib.util.spec_from_file_location("gen_reshare_856886", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_reshare_856886"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _load()
needs_raw = pytest.mark.skipif(not DEPOSIT.exists(), reason="reshare_856886 not fetched")
needs_built = pytest.mark.skipif(not BUILT.exists(), reason="reshare_856886 not built")

N_QUAL = 1168
COLS = ("policy", "lives", "qualdelay", "cost")


@functools.cache
def _deposit() -> pd.DataFrame:
    return pd.read_csv(DEPOSIT, encoding="utf-8-sig", dtype=str, keep_default_na=False)


@functools.cache
def _built() -> pd.DataFrame:
    return pd.read_parquet(BUILT)


@functools.cache
def _transcript() -> str:
    xml = zipfile.ZipFile(TRANSCRIPT).read("word/document.xml").decode("utf-8")
    return _squash(html.unescape(re.sub(r"<[^>]+>", " ", xml)))


def _squash(s: str) -> str:
    """No whitespace at all: Word splits runs anywhere, words never change."""
    return re.sub(r"\s+", "", s)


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


@needs_raw
def test_fixed_words_are_the_transcripts() -> None:
    t = _transcript()
    assert _squash(f"conjoint_intro1 {gen.INTRO}") in t
    for side, fields in (("A", (1, 5, 7, 3)), ("B", (2, 6, 8, 4))):
        p, lv, d, c = (f"${{lm://Field/{n}}}" for n in fields)
        sentence = (
            f"It is estimated that this policy in the area of {p} will save a total of "
            f"approximately {lv} British lives {d}. The policy will cost the UK {c} to implement."
        )
        assert t.count(_squash(sentence)) == 2, side  # once in each version's block
    assert t.count(_squash(gen.QUESTION)) == 2
    assert t.count(_squash("Policy A (1) Policy B (2)")) == 2


def test_fixed_words_cite_no_position_or_count() -> None:
    text = gen.template_text() + " " + gen.OUTCOME_QUESTION
    assert not re.search(r"\b(?:task|pair|scenario|question|screen)\s+#?\d", text, re.I)
    for banned in ("eight", "8 ", "next", "previous", "years from now", "{{"):
        assert banned not in text, banned
    assert gen.template_text().count("\n\nPolicy A\n") == 1
    assert gen.template_text().count("\n\nPolicy B\n") == 1


# --- the rows: the condition text says exactly what the deposit recorded ---------------------

_SENTENCE = re.compile(
    r"It is estimated that this policy in the area of (?P<policy>.+?) will save a total of "
    r"approximately (?P<lives>[\d,]+) British lives (?P<qualdelay>.+?)\. The policy will cost "
    r"the UK (?P<cost>£\d+ million) to implement\."
)


def _profiles(condition: str) -> dict[str, tuple[str, ...]]:
    blocks = condition.split("\n\n")
    assert len(blocks) == 3 and blocks[0] == gen.INTRO
    out = {}
    for side, block in zip("AB", blocks[1:], strict=True):
        heading, sentence = block.split("\n")
        assert heading == f"Policy {side}"
        m = _SENTENCE.fullmatch(sentence)
        assert m, sentence
        out[side] = tuple(m.group(c) for c in COLS)
    return out


@needs_raw
@needs_built
def test_every_rows_text_and_answer_are_the_deposits() -> None:
    dep = _deposit()
    qual = dep[dep["version"].eq("qualitative")]
    screens: dict[tuple[int, int], dict[str, Any]] = {}
    for r in qual.itertuples(index=False):
        s = screens.setdefault((int(r.id), int(r.task)), {})
        s[r.profile] = tuple(getattr(r, c) for c in COLS)
        s["choice"] = int(r.choice)
    built = _built()
    assert built["participant_id"].str.split(":").str[1].astype(int).nunique() == N_QUAL
    seen = set()
    for r in built.itertuples(index=False):
        key = (int(r.participant_id.split(":", 1)[1]), int(r.task_num) + 1)
        want = screens[key]
        assert _profiles(r.condition) == {"A": want["A"], "B": want["B"]}, key
        assert int(r.response_num) == want["choice"], key
        seen.add(key)
    # Every qualitative screen built, but the one later repeat of a pair the person had met.
    missing = set(screens) - seen
    assert len(missing) == 1
    ((pid, task),) = missing
    earlier = [t for (p, t) in screens if p == pid and t < task]
    pair = (screens[(pid, task)]["A"], screens[(pid, task)]["B"])
    assert any((screens[(pid, t)]["A"], screens[(pid, t)]["B"]) == pair for t in earlier)
    # Nobody from the quantitative arm, whose delays in years the deposit lacks.
    quant = set(dep.loc[dep["version"].eq("quantitative"), "id"].astype(int))
    assert not quant & {p for p, _ in seen}
    assert not built["condition"].str.contains("years from now").any()


@needs_built
def test_every_row_is_a_two_option_unordered_choice() -> None:
    built = _built()
    assert len(built) == 9326
    assert (built["outcome_type"] == "binary_unordered").all()
    assert (built["n_options"] == 2).all()
    assert built["outcome"].str.startswith(gen.OUTCOME_QUESTION).all()
    assert set(built["task_num"]) == set(range(8))
    assert not built.duplicated(["participant_id", "condition_num"]).any()


@needs_raw
@needs_built
def test_persona_matches_the_deposit_person_by_person() -> None:
    """Read without the generator: gender 0 Man / 1 Woman (fixed by the SI's shares), age as
    stored, left-right the stored tenth times ten."""
    people = _deposit().drop_duplicates("id").set_index("id")
    built = _built().drop_duplicates("participant_id")
    for r in built.itertuples(index=False):
        p = people.loc[r.participant_id.split(":", 1)[1]]
        lines = dict(ln.split(": ", 1) for ln in r.persona_text.split("\n") if ln)
        assert lines.get("Age") == (None if p["age"] == "NA" else p["age"])
        assert lines.get("Gender") == {"0": "Man", "1": "Woman", "NA": None}[p["gender"]]
        lr = lines.get("Left right self placement")
        if p["lr"] == "NA":
            assert lr is None
        else:
            point = round(float(p["lr"]) * 10)
            assert lr == f"{point} on a scale from 0 (Very left) to 10 (Very right)"
        assert set(lines) <= {"Age", "Gender", "Left right self placement"}


# --- the answer key ---------------------------------------------------------------------------

# cregg::amce / cregg::mm(qualitative rows of 856886_data_ukds.csv, chosen ~ qualdelay + lives +
# policy + cost, id = ~id) (1_analysis.R), R with cregg, 16 Dec 2026. AMCE baselines: within
# your lifetime, 500, environmental protection, £10 million.
AMCE = {
    "shortly after the end of your lifetime": -0.07783225224779,
    "far in the future, long after the end of your lifetime": -0.144781692748104,
    "1,000": 0.10943740800996,
    "5,000": 0.28245396693551,
    "10,000": 0.389473132604951,
    "100,000": 0.562309446885585,
    "healthcare": 0.0284367177521128,
    "natural disaster prevention": 0.00453954316491901,
    "security": -0.023916355928724,
    "£50 million": -0.0706472084604445,
    "£100 million": -0.144255234980476,
    "£500 million": -0.251968422825396,
}
MM = {
    "within your lifetime": 0.572510473735094,
    "shortly after the end of your lifetime": 0.494677419354839,
    "far in the future, long after the end of your lifetime": 0.433258642765685,
    "500": 0.235167206040992,
    "1,000": 0.341805665872385,
    "5,000": 0.511892177589837,
    "10,000": 0.617793791574279,
    "100,000": 0.793751654752421,
    "environmental protection": 0.498168498168498,
    "healthcare": 0.527953012834457,
    "natural disaster prevention": 0.502219403931516,
    "security": 0.472145144076848,
    "£10 million": 0.615434221840068,
    "£50 million": 0.545831514622436,
    "£100 million": 0.470761464030274,
    "£500 million": 0.369695670810107,
}
BASE = {
    "qualdelay": "within your lifetime",
    "lives": "500",
    "policy": "environmental protection",
    "cost": "£10 million",
}
PRINTED = {  # the article, Results, H1
    "shortly after the end of your lifetime": -0.08,
    "far in the future, long after the end of your lifetime": -0.14,
}


@functools.cache
def _profiles_from_built() -> pd.DataFrame:
    """One record per profile shown, from the built rows' TEXT and answers, with the dropped
    repeat added back from the deposit (the author's data keep it)."""
    recs = []
    for r in _built().itertuples(index=False):
        for side, levels in _profiles(r.condition).items():
            chosen = int(int(r.response_num) == (1 if side == "A" else 2))
            recs.append({**dict(zip(COLS, levels, strict=True)), "chosen": chosen})
    dep = _deposit()
    qual = dep[dep["version"].eq("qualitative")]
    built_keys = {
        (p.split(":", 1)[1], str(int(t) + 1))
        for p, t in zip(_built()["participant_id"], _built()["task_num"], strict=True)
    }
    back = qual[[k not in built_keys for k in zip(qual["id"], qual["task"], strict=True)]]
    assert len(back) == 2
    for r in back.itertuples(index=False):
        recs.append({**{c: getattr(r, c) for c in COLS}, "chosen": int(r.chosen)})
    return pd.DataFrame(recs)


@needs_raw
@needs_built
def test_built_rows_reproduce_the_authors_marginal_means() -> None:
    df = _profiles_from_built()
    assert len(df) == 18654
    ours = {lv: m for c in COLS for lv, m in df.groupby(c)["chosen"].mean().items()}
    assert set(ours) == set(MM)
    for level, ref in MM.items():
        assert ours[level] == pytest.approx(ref, abs=1e-9), level


@needs_raw
@needs_built
def test_built_rows_reproduce_the_authors_amces_and_the_printed_ones() -> None:
    df = _profiles_from_built()
    names: list[str] = []
    cols = [np.ones(len(df))]
    for c in COLS:
        for level in sorted(set(df[c]) - {BASE[c]}):
            names.append(level)
            cols.append((df[c] == level).to_numpy(dtype=float))
    x = np.column_stack(cols)
    beta, *_ = np.linalg.lstsq(x, df["chosen"].to_numpy(dtype=float), rcond=None)
    ours = dict(zip(names, beta[1:], strict=True))
    assert set(ours) == set(AMCE)
    for level, ref in AMCE.items():
        assert ours[level] == pytest.approx(ref, abs=1e-9), level
    for level, printed in PRINTED.items():
        assert round(ours[level], 2) == printed, level


# Short level names in `factors`, written out here, not read from the generator.
FACTOR_NAME = {
    "within your lifetime": "within lifetime",
    "shortly after the end of your lifetime": "shortly after lifetime",
    "far in the future, long after the end of your lifetime": "long after lifetime",
}


@needs_built
def test_factors_name_what_the_text_says() -> None:
    """A structured factor must agree with the words beside it: training reads `factors` to
    select rows, and a swapped name would pass every count."""
    dims = {"policy": "policy", "lives": "lives", "qualdelay": "delay", "cost": "cost"}
    for r in _built().itertuples(index=False):
        for side, levels in _profiles(r.condition).items():
            for col, text in zip(COLS, levels, strict=True):
                name = r.factors[f"{dims[col]}_{side}"]
                assert name == FACTOR_NAME.get(text, text), (col, side, text, name)
