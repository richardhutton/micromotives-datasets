"""`recipes/0EIQXL_conjoint.yaml` must stay exactly what `scripts/gen_0EIQXL.py`
derives, render the fielded screen word for word, and agree row by row with
the authors' own saved model input.

The answer key is `conjoint_scaling_data` inside the deposit's
`conjoint_posterior_acme.Rdata`: the arrays the authors fed their model
(`itemID`, `candidatepositionID`, `Y`), saved by their own run. The generator
never reads that file. It recovers each slot's issue and option by matching
TEXT against the instrument specification; the authors used factor-level
position. Agreement on every slot of every built row therefore checks the
text matching, the A/B and slot-order reading, and the answer coding at once.

The data tests need the deposit (gitignored) and R, so they skip without them.
The screen test needs only the specification file.
"""

from __future__ import annotations

import functools
import importlib.util
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pandas as pd
import pytest
import yaml

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_0EIQXL.py"
RECIPE = REPO / "recipes" / "0EIQXL_conjoint.yaml"
RAW = REPO / "data" / "raw" / "0EIQXL"
RDATA = RAW / "HLV_survey.Rdata"
ACME = RAW / "conjoint_posterior_acme.Rdata"
SPEC = RAW / "Instrument_Specification.csv"
BUILT = REPO / "data" / "processed" / "0EIQXL_conjoint.parquet"

needs_spec = pytest.mark.skipif(not SPEC.exists(), reason="0EIQXL deposit not fetched")
needs_data = pytest.mark.skipif(
    not RDATA.exists() or shutil.which("Rscript") is None,
    reason="0EIQXL deposit not fetched or R not installed",
)
needs_key = pytest.mark.skipif(
    not ACME.exists() or not BUILT.exists() or shutil.which("Rscript") is None,
    reason="authors' saved model input, the built parquet or R is missing",
)


@functools.cache
def _gen():
    spec = importlib.util.spec_from_file_location("gen_0EIQXL", GEN)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules["gen_0EIQXL"] = module
    spec.loader.exec_module(module)
    return module


@functools.cache
def _derived():
    gen = _gen()
    dep = gen.load()
    arms, repeats = gen.build(dep)
    return dep, arms, repeats


# EU_Conjoint.png, transcribed by eye from the screenshot. Bold dropped.
SCREENSHOT = (
    "Now imagine that two candidates for Parliament, A and B, were asked about some of the "
    "same public policies that we just asked you about. Please look at their answers below "
    "and tell us who you would vote if this was all the information you had to go on.\n"
    "\n"
    "Issue | Candidate A | Candidate B\n"
    "How should the government be involved in subsidising (financially supporting) UK food "
    "production? | The UK should rely more on food from other countries and government should "
    "support current farmers switching into other work. | The UK should rely more on food from "
    "other countries and government should support current farmers switching into other work.\n"
    "Which of the following is closest to your view on the relationship between the UK and the "
    "European Union? | The UK should remain a member of the EU. | The UK should be out of the EU "
    "and out of the single market, but should participate in some EU programmes (e.g., in "
    "research, education, and nuclear energy)\n"
    "The UK currently gives around 0.7% of its national income to other countries in the form "
    "of aid. Many countries regard this figure as a target. Which of the following is closest "
    "to your view on foreign aid? | The UK should give the current amount of foreign aid (0.7% "
    "of national income). | The UK should give a substantial amount of foreign aid (around 1.4% "
    "of national income)."
)


def _codes_for(screen: list[tuple[int, int, int]]) -> tuple[dict[int, tuple[int, int]], tuple]:
    """A synthetic level table and a six-code key for (issue, A option, B option) rows."""
    codes: dict[int, tuple[int, int]] = {}
    key = []
    for issue, a, b in screen:
        for opt in (a, b):
            code = (issue - 1) * 5 + opt
            codes[code] = (issue, opt)
            key.append(code)
    return codes, tuple(key)


@needs_spec
def test_render_reproduces_the_fielded_screenshot() -> None:
    gen = _gen()
    codes, key = _codes_for([(8, 5, 5), (33, 2, 4), (34, 3, 5)])
    assert gen.render(key, codes, gen.read_spec()) == SCREENSHOT


@needs_spec
def test_render_rejects_a_swapped_candidate() -> None:
    """The same screen with A and B exchanged on the EU row must not pass."""
    gen = _gen()
    codes, key = _codes_for([(8, 5, 5), (33, 4, 2), (34, 3, 5)])
    assert gen.render(key, codes, gen.read_spec()) != SCREENSHOT


def test_question_carries_the_three_answers_in_screen_order() -> None:
    gen = _gen()
    pos = [gen.QUESTION.index(f'"{label}"') for label in gen.ANSWER_LABELS]
    assert pos == sorted(pos)
    assert gen.QUESTION.startswith(
        "Given only the information shown above, who would you vote for?"
    )


def test_normalise_changes_typography_never_words() -> None:
    gen = _gen()
    assert gen.normalise("The UK **should remain**.  Until  then ") == (
        "The UK should remain. Until then"
    )
    # Source spellings and slips survive.
    assert gen.normalise("The government government should") == "The government government should"
    assert gen.normalise("legal.The sale") == "legal.The sale"


