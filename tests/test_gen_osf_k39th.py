"""The osf_k39th recipes (Krockow et al. 2023, open-label placebo in primary care; UK).

The generator reads the words from the authors' study materials PDF and each person's ratings
from their xlsx. These tests stop a hand edit drifting from it and check the facts the rows
rest on:

- the recipes and the coded files are what the generator writes;
- every paragraph a row carries (bar the two narration clauses of ours) is in the materials,
  read here with pdftotext without the generator; and each row's page is the one its factors
  name, read off the text itself;
- from the BUILT rows, every response is the deposit's answer for that person, option and
  question, and every frame or context is the deposit's Group;
- the answer key, from the BUILT rows: Additional File 1 Table 4 (Study 2) and Table 13
  (Study 3), every mean and SD, by option and group and in total. Two Table 13 means and five
  SDs are a hundredth off the deposit; they are pinned, and the test fails if any other cell
  is off by more than rounding or any pinned one stops being off.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import functools
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_k39th.py"
RAW = REPO / "data" / "raw" / "osf_k39th"
XLSX = RAW / "Placebos_Full_Quant_Data.xlsx"
PDF = RAW / "Placebo_Study_Materials.pdf"
EXPS = ("s2_frame", "s3_context")
BUILT = {e: REPO / "data" / "processed" / f"osf_k39th_{e}.parquet" for e in EXPS}
SHEETS = {"s2_frame": "Data_Study2", "s3_context": "Data_Study3"}


def _load() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_k39th", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_k39th"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _load()
needs_raw = pytest.mark.skipif(not XLSX.exists(), reason="osf_k39th not fetched")
needs_built = pytest.mark.skipif(
    not all(p.exists() for p in BUILT.values()), reason="osf_k39th not built"
)

# Additional File 1, Table 4 (Study 2) and Table 13 (Study 3): option -> group -> (mean, SD)
# for general acceptability, personal acceptability, expected effectiveness. Typed from the
# journal's MOESM1.docx; "Total" is the whole sample.
T = tuple[float, float]
TABLE_4: dict[int, dict[str, tuple[T, T, T]]] = {
    1: {
        "placebo": ((2.92, 1.29), (2.95, 1.39), (2.97, 1.06)),
        "sugar_pill": ((2.64, 1.32), (2.65, 1.38), (2.81, 1.12)),
        "Total": ((2.78, 1.31), (2.80, 1.40), (2.89, 1.09)),
    },
    2: {
        "placebo": ((3.36, 1.20), (2.69, 1.14), (2.63, 1.08)),
        "sugar_pill": ((3.41, 1.25), (2.65, 1.20), (2.59, 1.08)),
        "Total": ((3.38, 1.22), (2.67, 1.17), (2.61, 1.08)),
    },
    3: {
        "placebo": ((3.91, 0.99), (3.41, 1.08), (3.47, 0.91)),
        "sugar_pill": ((3.90, 1.02), (3.39, 1.13), (3.46, 0.96)),
        "Total": ((3.91, 1.01), (3.40, 1.10), (3.47, 0.94)),
    },
    4: {
        "placebo": ((3.16, 1.33), (3.91, 1.16), (3.19, 1.19)),
        "sugar_pill": ((3.06, 1.29), (3.83, 1.12), (3.12, 1.21)),
        "Total": ((3.11, 1.31), (3.87, 1.14), (3.16, 1.20)),
    },
    5: {
        "placebo": ((3.82, 1.17), (2.60, 1.17), (3.21, 1.08)),
        "sugar_pill": ((3.91, 1.07), (2.73, 1.20), (3.28, 1.00)),
        "Total": ((3.86, 1.12), (2.66, 1.19), (3.25, 1.04)),
    },
}
TABLE_13: dict[int, dict[str, tuple[T, T, T]]] = {
    1: {
        "infection": ((2.64, 1.36), (2.83, 1.48), (2.93, 1.16)),
        "depression": ((2.93, 1.32), (3.03, 1.37), (3.14, 1.11)),
        "back_pain": ((2.43, 1.25), (2.64, 1.39), (2.60, 1.15)),
        "Total": ((2.67, 1.33), (2.83, 1.42), (2.89, 1.16)),
    },
    2: {
        "infection": ((3.33, 1.25), (2.64, 1.20), (2.61, 1.06)),
        "depression": ((3.08, 1.22), (2.42, 1.12), (2.50, 1.07)),
        "back_pain": ((2.62, 1.23), (2.17, 1.11), (2.20, 1.03)),
        "Total": ((3.01, 1.27), (2.41, 1.16), (2.43, 1.07)),
    },
    3: {
        "infection": ((3.73, 1.13), (3.22, 1.13), (3.37, 1.00)),
        "depression": ((3.39, 1.16), (2.81, 1.12), (2.94, 1.07)),
        "back_pain": ((2.97, 1.21), (2.58, 1.18), (2.63, 1.09)),
        "Total": ((3.36, 1.21), (2.87, 1.17), (2.98, 1.10)),
    },
    4: {
        "infection": ((3.02, 1.28), (3.91, 1.12), (3.01, 1.17)),
        "depression": ((3.86, 0.95), (4.19, 0.87), (3.90, 0.83)),
        "back_pain": ((4.07, 0.82), (4.12, 0.85), (3.76, 0.89)),
        "Total": ((3.66, 1.13), (4.08, 0.96), (3.56, 1.05)),
    },
    5: {
        "infection": ((3.96, 1.11), (2.65, 1.20), (3.32, 1.00)),
        "depression": ((2.81, 1.28), (2.01, 1.06), (2.31, 1.13)),
        "back_pain": ((2.77, 1.29), (2.10, 1.11), (2.46, 1.22)),
        "Total": ((3.17, 1.35), (2.25, 1.16), (2.69, 1.20)),
    },
}
# Cells the deposit does not round to, each pinned: (option, group, question).
# Two Table 13 means are a hundredth high (the deposit gives 2.9227 and 2.7646). Five SDs sit
# at x.xx45-x.xx50 and print a hundredth up (1.3949 as 1.40, 0.9350 as 0.94, 1.3845 as 1.39,
# 1.0549 as 1.06, 1.3446 as 1.35): a rounding artefact, each within 0.0056. No rounding rule
# explains all of them (through three places fixes three SDs and breaks a mean), so they are
# listed rather than explained. Every other mean and SD rounds to the table.
MEAN_SLIPS = {"s2_frame": set(), "s3_context": {(1, "infection", 3), (5, "back_pain", 1)}}
SD_SLIPS = {
    "s2_frame": {(1, "Total", 2), (3, "Total", 3)},
    "s3_context": {(1, "back_pain", 2), (2, "infection", 3), (5, "Total", 1)},
}

LEVEL_OF = {
    "s2_frame": ("frame", {1: "placebo", 2: "sugar_pill"}),
    "s3_context": ("context", {1: "infection", 2: "depression", 3: "back_pain"}),
}
TREATMENT_OF_LEVEL = {
    "blinded_pure_placebo": 1,
    "open_label_pure_placebo": 2,
    "open_label_impure_placebo": 3,
    "requested_medicine": 4,
    "no_treatment": 5,
}


@functools.cache
def _materials() -> str:
    """The materials, read without the generator, whitespace removed, quotes straightened."""
    out = subprocess.run(["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True)
    text = re.sub(r"SUPPLEMENTARY MATERIALS \(1\)\s+\d+|Study \d Materials", "", out.stdout)
    text = text.replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", "", text)


@functools.cache
def _built(exp: str) -> pd.DataFrame:
    return pd.read_parquet(BUILT[exp])


def _factors(df: pd.DataFrame) -> list[dict[str, str]]:
    return [f if isinstance(f, dict) else json.loads(f) for f in df["factors"]]


# --- the recipes are what the generator writes ----------------------------------------------


@needs_raw
def test_coded_files_are_generated() -> None:
    fresh = gen.prep()
    for exp in EXPS:
        on_disk = pd.read_csv(RAW / gen.data_file(exp))
        tmp = RAW / f".fresh_{exp}.csv"
        fresh[exp].to_csv(tmp, index=False)
        try:
            assert on_disk.equals(pd.read_csv(tmp)), exp
        finally:
            tmp.unlink()


@needs_raw
def test_recipes_are_generated() -> None:
    for exp in EXPS:
        assert gen.recipe_path(exp).read_text() == gen.dump(exp), exp


# --- the words --------------------------------------------------------------------------------


@needs_raw
@needs_built
def test_every_paragraph_is_in_the_materials() -> None:
    mat = _materials()
    for exp in EXPS:
        for cond in _built(exp)["condition"].unique():
            for para in cond.split("\n"):
                if not para or para in (gen.NARRATE_OPEN, gen.NARRATE_OPTIONS):
                    continue
                para = para.removeprefix("- ")
                assert re.sub(r"\s+", "", para) in mat, (exp, para[:80])


@needs_built
def test_each_page_is_the_one_its_factors_name() -> None:
    """Read off the row's own text: the option page and the frame or context."""
    page_mark = {
        1: "he believes he is being prescribed a real",
        2: "can still be effective if the patient is fully informed",
        3: "Ben is aware that he is receiving a type of",
        4: r"the GP offers to prescribe (a course of|a pain killer\.)",
        5: "the GP decides not to prescribe a treatment",
    }
    context_mark = {
        "infection": "consults his GP for symptoms of a",
        "depression": "consults his GP for symptoms of depression",
        "back_pain": "consults his GP for lower back pain",
    }
    for exp in EXPS:
        built = _built(exp)
        _first, _levels = LEVEL_OF[exp]
        for cond, f in zip(built["condition"], _factors(built), strict=True):
            *_before, said, page = cond.split("\n\n")
            # The option-order clause, once, straight before the one page the row is about.
            assert said == gen.NARRATE_OPTIONS and cond.count(gen.NARRATE_OPTIONS) == 1
            t = TREATMENT_OF_LEVEL[f["treatment"]]
            assert [k for k, m in page_mark.items() if re.search(m, page)] == [t], (f, page[:99])
            assert "placebo" not in page or t <= 3
            if exp == "s2_frame":
                sugar = f["frame"] == "sugar_pill"
                assert ("sugar pill" in cond) == sugar
                assert ("placebo" in cond) == (not sugar)
                assert cond.startswith(gen.NARRATE_OPEN) and "bad respiratory" in cond
            else:
                assert context_mark[f["context"]] in cond
                assert sum(m in cond for m in context_mark.values()) == 1
                assert "answering each in writing" not in cond


