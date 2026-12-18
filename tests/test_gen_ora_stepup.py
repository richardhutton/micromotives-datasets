"""The ora_stepup recipes (STEP-UP: standard or back-up antibiotic prescription; adults, parents).

The generator reads the words from the two survey PDFs, the 12 profiles from the deposit's
design columns, and each person's answers from the deposit. These tests stop a hand edit
drifting from it and check the facts the rows rest on:

- the recipes and the coded files are what the generator writes;
- every arm's words are on its own question's page of the PDF, read here with this file's own
  code, and every TABLE attribute changes the text when only its level moves (the design has
  no drawn minimal pairs, so QC rule 5 cannot test it; this renders them);
- from the BUILT rows, each row's profile, format and answer are what the DEPOSIT records for
  that person and that question, read here without the generator;
- from the BUILT rows, the paper's Table 4 random-intercept logit reproduces every odds ratio
  to three decimals (adults: table arm; parents), and its descriptive shares.

The estimator check cannot see the condition TEXT; the page test is what looks at that.
Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import functools
import importlib.util
import re
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_ora_stepup.py"
RAW = REPO / "data" / "raw" / "ora_stepup"
PUBLIC = RAW / "extracted" / "STEPUP DCE deposit" / "STEP-UP public DCE"
SAMPLES = ("adult", "parent")
BUILT = {s: REPO / "data" / "processed" / f"ora_stepup_{s}.parquet" for s in SAMPLES}


def _load() -> Any:
    spec = importlib.util.spec_from_file_location("gen_ora_stepup", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_ora_stepup"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _load()
needs_raw = pytest.mark.skipif(not PUBLIC.exists(), reason="ora_stepup not fetched")
needs_built = pytest.mark.skipif(
    not all(p.exists() for p in BUILT.values()), reason="ora_stepup not built"
)
N_ROWS = {"adult": 1608 * 12, "parent": 801 * 12}
DEPOSIT_COLS = {
    "symptoms": "SYMPTOMS",
    "duration": "DURATION",
    "appointment": "APPOINTMENT",
    "disruption": "DISRUPTION",
    "harm_risk": "RISKNOT",
    "adverse_risk": "RISKTREAT",
    "backup_method": "MECHANISM",
}


@functools.cache
def _deposit(sample: str) -> pd.DataFrame:
    return pd.read_excel(PUBLIC / f"STEPUP {sample} for deposit.xlsx", sheet_name="values")


@functools.cache
def _built(sample: str) -> pd.DataFrame:
    return pd.read_parquet(BUILT[sample])


def _squash(s: str) -> str:
    return re.sub(r"\s+", "", s.replace("", "").replace("- ", "").replace("-", ""))


@functools.cache
def _pages(sample: str) -> dict[int, str]:
    """Question number -> its page, squashed, from this file's own read of the PDF text."""
    text = (RAW / f"{sample}_survey.txt").read_text().replace("\f", "\n")
    text = "\n".join(ln for ln in text.split("\n") if not re.fullmatch(r"\s*\d+\s*", ln))
    pages = text.split("\nQUESTION ")[1:]
    out = {}
    for p in pages:
        num, body = p.split("\n", 1)
        if num.strip().isdigit():
            out[int(num)] = _squash(body.split("In this situation")[0])
    assert sorted(out) == list(range(1, 13))
    return out


@functools.cache
def _feature_pages(sample: str) -> str:
    """The pages from 'Feature 1' to the summary table, squashed, read here independently."""
    text = (RAW / f"{sample}_survey.txt").read_text().replace("\f", "\n")
    start = text.index("\nFeature 1\n")
    return _squash(text[start : text.index("SUMMARY TABLE", start)])


@needs_raw
@pytest.mark.parametrize("sample", SAMPLES)
def test_feature_definitions_lead_every_condition(sample: str) -> None:
    """The ruling of 18 Dec 2026: what the attributes mean is in every row, mechanics are not."""
    built = _built(sample) if BUILT[sample].exists() else None
    shared = gen.recipe(sample)["condition"]["shared_context"]
    who = "you don’t" if sample == "adult" else "they don’t"
    assert f"illness, if {who} have antibiotics" in shared
    assert "This harm might be" in shared and "An adverse effect might be" in shared
    for gone in ("In each situation", "As described before", "following four options"):
        assert gone not in shared, gone
    if built is not None:
        assert built["condition"].str.startswith(shared.split("\n")[0]).all()
        assert built["condition"].str.contains("An adverse effect might be", regex=False).all()


# --- the recipes ---------------------------------------------------------------------------
@needs_raw
@pytest.mark.parametrize("sample", SAMPLES)
def test_recipe_is_what_the_generator_writes(sample: str) -> None:
    assert gen.RECIPE[sample].read_text() == gen.dump(sample)


