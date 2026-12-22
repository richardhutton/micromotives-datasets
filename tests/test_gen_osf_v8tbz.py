"""The osf_v8tbz recipe (IMG224, greenwashing training and eight adverts) and its answer key.

The generator reshapes the Qualtrics export to one row per person per brand, codes every
answer and quotes the words on each advert; these tests stop a hand edit drifting from it,
and check the facts the rows rest on:

- each of the 16 arms shows ONE advert, in its own version, after its own group's text, and
  quotes the catalogue's transcription of that picture;
- the group's text is the only words that differ between the two groups, and the two texts
  in main.qsf are the words of the deposit's two .docx files;
- each person saw four brands, one version each, two of them deceptive, as their
  counterbalance group says;
- the built rows reproduce the supplement's Tables SME1 and SME2 (perceived greenwashing and
  healthwashing, by advert and condition: n, mean, SD), which is also what ties each
  Stimulus k to its brand, and the thesis's sample description.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import html
import importlib.util
import json
import re
import zipfile
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

from micromotives_datasets import images as images_mod
from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_v8tbz.py"
RECIPE = REPO / "recipes" / "images" / "osf_v8tbz.yaml"
RAW = REPO / "data" / "raw" / "osf_v8tbz"
CSV = RAW / "ds.csv"
BUILT = REPO / "data" / "processed" / "images" / "osf_v8tbz.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_v8tbz", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not CSV.exists(), reason="osf_v8tbz deposit not fetched")
needs_built = pytest.mark.skipif(
    not (BUILT.exists() and CSV.exists()), reason="osf_v8tbz not built"
)


@needs_raw
def test_recipe_is_what_the_generator_writes() -> None:
    assert RECIPE.read_text() == gen.render()


@needs_raw
def test_the_coded_spreadsheet_is_what_prep_derives() -> None:
    coded = pd.read_excel(RAW / gen.DATA_FILE)
    pd.testing.assert_frame_equal(gen.prep(), coded, check_dtype=False)


@needs_raw
def test_catalogue_entries_are_what_the_generator_derives() -> None:
    cat = images_mod.load()
    for image_id, entry in gen.catalogue_entries().items():
        assert cat[image_id].model_dump() == entry, image_id


@needs_raw
def test_every_quoted_word_was_read_by_ocr_or_by_eye() -> None:
    read = json.loads((RAW / "ocr.json").read_text())
    assert gen.ocr_problems(read) == []


@needs_raw
def test_ocr_check_fails_on_a_word_not_in_the_picture() -> None:
    read = json.loads((RAW / "ocr.json").read_text())
    words = gen.BRANDS[1]["words"][1]
    gen.BRANDS[1]["words"][1] = [*words, "ORGANIC"]
    try:
        assert any("'ORGANIC'" in p for p in gen.ocr_problems(read))
    finally:
        gen.BRANDS[1]["words"][1] = words
    assert gen.ocr_problems(read) == []


def test_each_arm_quotes_and_shows_its_own_advert() -> None:
    rec = load(RECIPE)
    cat = images_mod.load()
    assert len(rec.condition.arms) == 16
    assert sorted(a.condition_num for a in rec.condition.arms) == list(range(16))
    for arm in rec.condition.arms:
        assert arm.raw_values is not None
        training = arm.raw_values["training"]
        k = arm.raw_values["brand"] - 1
        deceptive = arm.raw_values["deceptive"]
        assert arm.condition_num == gen.condition_num(training, k, deceptive)
        assert arm.images == [gen.image_id(k, deceptive)]
        assert arm.text.count(images_mod.IMAGE_MARKER) == 1
        img = cat[arm.images[0]]
        assert f'{gen.LEAD} "{img.text_in_image}" {images_mod.IMAGE_MARKER}' in arm.text
        assert arm.factors["brand"] == gen.BRANDS[k]["name"]
        assert ("Detecting deceptive sustainability claims" in arm.text) == (training == 1)
        assert ("The art of American advertising" in arm.text) == (training == 0)
        assert img.file == f"raw/osf_v8tbz/{gen.BRANDS[k]['key']}_{'d' if deceptive else 'n'}.jpg"


def test_the_deceptive_versions_carry_the_green_claims() -> None:
    """A sign check on the transcriptions: the environmental words sit in the deceptive versions."""
    green = re.compile(r"PLANET|CARBON|RECYCL|ENVIRONMENT|SUSTAINAB|NATURAL|RAINFOREST", re.I)
    for k in range(4):
        assert green.search(gen.ad_words(k, 1)), k
        assert not green.search(gen.ad_words(k, 0)), k


@needs_raw
def test_the_group_text_is_the_only_words_that_differ_between_groups() -> None:
    for k in range(4):
        for deceptive in (0, 1):
            a, b = gen.arm_text(0, k, deceptive), gen.arm_text(1, k, deceptive)
            assert a.replace(gen.group_text(0), "") == b.replace(gen.group_text(1), "")


@needs_raw
def test_no_row_cites_its_position_in_the_sequence() -> None:
    """Outside the instrument's own texts ("reliable third-party certification" is in one)."""
    for arm in load(RECIPE).condition.arms:
        text = arm.text.replace(
            gen.group_text(int(arm.factors["text"] == gen.TRAINING_LEVELS[1])), ""
        )
        for word in ("first", "second", "third", "fourth", "next", "previous", "Stimulus"):
            assert not re.search(rf"\b{word}\b", text), (arm.condition_num, word)


def _docx_words(path: Path) -> str:
    xml = zipfile.ZipFile(path).read("word/document.xml").decode()
    return html.unescape(" ".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>", xml, re.S)))


def _words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower().replace("’", "'"))