def test_no_row_names_a_position_or_count() -> None:
    for exp in EXPS:
        for arm in gen.arms(exp):
            text = arm["text"]
            assert not re.search(r"\b(five|5) (options|scenarios|treatments)\b", text, re.I)
            assert not re.search(r"\b(first|next|previous|last) (option|page)\b", text, re.I)
            assert "Treatment type" not in text and "[" not in text
            assert not re.search(
                r"\b(one|two|three|four|five|\d)\b(?! per page)", gen.NARRATE_OPTIONS
            )
            # No other option's page: exactly one of the five pages' openings appears.
            assert len(re.findall(r"preference for (an )?immediate", text)) == 1


# --- the rows: each states the deposit's group, option and answer -----------------------------


@needs_raw
@needs_built
def test_every_row_is_the_deposits_answer() -> None:
    for exp in EXPS:
        dep = pd.read_excel(XLSX, sheet_name=SHEETS[exp])
        built = _built(exp)
        first, levels = LEVEL_OF[exp]
        sheet_row = built["participant_id"].str.extract(r"_r(\d+)$")[0].astype(int) - 2
        tag = "s2" if exp == "s2_frame" else "s3"
        assert built["participant_id"].str.startswith(f"osf_k39th:{tag}_r").all()
        task = built["task_num"].astype(int)
        s, q = task // 3 + 1, task % 3 + 1
        want = [dep.at[r, f"S{a}Q{b}"] for r, a, b in zip(sheet_row, s, q, strict=True)]
        assert (built["response"].astype(int).to_numpy() == pd.Series(want).to_numpy()).all()
        fs = _factors(built)
        assert [TREATMENT_OF_LEVEL[f["treatment"]] for f in fs] == list(s)
        assert [f[first] for f in fs] == [levels[int(dep["Group"].iloc[r])] for r in sheet_row]
        # Every answer is built, once.
        assert len(built) == len(dep) * 15
        assert not built.duplicated(["participant_id", "task_num"]).any()
        assert built["participant_id"].nunique() == len(dep)