@needs_raw
@pytest.mark.parametrize("sample", SAMPLES)
def test_coded_file_is_what_prep_writes(sample: str) -> None:
    on_disk = pd.read_csv(RAW / gen.DATA_FILE[sample])
    fresh = gen.prep(sample)
    pd.testing.assert_frame_equal(
        on_disk.astype(str), fresh.astype(str).replace({"None": "nan"}), check_dtype=False
    )


@needs_raw
@pytest.mark.parametrize("sample", SAMPLES)
def test_every_arm_is_on_its_own_page(sample: str) -> None:
    """Each arm's words (less OUR colons and bullets) sit on the page of its own question."""
    rec = gen.recipe(sample)
    lead = "Before the choice questions, you read what each feature of the situations means:"
    definitions, opening = rec["condition"]["shared_context"].rsplit("\n\n", 1)
    assert definitions.startswith(lead + "\n\n")
    feature_pages = _feature_pages(sample)
    for line in definitions.removeprefix(lead).split("\n"):
        if line.strip():
            assert _squash(line) in feature_pages, (sample, line[:60])
    shared = _squash(opening)
    pages = _pages(sample)
    by_profile = {tuple(v.values()): k for k, v in gen.design(sample).items()}
    for arm in rec["condition"]["arms"]:
        codes = tuple(arm["raw_values"][f"{a}_q1"] for a in gen.ATTRS)
        k = by_profile[codes]
        page = pages[k]
        assert page.startswith(shared), k
        for line in arm["text"].split("\n"):
            # A table line is "<label>: <cell>" or "<label>? <cell>"; the colon is ours.
            for part in re.split(r"(?<=\?) |: ", line, maxsplit=1):
                assert _squash(part) in page, (sample, k, part[:60])


def test_table_attributes_change_the_text_when_alone_moved() -> None:
    """Rendered minimal pairs: QC rule 5 finds none in a fixed 12-profile design."""
    for sample in SAMPLES:
        base = {
            "symptoms": 1,
            "duration": 3,
            "appointment": 5,
            "disruption": 2,
            "harm_risk": 1,
            "adverse_risk": 1,
            "backup_method": 1,
        }
        for attr, levels in gen.cells(sample).items():
            texts = [gen.table(sample, 1, base | {attr: c}).split() for c in levels]
            assert len({tuple(t) for t in texts}) == len(levels), (sample, attr)


def test_instrument_variants_are_kept() -> None:
    """The two places a parent page departs from the others are carried, not smoothed."""
    assert "if you need them" in gen.opening("parent", 9)
    assert "if they need them" in gen.opening("parent", 8)
    codes = {a: min(v) for a, v in gen.cells("parent").items()}
    assert "If the GP gave you a back-up" in gen.table("parent", 12, codes)
    assert "If the GP gave a back-up" in gen.table("parent", 11, codes)


# --- the built rows against the deposit ------------------------------------------------------
@needs_raw
@needs_built
@pytest.mark.parametrize("sample", SAMPLES)
def test_rows_carry_the_deposits_profile_format_and_answer(sample: str) -> None:
    built = _built(sample)
    assert len(built) == N_ROWS[sample]
    dep = _deposit(sample)
    dep = dep[dep["surveystatus"] == 1].set_index("respid")
    seen = 0
    for r in built.itertuples(index=False):
        respid = int(r.participant_id.split("_")[-1])
        k = int(r.task_num) + 1
        d = dep.loc[respid]
        assert r.response == str(int(d[f"q{k}"])), (respid, k)
        for attr, col in DEPOSIT_COLS.items():
            v = float(d[f"{col}Q{k}"])
            code = round(v * 100) if v < 1 else int(v)
            assert r.factors[attr] == gen.level_name(attr, code), (respid, k, attr)
        if sample == "adult":
            assert r.factors["format"] == {1: "table", 2: "text"}[int(d["qsplit"])]
        seen += 1
    assert seen == N_ROWS[sample]
    assert built.groupby("participant_id").size().eq(12).all()


# --- the answer key: the paper's Table 4 ----------------------------------------------------
# Morrell et al. 2021, PLOS Medicine, Table 4: odds ratios of choosing the delayed (back-up)
# prescription. Reference levels: symptoms 4, back-up method 3.
TABLE4 = {
    "adult": {
        "const": 0.772,
        "sym1": 2.685,
        "sym2": 3.735,
        "sym3": 1.484,
        "duration": 0.935,
        "appointment": 1.007,
        "disruption": 0.932,
        "harm": 0.983,
        "adverse": 1.012,
        "method1": 1.210,
        "method2": 0.945,
    },
    "parent": {
        "const": 0.613,
        "sym1": 3.707,
        "sym2": 4.580,
        "sym3": 1.459,
        "duration": 0.832,
        "appointment": 0.999,
        "disruption": 0.961,
        "harm": 0.997,
        "adverse": 1.017,
        "method1": 0.933,
        "method2": 0.985,
    },
}