@needs_data
def test_every_menu_level_resolves_and_a_corrupted_one_stops_the_generator() -> None:
    gen = _gen()
    dep, _arms, _ = _derived()
    issues = gen.read_spec()
    codes = gen.resolve_levels(dep.levels, issues)
    assert len(codes) == 170 and sorted(codes.values()) == sorted(
        (i, k) for i in range(1, 35) for k in range(1, 6)
    )
    # A word changed inside one exact level: no option matches, so it must raise.
    broken = list(dep.levels)
    broken[0] = broken[0].replace("inflation", "deflation", 1)
    with pytest.raises(ValueError):
        gen.resolve_levels(broken, issues)
    # Two levels exchanged: text and position disagree, so it must raise.
    swapped = list(dep.levels)
    swapped[0], swapped[1] = swapped[1], swapped[0]
    with pytest.raises(ValueError):
        gen.resolve_levels(swapped, issues)
    # The ambiguous duplicated pair exchanged: only the position rule can tell
    # them apart, and it must refuse rather than accept the swap silently.
    dup = list(dep.levels)
    dup[16], dup[17] = dup[17], dup[16]
    with pytest.raises(ValueError):
        gen.resolve_levels(dup, issues)


@needs_data
def test_the_recipe_is_exactly_what_the_generator_derives() -> None:
    gen = _gen()
    dep, arms, repeats = _derived()
    recipe = yaml.safe_load(RECIPE.read_text())
    assert arms == recipe["condition"]["arms"], (
        "recipe and generator have diverged: `uv run python scripts/gen_0EIQXL.py --write`, "
        "then read the diff"
    )
    assert gen.build_outcomes() == recipe["outcomes"]
    assert recipe["repeated_prompts"]["dropped"] == repeats == 1
    assert recipe["persona_label_rewrite"] == {"age": gen._age_rewrite(dep.ds)}
    with tempfile.TemporaryDirectory() as tmp:
        fresh = Path(tmp) / "wide.dta"
        gen.load(fresh)
        assert gen.spss.read(fresh).df.equals(gen.spss.read(gen.WIDE).df)


@needs_data
def test_structural_counts() -> None:
    _dep, arms, repeats = _derived()
    assert len(arms) == 18_209  # 6,070 x 3 screens, less one identical repeat
    assert repeats == 1
    for arm in arms[:200]:
        lines = arm["text"].split("\n")
        assert lines[2] == "Issue | Candidate A | Candidate B"
        assert len(lines) == 6 and all(ln.count(" | ") == 2 for ln in lines[3:])


_R_KEY = r"""
args <- commandArgs(trailingOnly = TRUE)
suppressWarnings(load(args[1]))
d <- conjoint_scaling_data
n <- d$N_respondents
out <- data.frame(resp_id = rep(seq_len(n), 3), round = rep(1:3, each = n))
out$Y <- as.vector(d$Y)
for (s in 1:3) {
  out[[paste0("item_", s)]] <- as.vector(d$itemID[, 1, s, ])
  out[[paste0("itemB_", s)]] <- as.vector(d$itemID[, 2, s, ])
  out[[paste0("A_", s)]] <- as.vector(d$candidatepositionID[, 1, s, ])
  out[[paste0("B_", s)]] <- as.vector(d$candidatepositionID[, 2, s, ])
}
out$D <- as.vector(d$D)
write.csv(out, args[2], row.names = FALSE)
"""


@functools.cache
def _authors_key() -> pd.DataFrame:
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "key.csv"
        subprocess.run(
            ["Rscript", "-e", _R_KEY, str(ACME), str(out)], check=True, capture_output=True
        )
        return pd.read_csv(out)


@needs_key
def test_built_rows_agree_with_the_authors_saved_model_input() -> None:
    """Every built row against the authors' own arrays: issue and option of all
    six cells, and the answer. Also the paper's diagnostic counts (manuscript Rmd
    line 364: responses by number of issues on which A and B differ; footnote:
    share of 'not sure' when the candidates are identical), computed from the
    built rows alone and pinned."""
    gen = _gen()
    labels = {name: i + 1 for i, name in enumerate(_derived()[0].issue_labels)}
    built = pd.read_parquet(BUILT)
    assert len(built) == 18_209 and built["participant_id"].nunique() == 6_070
    key = _authors_key()
    assert (key["item_1"] == key["itemB_1"]).all()
    key = key.set_index(["resp_id", "round"])

    differ_counts: dict[int, int] = {}
    unsure_when_identical = [0, 0]
    for row in built.itertuples():
        resp = int(row.participant_id.split(":")[1])
        rnd = int(row.task_num) + 1
        ref = key.loc[(resp, rnd)]
        f = row.factors if isinstance(row.factors, dict) else yaml.safe_load(row.factors)
        for s in (1, 2, 3):
            assert labels[f[f"issue_{s}"]] == ref[f"item_{s}"]
            assert int(f[f"position_A_{s}"]) == ref[f"A_{s}"]
            assert int(f[f"position_B_{s}"]) == ref[f"B_{s}"]
        assert int(row.response) == ref["Y"]
        d = sum(f[f"position_A_{s}"] != f[f"position_B_{s}"] for s in (1, 2, 3))
        assert d == ref["D"]
        differ_counts[d] = differ_counts.get(d, 0) + 1
        if d == 0:
            unsure_when_identical[0] += int(row.response) == 2
            unsure_when_identical[1] += 1
    # The authors' D over all 18,210 screens; the built rows lack only the one
    # dropped repeat, a screen on which the candidates differ on two issues.
    assert key["D"].value_counts().to_dict() == {0: 130, 1: 1_811, 2: 7_055, 3: 9_214}
    assert differ_counts == {0: 130, 1: 1_811, 2: 7_054, 3: 9_214}
    # Identical candidates: 97 of 130 (75%) answered "I am not sure".
    assert unsure_when_identical == [97, 130]
    assert gen.ANSWER_LABELS[1] == "I am not sure"
