"""The osf_kmfpg image recipe (Reynolds et al., visualising and re-expressing evidence of
policy effectiveness, England 2020) and its checks.

- the recipe, derived data file and image-catalogue entries are what the generator writes;
- the five pictures are the protocol's appendices, and each arm quotes its picture's words;
  the arms differ only where the design says;
- every built answer equals the raw export's own column, read here independently of the
  generator (columns found by their header words, labels coded from the authors' analysis.R);
- the paper's own numbers are reproduced from the BUILT rows: Table 1 (means and SDs by
  group), Table 2 (OLS, evidence vs control and the 2x2), Table 3 (comprehension), Table S1
  (Ns, gender, region, mean age) and Table S6 (support in the control group). Coefficients
  cannot see the pictures' words (ledger: EFXNLX); they check the arm assignment, the outcome
  mapping and the answer coding.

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
GEN = REPO / "scripts" / "gen_osf_kmfpg.py"
RECIPE = REPO / "recipes" / "images" / "osf_kmfpg_evidence.yaml"
BUILT = REPO / "data" / "processed" / "images" / "osf_kmfpg_evidence.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_kmfpg", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.RAW_CSV.exists(), reason="osf_kmfpg not downloaded")
needs_built = pytest.mark.skipif(
    not (BUILT.exists() and gen.RAW_CSV.exists()), reason="osf_kmfpg not built"
)

# Written out here, not read from the generator. The export's group label -> condition_num.
ARM_OF_LABEL = {
    "Invervention 1": 0,
    "Invervention 2": 1,
    "Invervention 3": 2,
    "Invervention 4": 3,
    "Invervention 5": 4,
}
NAMES = ["control", "AQ", "AQV", "AQR", "AQVR"]  # the paper's group order, by condition_num
N_BY_ARM = {0: 894, 1: 892, 2: 894, 3: 927, 4: 893}


@pytest.fixture(scope="module")
def rows() -> pd.DataFrame:
    r = pd.read_parquet(BUILT)
    assert r["participant_id"].str.startswith("osf_kmfpg:").all()
    r["participant_id"] = r["participant_id"].str.split(":").str[1].astype(int)
    return r


@pytest.fixture(scope="module")
def export() -> pd.DataFrame:
    d = pd.read_csv(gen.RAW_CSV, encoding="cp1252", dtype=str, keep_default_na=False)
    d.index = d.pop(d.columns[0]).astype(int)
    return d


# ---------------------------------------------------------------------------
# The recipe as text
# ---------------------------------------------------------------------------


@needs_raw
def test_generator_reproduces_recipe_data_and_catalogue() -> None:
    files = gen.outputs()
    for path, text in files.items():
        assert path.read_text() == text, path
    assert gen.catalogue_matches()


@needs_raw
def test_pictures_are_the_protocol_appendices_and_the_papers_supplement() -> None:
    """Each catalogued file is the protocol's embedded picture byte for byte, and the paper's
    Supplement B shows a picture under the same group (group 3's the identical file)."""
    import hashlib
    import zipfile

    cat = images_mod.load()
    with zipfile.ZipFile(gen.PROTOCOL) as z:
        prot = {n.rsplit("/", 1)[1]: z.read(n) for n in z.namelist() if "/media/" in n}
    with zipfile.ZipFile(gen.SUPPLEMENT) as z:
        supp = {n.rsplit("/", 1)[1]: z.read(n) for n in z.namelist() if "/media/" in n}
    appendix = {0: "image3.png", 1: "image4.png", 2: "image5.png", 3: "image6.png", 4: "image7.png"}
    for arm in load(RECIPE).condition.arms:
        (image,) = arm.images
        f = REPO / "data" / cat[image].file
        assert f.read_bytes() == prot[appendix[arm.condition_num]]
        assert cat[image].sha256 == hashlib.sha256(f.read_bytes()).hexdigest()
    assert prot["image5.png"] == supp["image3.png"]  # group 3: the same file in both
    assert len(supp) == 5


def test_arms_quote_their_pictures_and_differ_only_by_design() -> None:
    rec = load(RECIPE)
    cat = images_mod.load()
    words = {}
    for arm in rec.condition.arms:
        (image,) = arm.images
        w = cat[image].text_in_image or ""
        assert arm.text == f'The information shown: "{w}" {images_mod.IMAGE_MARKER}'
        words[arm.condition_num] = w
        f = arm.factors
        assert (f["evidence"] == "none") == (arm.condition_num == 0)
        assert (f["format"] == "infographic") == (arm.condition_num in {2, 4})
        assert (f["re_expression"] == "Mars bars") == (arm.condition_num in {3, 4})
    # The text panels nest: control < assert and quantify < re-express, each adding a line.
    assert (
        words[1] == words[0] + " / As a result of the two changes, people ate 11.5% fewer calories."
    )
    assert words[3] == words[1] + " / That's like every person eating 76 fewer Mars Bars per year."
    assert words[4] == words[2] + " / That's like every person eating 76 fewer Mars Bars per year"
    assert "11.5%" not in words[0] and "Mars" not in words[0] + words[1] + words[2]
    for w in words.values():
        assert "63% of adults in England are overweight or obese" in w
    assert len(set(words.values())) == 5


def test_no_recall_or_attention_item_is_an_outcome() -> None:
    qs = [o.question for o in load(RECIPE).outcomes]
    assert len(qs) == 11
    for q in qs:
        assert "remember" not in q and "select the number" not in q.lower()
        assert "Mars" not in q


# ---------------------------------------------------------------------------
# Built rows against the raw export
# ---------------------------------------------------------------------------

AGREE = {"Strongly disagree": 1, "Disagree": 2, "Somewhat disagree": 3}
AGREE |= {"Neither agree nor disagree": 4, "Somewhat agree": 5, "Agree": 6, "Strongly agree": 7}
SUPPORT = {"Strongly oppose": 1, "Oppose": 2, "Somewhat oppose": 3, "Neither support nor oppose": 4}
SUPPORT |= {"Somewhat support": 5, "Support": 6, "Strongly support": 7}


def _export_column(export: pd.DataFrame, question: str) -> str:
    """The export column whose header's item and the end of whose stem both appear in the
    built question (compared on letters and digits only, so typography cannot matter)."""
    q = _letters(question)
    hits = []
    for c in export.columns:
        if "  - " not in c:
            continue
        head, item = c.split("  - ")
        if _letters(item) in q and _letters(head)[-40:] in q:
            hits.append(c)
    assert len(hits) == 1, (question, hits)
    return hits[0]


def _letters(s: str) -> str:
    return "".join(ch for ch in s if ch.isalnum())


@needs_built
def test_every_answer_is_the_raw_export(rows: pd.DataFrame, export: pd.DataFrame) -> None:
    assert len(rows) == 4_500 * 11
    pid = rows["participant_id"]
    arm = export.loc[pid, "Intervention"].map(ARM_OF_LABEL).to_numpy()
    assert (rows["condition_num"].to_numpy() == arm).all()
    for q, block in rows.groupby("outcome"):
        question = str(q)
        col = _export_column(export, question)
        labels = SUPPORT if "support or oppose" in question else AGREE
        want = export.loc[block["participant_id"], col].str.strip().map(labels)
        assert want.notna().all(), col
        assert (block["response"].astype(int).to_numpy() == want.to_numpy()).all(), col


@needs_built
def test_persona_is_the_export(rows: pd.DataFrame, export: pd.DataFrame) -> None:
    people = rows.drop_duplicates("participant_id").set_index("participant_id")
    personas = people["persona"].map(json.loads)
    ages = export.loc[people.index, "How old are you?"]
    for pid, p in personas.items():
        a = ages[pid]
        if a == "80 or older":
            assert p["age"] is None and p["extra"] == {"age_band": "80 or older"}
        else:
            assert p["age"] == int(a) and p["extra"] == {}
    region = personas.map(lambda p: p["region"]).value_counts().to_dict()
    raw_region = export["Where in the UK do you live?\xa0"].value_counts().to_dict()
    assert region.pop("East of England") == raw_region.pop("East Anglia") == 489
    assert region == raw_region


# ---------------------------------------------------------------------------
# The paper's numbers from the built rows
# ---------------------------------------------------------------------------


def _wide(rows: pd.DataFrame) -> pd.DataFrame:
    w = rows.pivot(index="participant_id", columns="task_num", values="response").astype(int)
    w["arm"] = rows.groupby("participant_id")["condition_num"].first()
    # tasks: 0-2 reduce calories (replace, portion, both), 3-5 England helped (same order),
    # 6-8 support (replace, portion, both), 9-10 comprehension.
    w["pe_as"] = (w[2] + w[5]) / 2
    w["pe_a"] = (w[0] + w[3]) / 2
    w["pe_s"] = (w[1] + w[4]) / 2
    w["acc_as"], w["acc_a"], w["acc_s"] = w[8], w[6], w[7]
    w["sc"] = (w[9] + w[10]) / 2
    return w


# Table 1: mean (SD) by group, in NAMES order.
TABLE1 = {
    "pe_as": [(5.49, 1.42), (5.67, 1.36), (5.72, 1.26), (5.67, 1.28), (5.66, 1.34)],
    "pe_a": [(5.61, 1.29), (5.68, 1.24), (5.71, 1.18), (5.72, 1.22), (5.68, 1.28)],
    "pe_s": [(5.41, 1.43), (5.57, 1.32), (5.65, 1.28), (5.62, 1.29), (5.62, 1.36)],
    "acc_as": [(5.24, 1.67), (5.30, 1.57), (5.41, 1.53), (5.35, 1.53), (5.40, 1.56)],
    "acc_a": [(5.46, 1.56), (5.50, 1.46), (5.57, 1.43), (5.50, 1.47), (5.59, 1.46)],
    "acc_s": [(5.32, 1.64), (5.31, 1.60), (5.43, 1.55), (5.34, 1.58), (5.38, 1.61)],
}
TABLE1_SC = [(6.20, 0.943), (6.12, 1.01), (6.02, 1.10), (6.15, 0.991), (6.02, 1.10)]


@needs_built
def test_condition_ns(rows: pd.DataFrame) -> None:
    assert _wide(rows)["arm"].value_counts().to_dict() == N_BY_ARM


@needs_built
def test_table_1_means_and_sds(rows: pd.DataFrame) -> None:
    w = _wide(rows)
    g = w.groupby("arm")
    for col, want in TABLE1.items():
        got = [(round(m, 2), round(s, 2)) for m, s in zip(g[col].mean(), g[col].std(), strict=True)]
        assert got == want, col
    sc = list(zip(g["sc"].mean().round(2), g["sc"].std(), strict=True))
    for (m, s), (wm, ws) in zip(sc, TABLE1_SC, strict=True):
        assert m == wm and float(f"{s:.3g}") == ws
    combined = (round(w["pe_as"].mean(), 2), round(w["pe_as"].std(), 2))
    assert combined == (5.64, 1.33)


def _ols(y: pd.Series, x: pd.DataFrame) -> np.ndarray:
    design = np.column_stack([np.ones(len(x)), x.to_numpy(dtype=float)])
    coef, *_ = np.linalg.lstsq(design, y.to_numpy(dtype=float), rcond=None)
    return np.asarray(coef)


@needs_built
def test_table_2_and_3_models(rows: pd.DataFrame) -> None:
    w = _wide(rows)
    ev = (w["arm"] > 0).astype(int).to_frame()
    assert np.round(_ols(w["pe_as"], ev), 2).tolist() == [5.49, 0.19]
    assert np.round(_ols(w["acc_as"], ev), 2).tolist() == [5.24, 0.12]
    four = w[w["arm"] > 0]
    x = pd.DataFrame({"vis": four["arm"].isin([2, 4]), "rex": four["arm"].isin([3, 4])})
    assert len(four) == 3_606
    assert np.round(_ols(four["pe_as"], x), 2).tolist() == [5.68, 0.02, -0.03]
    assert np.round(_ols(four["acc_as"], x), 2).tolist() == [5.31, 0.08, 0.02]
    assert np.round(_ols(four["sc"], x), 2).tolist() == [6.13, -0.11, 0.01]


@needs_built
def test_table_s1_and_s6(rows: pd.DataFrame) -> None:

    people = rows.drop_duplicates("participant_id")
    p = people["persona"].map(json.loads)
    female = p.map(lambda d: d["gender"] == "Female").groupby(people["condition_num"]).sum()
    assert female.tolist() == [448, 459, 464, 489, 440]
    age = p.map(lambda d: d["age"] if d["age"] is not None else 80)  # the authors' coding
    assert round(age.mean(), 2) == 47.50 and round(age.std(), 1) == 16.7
    assert age.groupby(people["condition_num"].to_numpy()).mean().round(1).tolist() == [
        47.5,
        46.9,
        47.6,
        47.8,
        47.8,
    ]
    london = p.map(lambda d: d["region"] == "London").groupby(people["condition_num"]).sum()
    assert london.tolist() == [133, 135, 147, 148, 143]
    # S6: support among the control group, oppose (1-3) / neither (4) / support (5-7).
    w = _wide(rows)
    control = w[w["arm"] == 0]
    for col, want in {
        "acc_s": [135, 98, 661],
        "acc_a": [104, 90, 700],
        "acc_as": [132, 122, 640],
    }.items():
        v = control[col]
        assert [int((v < 4).sum()), int((v == 4).sum()), int((v > 4).sum())] == want, col


def test_block_pointer_sentences_are_dropped_and_instructions_kept() -> None:
    """Ruling 11 Dec 2026: the intro's first sentence, which counts or points at the block,
    is dropped whole; the instruction sentence stays word-for-word."""
    qs = [o.question for o in load(RECIPE).outcomes]
    for q in qs:
        assert "questions are about" not in q and "The next" not in q and "six" not in q
        assert q.startswith("Please indicate whether you ")
    agree = "Please indicate whether you agree or disagree with each statement. "
    support = "Please indicate whether you support or oppose each change. "
    assert [q.startswith(agree) for q in qs] == [True] * 6 + [False] * 3 + [True] * 2
    assert all(q.startswith(support) for q in qs[6:9])
