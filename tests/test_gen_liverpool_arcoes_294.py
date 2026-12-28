"""The liverpool_arcoes_294 recipe (which of two power cuts people would pay to avoid).

The generator holds the 16 choice cards as a transcription of the survey's table images, reads
each person's block and answers from the two SurveyMonkey exports, and writes one recipe.
These tests stop a hand edit drifting from it and check the facts the rows rest on, without
the generator's own reading:

- the recipe and the coded file are what the generator writes;
- the cards, re-read here by OCR (macOS Vision, at three scales) from images this test
  extracts itself, are the transcription: every cell is read as transcribed at some scale and
  never as a different level, and the payment row's label and pound signs are as transcribed;
- block 1's pages 9 and 10 carry the same image, and no other two cards do;
- from the BUILT rows, each row's card (condition_num), factors, option text and answer are
  what the export records for that person's block and question, read here by header text;
  block 1's question 13 (the repeated card) has no rows;
- the paper's abstract, as far as it can be checked: a conditional logit on the built rows
  puts winter first and peak positive.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import functools
import importlib.util
import itertools
import json
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_liverpool_arcoes_294.py"
RAW = REPO / "data" / "raw" / "liverpool_arcoes_294"
PDF = {b: RAW / f"WTP electricity Main Block {b} SurveyMonkey.pdf" for b in (1, 2)}
XLS = {b: RAW / f"WTP electricity Survey CE Block {b} output data.xls" for b in (1, 2)}
BUILT = REPO / "data" / "processed" / "liverpool_arcoes_294.parquet"


def _load() -> Any:
    spec = importlib.util.spec_from_file_location("gen_liverpool_arcoes_294", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_liverpool_arcoes_294"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _load()
needs_raw = pytest.mark.skipif(not XLS[1].exists(), reason="liverpool_arcoes_294 not downloaded")
needs_built = pytest.mark.skipif(not BUILT.exists(), reason="liverpool_arcoes_294 not built")
needs_ocr = pytest.mark.skipif(
    platform.system() != "Darwin" or not shutil.which("swiftc") or not shutil.which("sips"),
    reason="OCR uses macOS Vision through swiftc and sips",
)

QUESTION_START = "If these were the only two options available to you"


@needs_raw
def test_recipe_is_what_the_generator_writes() -> None:
    assert gen.RECIPE.read_text() == gen.dump()


@needs_raw
def test_coded_file_is_what_prep_writes() -> None:
    on_disk = pd.read_csv(RAW / gen.DATA_FILE, dtype=str)
    fresh = pd.read_csv(pd.io.common.StringIO(gen.prep().to_csv(index=False)), dtype=str)
    pd.testing.assert_frame_equal(on_disk, fresh)


# --- the cards, independently -----------------------------------------------------------------
@functools.cache
def _card_pngs(tmp: str) -> dict[tuple[int, int], Path]:
    """(block, card) -> the largest image on the card's page, extracted as PNG."""
    out = {}
    for b, k in itertools.product((1, 2), range(1, 9)):
        page = 8 + k
        prefix = Path(tmp) / f"b{b}p{page}"
        subprocess.run(
            ["pdfimages", "-png", "-f", str(page), "-l", str(page), str(PDF[b]), str(prefix)],
            check=True,
        )
        pngs = sorted(Path(tmp).glob(f"b{b}p{page}-*.png"), key=lambda p: -p.stat().st_size)
        out[(b, k)] = pngs[0]
    return out


@needs_raw
def test_only_block_1_cards_1_and_2_share_an_image(tmp_path: Path) -> None:
    pngs = _card_pngs(str(tmp_path))
    data = {key: p.read_bytes() for key, p in pngs.items()}
    same = [(x, y) for x, y in itertools.combinations(sorted(data), 2) if data[x] == data[y]]
    assert same == [((1, 1), (1, 2))]


OCR_SWIFT = """
import Foundation
import Vision
import AppKit
for path in CommandLine.arguments.dropFirst() {
    guard let img = NSImage(contentsOfFile: path),
          let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { continue }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = false
    try? VNImageRequestHandler(cgImage: cg, options: [:]).perform([req])
    print("FILE \\(path)")
    for o in (req.results ?? []) {
        if let t = o.topCandidates(1).first {
            let b = o.boundingBox
            print(String(format: "%.4f %.4f\\t", b.minX, b.midY) + t.string)
        }
    }
}
"""