def _num(s: str) -> float:
    return float(re.match(r"[\d.]+", s).group())  # type: ignore[union-attr]


def _melogit(df: pd.DataFrame) -> dict[str, float]:
    """Random-intercept logit by 30-point Gauss-Hermite quadrature; odds ratios."""
    from scipy.optimize import minimize
    from scipy.special import log_expit, roots_hermite

    f = pd.DataFrame(list(df["factors"]))
    sym = f["symptoms"].map({v: k for k, v in gen.LEVEL_NAMES["symptoms"].items()})
    meth = f["backup_method"].map({v: k for k, v in gen.LEVEL_NAMES["backup_method"].items()})
    x = np.column_stack(
        [
            np.ones(len(f)),
            sym == 1,
            sym == 2,
            sym == 3,
            f["duration"].map(_num),
            f["appointment"].map(_num),
            f["disruption"].map(_num),
            f["harm_risk"].map(_num),
            f["adverse_risk"].map(_num),
            meth == 1,
            meth == 2,
        ]
    ).astype(float)
    y = (df["response"] == "2").to_numpy(float)
    ids = pd.factorize(df["participant_id"])[0]
    g = ids.max() + 1
    nodes, weights = roots_hermite(30)

    def nll(p: np.ndarray) -> float:
        eta, s = x @ p[:-1], np.exp(p[-1])
        tot = np.empty((g, len(nodes)))
        for j, node in enumerate(nodes):
            e = eta + np.sqrt(2) * s * node
            tot[:, j] = np.bincount(ids, y * log_expit(e) + (1 - y) * log_expit(-e), minlength=g)
        m = tot.max(1, keepdims=True)
        return float(-(m[:, 0] + np.log((np.exp(tot - m) * weights).sum(1) / np.sqrt(np.pi))).sum())

    fit = minimize(nll, np.zeros(x.shape[1] + 1), method="BFGS", options={"gtol": 1e-6})
    return dict(zip(TABLE4["adult"], np.exp(fit.x[:-1]), strict=True))


@needs_built
@pytest.mark.parametrize("sample", SAMPLES)
def test_answer_key_table4(sample: str) -> None:
    built = _built(sample)
    if sample == "adult":
        built = built[[f["format"] == "table" for f in built["factors"]]]
    assert built["participant_id"].nunique() == 801 if sample == "parent" else 802
    got = _melogit(built)
    for name, want in TABLE4[sample].items():
        assert abs(got[name] - want) < 0.0015, (sample, name, got[name], want)


@needs_built
def test_answer_key_descriptives() -> None:
    """42% / 44% of choices delayed; 14% always immediate, 2% always delayed; 22% to 67%."""
    ends = []
    for sample, share in (("adult", 0.42), ("parent", 0.44)):
        b = _built(sample)
        if sample == "adult":
            b = b[[f["format"] == "table" for f in b["factors"]]]
        delayed = b["response"].eq("2")
        assert round(delayed.mean(), 2) == share, sample
        assert round((~delayed).groupby(b["participant_id"]).all().mean(), 2) == 0.14, sample
        assert round(delayed.groupby(b["participant_id"]).all().mean(), 2) == 0.02, sample
        ends.append(delayed.groupby(b["task_num"]).mean())
    assert round(min(e.min() for e in ends), 2) == 0.22
    assert round(max(e.max() for e in ends), 2) == 0.67


@needs_raw
def test_income_recode_folds_in_prefer_not_to_say() -> None:
    """Why income is not in the persona: its upper band = the paper's upper bands + 'prefer not'."""
    adult = _deposit("adult")
    adult = adult[(adult["surveystatus"] == 1) & (adult["qsplit"] == 1)]
    parent = _deposit("parent")
    parent = parent[parent["surveystatus"] == 1]
    # Table 2: adults 133+75+111+29+21 = 369 at £30,000+, 50 prefer not; parents 427 and 40.
    assert (adult["income"] == 2).sum() == 369 + 50
    assert (parent["income"] == 2).sum() == 427 + 40
    assert (adult["income"] == 1).sum() == 56 + 165 + 162
    assert (parent["income"] == 1).sum() == 34 + 123 + 177
    assert "household_income_annual_gross" not in gen.recipe("adult")["persona_map"]