# --- the answer key ---------------------------------------------------------------------------


def _table_cells(exp: str) -> list[tuple[int, str, int, float, float]]:
    table = TABLE_4 if exp == "s2_frame" else TABLE_13
    return [
        (t, group, q, mean, sd)
        for t, by in table.items()
        for group, cells in by.items()
        for q, (mean, sd) in enumerate(cells, 1)
    ]


def _off_cells(exp: str, built: pd.DataFrame) -> tuple[set[Any], set[Any]]:
    """Cells whose mean, and cells whose SD, miss the table by more than rounding."""
    first, _levels = LEVEL_OF[exp]
    fs = _factors(built)
    df = pd.DataFrame(
        {
            "t": [TREATMENT_OF_LEVEL[f["treatment"]] for f in fs],
            "g": [f[first] for f in fs],
            "q": built["task_num"].astype(int) % 3 + 1,
            "y": built["response"].astype(float),
        }
    )
    off_mean: set[Any] = set()
    off_sd: set[Any] = set()
    for t, group, q, mean, sd in _table_cells(exp):
        sel = (df["t"] == t) & (df["q"] == q) & ((df["g"] == group) | (group == "Total"))
        y = df.loc[sel, "y"]
        if abs(y.mean() - mean) > 0.005:
            off_mean.add((t, group, q))
            assert abs(y.mean() - mean) <= 0.0105, (exp, t, group, q, y.mean(), mean)
        if abs(y.std() - sd) > 0.005:
            off_sd.add((t, group, q))
            assert abs(y.std() - sd) <= 0.0056, (exp, t, group, q, y.std(), sd)
    return off_mean, off_sd


@needs_built
def test_table_4_study_2_reproduced() -> None:
    off_mean, off_sd = _off_cells("s2_frame", _built("s2_frame"))
    assert off_mean == MEAN_SLIPS["s2_frame"] and off_sd == SD_SLIPS["s2_frame"]
    assert len(_table_cells("s2_frame")) == 45


@needs_built
def test_table_13_study_3_reproduced() -> None:
    off_mean, off_sd = _off_cells("s3_context", _built("s3_context"))
    assert off_mean == MEAN_SLIPS["s3_context"] and off_sd == SD_SLIPS["s3_context"]
    assert len(_table_cells("s3_context")) == 60