def _ocr(binary: Path, png: Path, scale: int, tmp: Path) -> list[tuple[float, float, str]]:
    size = subprocess.run(
        ["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(png)],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    w = int(re.search(r"pixelWidth: (\d+)", size).group(1))  # type: ignore[union-attr]
    h = int(re.search(r"pixelHeight: (\d+)", size).group(1))  # type: ignore[union-attr]
    up = tmp / f"{png.stem}_x{scale}.png"
    subprocess.run(
        ["sips", "-z", str(h * scale), str(w * scale), str(png), "--out", str(up)],
        capture_output=True,
        check=True,
    )
    out = subprocess.run([str(binary), str(up)], capture_output=True, text=True, check=True)
    cells = []
    for line in out.stdout.splitlines()[1:]:
        pos, txt = line.split("\t", 1)
        x, y = (float(v) for v in pos.split())
        cells.append((x, y, txt.strip()))
    return cells


def _norm(s: str) -> str:
    """OCR reads the pound sign as E or the euro sign; commas and spaces are dropped."""
    return re.sub(r"[\s,]", "", s.replace("€", "£")).replace("E", "£").lower()


@needs_raw
@needs_ocr
def test_cards_read_by_ocr_are_the_transcription(tmp_path: Path) -> None:
    src = tmp_path / "ocr.swift"
    src.write_text(OCR_SWIFT)
    binary = tmp_path / "ocr"
    subprocess.run(["swiftc", "-O", str(src), "-o", str(binary)], check=True, capture_output=True)
    pngs = _card_pngs(str(tmp_path))
    attrs = ("season", "duration", "day", "time", "payment")
    for key, png in pngs.items():
        label, o1, o2 = gen.CARDS[key]
        readings: list[dict[tuple[str, str], str]] = []
        for scale in (2, 3, 4, 6):
            cells = _ocr(binary, png, scale, tmp_path)
            # Columns by left edge: labels, Option 1, Option 2. A scale whose label column is
            # not exactly the five row labels is skipped; other cells join the nearest label
            # row by height. OCR misses a cell now and then, so a cell may be absent at a scale.
            labels = sorted(
                ((y, t) for x, y, t in cells if x < 0.3 and t.strip()), key=lambda it: -it[0]
            )
            if len(labels) != 5:
                continue
            got: dict[tuple[str, str], str] = {}
            for a, (_, t) in zip(attrs, labels, strict=True):
                got[("L", a)] = t
            half_row = (labels[0][0] - labels[1][0]) / 2
            for x, y, t in cells:
                if x < 0.3 or y > labels[0][0] + half_row:  # the label column, the header
                    continue
                col = "1" if x < 0.7 else "2"
                a = attrs[min(range(5), key=lambda i: abs(labels[i][0] - y))]
                assert (col, a) not in got, (key, scale, col, a)
                got[(col, a)] = t
            readings.append(got)
            assert ("payment" in got[("L", "payment")].lower()) == (label == gen.PAY_LONG), key
        assert len(readings) >= 2, key
        for col, cells_ in (("1", o1), ("2", o2)):
            for a, want in zip(attrs, cells_, strict=True):
                seen = {_norm(r[(col, a)]) for r in readings if (col, a) in r}
                assert _norm(want) in seen, (key, col, a, want, seen)
                others = {_norm(v) for v in gen.LEVELS[a]} - {_norm(want)}
                if a == "payment":
                    # "10" against "£10": only the digits must agree; the sign is checked below.
                    others = {o for o in others if o.lstrip("£") != _norm(want).lstrip("£")}
                assert not (seen & others), (key, col, a, want, seen & others)
                if a == "payment":
                    # A pound sign (read as £, E or €) is seen at some scale where transcribed,
                    # and at none where the card prints bare digits. OCR can miss a glyph,
                    # never invent one.
                    signed = {bool(re.match(r"\D", r[(col, a)])) for r in readings if (col, a) in r}
                    assert (True in signed) == want.startswith("£"), (key, col, signed)


# --- the built rows against the export, independently ----------------------------------------
@functools.cache
def _export(b: int) -> tuple[pd.DataFrame, list[int]]:
    df = pd.read_excel(XLS[b], header=None)
    heads = [str(v) for v in df.iloc[0]]
    choice_cols = [j for j, h in enumerate(heads) if h.startswith(QUESTION_START)]
    return df.iloc[2:].reset_index(drop=True), choice_cols


@functools.cache
def _built() -> pd.DataFrame:
    return pd.read_parquet(BUILT)


def _factors(v: Any) -> dict[str, str]:
    return json.loads(v) if isinstance(v, str) else dict(v)


@needs_raw
@needs_built
def test_every_row_is_its_persons_card_and_answer() -> None:
    built = _built()
    expected: dict[tuple[str, int], tuple[int, int]] = {}
    for b in (1, 2):
        body, cols = _export(b)
        assert len(cols) == 8
        for i, row in body.iterrows():
            pid = f"arcoes294_b{b}_{int(str(i)) + 1:03d}"
            for k, c in enumerate(cols, start=1):
                v = row[c]
                if pd.isna(v) or (b, k) == (1, 2):
                    continue
                answer = {"option 1": 1, "option 2": 2}[str(v).strip()]
                expected[(pid, k - 1)] = (8 * (b - 1) + k - 1, answer)
    got = {
        (p, int(t)): (int(c), int(r))
        for p, t, c, r in zip(
            built["participant_id"].str.split(":").str[-1],
            built["task_num"],
            built["condition_num"],
            built["response_num"],
            strict=True,
        )
    }
    assert len(built) == len(expected) == 2126
    assert got == expected
    assert built["participant_id"].nunique() == 284
    assert 1 not in set(built["condition_num"])  # block 1's repeated card


@needs_raw
@needs_built
def test_each_rows_text_and_factors_are_its_card() -> None:
    built = _built()
    for c, grp in built.groupby("condition_num"):
        b, k = int(c) // 8 + 1, int(c) % 8 + 1
        label, o1, o2 = gen.CARDS[(b, k)]
        assert grp["condition"].nunique() == 1
        text = grp["condition"].iloc[0]
        f = _factors(grp["factors"].iloc[0])
        tail = text[text.index("Option 1\n") :]
        opt1, opt2 = tail.split("\n\nOption 2\n")
        lines1 = opt1.split("\n")[1:]
        lines2 = opt2.split("\n")
        labels = ["Season", "Duration", "Day of the Week", "Time of Day", label]
        assert lines1 == [f"{lab}: {v}" for lab, v in zip(labels, o1, strict=True)], (b, k)
        assert lines2 == [f"{lab}: {v}" for lab, v in zip(labels, o2, strict=True)], (b, k)
        attrs = ("season", "duration", "day", "time", "payment")
        assert [f[f"o1_{a}"] for a in attrs] == list(o1)
        assert [f[f"o2_{a}"] for a in attrs] == list(o2)
    assert set(built["outcome"].str.split("\n").str[0]) == {gen.QUESTION}


@needs_raw
@needs_built
def test_persona_is_the_export() -> None:
    built = _built()
    persona = built.drop_duplicates("participant_id").set_index("participant_id")["persona"]
    checked = 0
    for b in (1, 2):
        body, _ = _export(b)
        heads = [str(v) for v in pd.read_excel(XLS[b], header=None, nrows=1).iloc[0]]
        gcol = heads.index("Gender")
        acol = heads.index("Please select your age group")
        for i, row in body.iterrows():
            pid = f"liverpool_arcoes_294:arcoes294_b{b}_{int(str(i)) + 1:03d}"
            if pid not in persona.index:
                continue
            p = json.loads(persona[pid])
            assert p["gender"] == (None if pd.isna(row[gcol]) else str(row[gcol]).strip())
            assert p["extra"].get("age_band") == (
                None if pd.isna(row[acol]) else " ".join(str(row[acol]).split())
            )
            checked += 1
    assert checked == 284


@needs_raw
def test_block_1_answers_12_and_13_agree_most() -> None:
    """The data's side of the repeated card: of every pair of block 1 questions, 12 and 13
    agree most, at 90%, against 60% expected for independent cards with those margins."""
    body, cols = _export(1)
    rates = {}
    for i, j in itertools.combinations(range(8), 2):
        m = body[[cols[i], cols[j]]].dropna()
        rates[(i, j)] = float((m[cols[i]] == m[cols[j]]).mean())
    assert max(rates, key=lambda k: rates[k]) == (0, 1)
    assert rates[(0, 1)] > 0.89


# --- the abstract, as far as it can be checked -------------------------------------------------
@needs_built
def test_conditional_logit_puts_winter_first() -> None:
    built = _built()
    hours = {"20 mins": 1 / 3, "1 hour": 1.0, "4 hours": 4.0, "8 hours": 8.0}
    rows, chose_1 = [], []
    for f, r in zip(built["factors"], built["response_num"], strict=True):
        f = _factors(f)
        x = [
            [
                f[f"{o}_season"] == "Winter",
                f[f"{o}_time"] == "Peak",
                f[f"{o}_day"] == "Weekday",
                hours[f[f"{o}_duration"]],
                float(f[f"{o}_payment"].lstrip("£")),
            ]
            for o in ("o1", "o2")
        ]
        rows.append(np.array(x[0], float) - np.array(x[1], float))
        chose_1.append(int(r) == 1)
    d, y = np.array(rows), np.array(chose_1, float)
    beta = np.zeros(5)
    for _ in range(40):
        p = 1 / (1 + np.exp(-d @ beta))
        hess = (d * (p * (1 - p))[:, None]).T @ d
        beta += np.linalg.solve(hess, d.T @ (y - p))
    se = np.sqrt(np.diag(np.linalg.inv(hess)))
    winter, peak, _weekday, hrs, price = beta
    assert price < 0 and price / se[4] < -2
    assert winter / se[0] > 5 and hrs > 0
    wtp = -beta[:3] / price
    assert wtp[0] > 30 and wtp[0] > 3 * wtp[1] > 0  # winter far above peak, peak positive
    assert peak > 0