@needs_raw
def test_the_two_texts_are_the_docx_words() -> None:
    assert _words(gen.group_text(1)) == _words(_docx_words(RAW / "training.docx"))
    assert _words(gen.group_text(0)) == _words(_docx_words(RAW / "notraining.docx"))


@needs_raw
def test_outcomes_are_the_qsf_wording_and_every_block_asks_the_same() -> None:
    rec = load(RECIPE)
    spec = gen.outcomes_spec()  # raises if any brand/version block differs from Stimulus 1 (d)
    assert len(rec.outcomes) == 22
    assert [o.var for o in rec.outcomes] == [o["col"] for o in spec]
    assert rec.outcomes[0].scale.min == 0 and rec.outcomes[0].scale.max == 100
    assert rec.outcomes[10].question == 'I consider the advertisement to be... "Bad" - "Good"'
    assert rec.outcomes[21].question.endswith('"I would recommend this product to my friends."')


def _built() -> pd.DataFrame:
    rows = pd.read_parquet(BUILT)
    rows["pid"] = rows["participant_id"].str.removeprefix("osf_v8tbz:").astype(int)
    rows["training"] = rows["condition_num"] // 8
    rows["brand"] = rows["condition_num"] % 8 // 2 + 1
    rows["deceptive"] = rows["condition_num"] % 2
    return rows


@needs_built
def test_four_brands_per_person_two_deceptive_as_counterbalanced() -> None:
    rows = _built()
    per = rows.groupby("pid").agg(brands=("brand", "nunique"), training=("training", "nunique"))
    assert (per["training"] == 1).all()
    versions = rows.drop_duplicates(["pid", "brand"]).groupby(["pid", "brand"])["deceptive"]
    assert (versions.nunique() == 1).all()
    wide = gen.wide().set_index(gen.ID_VAR)
    for pid, g in rows.drop_duplicates(["pid", "brand"]).groupby("pid"):
        cb = int(wide.loc[pid, "counterbalance"])
        for _, r in g.iterrows():
            assert r["deceptive"] == int((r["brand"] <= 2) == (cb == 1)), pid
        assert int(wide.loc[pid, "condition"]) == g["training"].iloc[0]
    # 518 kept (524 less the six stopped by the screener); 7 of them stopped before any advert.
    assert per.shape[0] == 511 and (per["brands"] == 4).sum() >= 500


# Supplement Tables SME1 (perceived greenwashing) and SME2 (perceived healthwashing):
# (training M, SD, no training M, SD) per advert, the training df+2 giving the two ns.
SME1 = {
    (1, 1): (59.39, 24.56, 49.43, 25.89),
    (2, 1): (61.46, 23.95, 51.27, 28.37),
    (3, 1): (63.44, 29.02, 60.93, 27.96),
    (4, 1): (67.55, 24.76, 64.91, 22.75),
    (1, 0): (24.83, 28.09, 22.26, 25.66),
    (2, 0): (20.49, 25.43, 18.40, 21.49),
    (3, 0): (23.15, 25.63, 16.75, 23.87),
    (4, 0): (32.73, 26.56, 24.49, 24.61),
}
SME2 = {
    (1, 1): (53.82, 23.89, 43.13, 25.68),
    (2, 1): (60.14, 25.08, 56.55, 29.38),
    (3, 1): (64.83, 28.10, 61.55, 26.56),
    (4, 1): (68.06, 25.46, 64.01, 26.22),
    (1, 0): (35.78, 29.12, 30.08, 25.98),
    (2, 0): (31.87, 29.27, 26.24, 26.50),
    (3, 0): (33.97, 29.19, 36.47, 32.16),
    (4, 0): (42.61, 27.15, 39.62, 28.12),
}


@needs_built
@pytest.mark.parametrize(("table", "tasks"), [(SME1, range(0, 5)), (SME2, range(5, 10))])
def test_reproduces_the_supplement_tables_by_advert(table: dict, tasks: range) -> None:
    """The authors' rowMeans(na.rm = TRUE) of the five items, by brand, version and condition."""
    rows = _built()
    rows = rows[rows["task_num"].isin(tasks)]
    scale = rows.groupby(["pid", "training", "brand", "deceptive"])["response_num"].mean()
    scale = scale.reset_index()
    for (brand, deceptive), printed in table.items():
        got = []
        for training in (1, 0):
            g = scale[
                (scale["brand"] == brand)
                & (scale["deceptive"] == deceptive)
                & (scale["training"] == training)
            ]["response_num"]
            got += [g.mean(), g.std()]
        assert np.allclose(got, printed, atol=0.005), (brand, deceptive, got)


@needs_raw
def test_the_brand_mapping_is_not_satisfied_by_a_swap() -> None:
    """Swapping two brands' labels must break the SME1 match: the test above can fail."""
    d = gen.wide()

    def mean(k: int) -> float:
        cols = [gen.raw_column("PG", k, 1, i) for i in range(1, 6)]
        v = d[d["condition"] == "1"][cols].replace("", np.nan).astype(float)
        return float(v.mean(axis=1).mean())

    assert abs(mean(1) - SME1[(1, 1)][0]) < 0.005
    assert abs(mean(2) - SME1[(1, 1)][0]) > 1


@needs_raw
def test_reproduces_the_thesis_sample() -> None:
    """Thesis p. 10: N = 518, ages 18-79, mean 40.49 (SD 12.58), 58.11% female."""
    coded = pd.read_excel(RAW / gen.DATA_FILE).drop_duplicates(gen.ID_VAR)
    assert len(coded) == 518
    age = coded["Age"].dropna()
    assert (age.min(), age.max()) == (18, 79)
    assert round(age.mean(), 2) == 40.49 and round(age.std(), 2) == 12.58
    assert round((coded["Gender"] == "Female").mean() * 100, 2) == 58.11
