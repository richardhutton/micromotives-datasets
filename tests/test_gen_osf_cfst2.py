"""The osf_cfst2 image recipes (Borghi et al., future anxiety, UK 16-26) and their checks.

- the recipes, derived data files and image-catalogue entries are what the generator writes;
- the three posts differ only where the design says, and every arm quotes its picture's words;
- every built answer equals the raw export's own column, read here independently of the
  generator's coded files (post) or the authors' long file (conjoint);
- the authors' own numbers are reproduced from the BUILT rows: condition Ns, the pairwise
  contrasts of democratic support and participation, share / like means, the five emotion
  means, the information-choice crosstab, and (approximately, a different estimator) the
  conjoint AMCEs. Coefficients cannot see the post's words (ledger: EFXNLX); they check the
  arm assignment, the outcome mapping and the answer coding.

Tests needing the gitignored repository clone or the build skip without them.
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
GEN = REPO / "scripts" / "gen_osf_cfst2.py"
RECIPES = {e: REPO / "recipes" / "images" / f"osf_cfst2_{e}.yaml" for e in ("post", "conjoint")}
BUILT = {e: REPO / "data" / "processed" / "images" / f"osf_cfst2_{e}.parquet" for e in RECIPES}


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_cfst2", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.RAW_CSV.exists(), reason="osf_cfst2 not cloned")
needs_built = pytest.mark.skipif(
    not (all(p.exists() for p in BUILT.values()) and gen.RAW_CSV.exists()),
    reason="osf_cfst2 not built",
)

# Written out here, not read from the generator.
ARM_OF_POST = {"anxiety": 0, "hope": 1, "control": 2}
N_BY_ARM = {"anxiety": 633, "hope": 631, "control": 631}
LIKERT = {"Very unlikely": 1, "Unlikely": 2, "Neither likely nor unlikely": 3, "Likely": 4}
LIKERT["Very likely"] = 5


def _read(path: Path) -> pd.DataFrame:
    """The built rows, with the source's own participant id (ids are namespaced)."""
    rows = pd.read_parquet(path)
    assert rows["participant_id"].str.startswith("osf_cfst2:").all()
    rows["participant_id"] = rows["participant_id"].str.split(":").str[1].astype(int)
    return rows


@pytest.fixture(scope="module")
def post_rows() -> pd.DataFrame:
    return _read(BUILT["post"])


@pytest.fixture(scope="module")
def conjoint_rows() -> pd.DataFrame:
    return _read(BUILT["conjoint"])


@pytest.fixture(scope="module")
def kept() -> pd.DataFrame:
    raw = pd.read_csv(gen.RAW_CSV, low_memory=False)
    return raw[raw["pre_attention_exclusion"] == "include"].set_index("id")


# ---------------------------------------------------------------------------
# The recipes as text
# ---------------------------------------------------------------------------


@needs_raw
def test_generator_reproduces_recipes_data_and_catalogue() -> None:
    files = gen.outputs()
    for path, text in files.items():
        assert path.read_text() == text, path
    assert gen.catalogue_matches()


def test_posts_quote_their_pictures_and_differ_only_by_design() -> None:
    rec = load(RECIPES["post"])
    cat = images_mod.load()
    texts = {}
    for arm in rec.condition.arms:
        (image,) = arm.images
        words = cat[image].text_in_image or ""
        assert arm.text == f'The post: "{words}" {images_mod.IMAGE_MARKER}'
        texts[arm.factors["post"]] = words
        assert arm.condition_num == ARM_OF_POST[arm.factors["post"]]
    common = "PRICES INCREASED BY MORE THAN 20%. HOWEVER, INFLATION RECENTLY CAME DOWN"
    assert all(common in t for t in texts.values())
    assert "WORRIED" in texts["anxiety"] and "HOPEFUL" not in texts["anxiety"]
    assert "HOPEFUL" in texts["hope"] and "WORRIED" not in texts["hope"]
    assert "YOUNG PEOPLE" not in texts["control"]
    assert len(set(texts.values())) == 3


def test_conjoint_carries_the_same_post_as_the_post_recipe() -> None:
    post = {a.factors["post"]: (a.text, a.images) for a in load(RECIPES["post"]).condition.arms}
    rec = load(RECIPES["conjoint"])
    assert rec.condition.template is not None
    for arm in rec.condition.arms[:50]:
        text, images = post[arm.factors["post"]]
        assert arm.text.startswith(text + "\n\nLater in the survey:\n\n")
        assert arm.images == images
        # No position in any table, and no authors' democratic / undemocratic label in text.
        assert "democratic" not in arm.text.split("<image>")[1]


# ---------------------------------------------------------------------------
# Built rows against the raw export
# ---------------------------------------------------------------------------

# The raw column behind each outcome, keyed by words of the BUILT question.
POST_COLUMN = {
    "react with an emoji": "exp_reaction",
    "share the post": "exp_share",
    "'like' on the post": "exp_like",
    "censor media": "exp_dem_censor_media",
    "only one political party": "exp_dem_one_party",
    "universal right to vote": "exp_dem_question_vote",
    "respect the results of elections": "exp_dem_respect_elections",
    "ignore court rulings": "exp_dem_ignore_courts",
    "UK parliament hinders": "exp_dem_ignore_parliament",
    "bend the law": "exp_dem_bend_law",
    "why it's important to vote": "exp_polpart_explain_vote",
    "political post in your story": "exp_polpart_share_story",
    "TikTok": "exp_polpart_send_video",
    "comments sections or group chats": "exp_polpart_discuss_online",
    "legal protest": "exp_polpart_protest",
    "view these resources": "exp_polinfo",
    "feel ... Anxious": "exp_check_anxious",
    "feel ... Angry": "exp_check_angry",
    "feel ... Hopeful": "exp_check_hopeful",
    "feel ... Happy": "exp_check_happy",
    "feel ... Calm": "exp_check_calm",
}
# The emoji each data label stands for: the authors' figure code, in the PDF's option order.
EMOJI_OF = {
    "Angry": "\U0001f621",
    "Anxious": "\U0001f630",
    "Calm": "\U0001f60c",
    "Hopeful": "\U0001f60a",
    "Happy": "\U0001f604",
}


def _column(question: str) -> str:
    hits = [c for k, c in POST_COLUMN.items() if k in question]
    assert len(hits) == 1, question
    return hits[0]


def _expected(col: str, value: Any, question: str) -> int:
    if col == "exp_reaction":
        # The answer's number is the position of the label's emoji in the question.
        options = question.split("? ", 1)[1]
        return int(options.split(f'"{EMOJI_OF[value]}"')[0].split(";")[-1].split()[0])
    if col in {"exp_share", "exp_like"}:
        return LIKERT[value]
    if col == "exp_polinfo":
        return 1 if value.startswith("Yes, ") else 2
    return int(value)


@needs_built
def test_every_post_answer_is_the_raw_export(post_rows: pd.DataFrame, kept: pd.DataFrame) -> None:
    assert len(post_rows) == 1_895 * 21
    arm = {v: k for k, v in ARM_OF_POST.items()}
    pid = post_rows["participant_id"].astype(int)
    assert (
        post_rows["condition_num"].map(arm).to_numpy() == kept.loc[pid, "exp_condition"].to_numpy()
    ).all()
    for question, block in post_rows.groupby("outcome"):
        col = _column(question)
        raw = kept.loc[block["participant_id"].astype(int), col]
        want = [_expected(col, v, question) for v in raw]
        assert (block["response"].astype(int).to_numpy() == np.array(want)).all(), col


@needs_built
def test_every_conjoint_row_is_the_authors_long_file(conjoint_rows: pd.DataFrame) -> None:
    long = pd.read_csv(gen.LONG_CSV, low_memory=False)
    assert len(long) == 1_895 * 8 and len(conjoint_rows) == 1_895 * 4
    long = long.set_index(["id", "trial", "candidate"])
    rep = {"good": "Good at handling economic matters", "bad": "Bad at handling economic matters"}
    rep["neither"] = "Neither good nor bad reputation on economic matters"
    for r in conjoint_rows.itertuples(index=False):
        pid, trial = int(r.participant_id), int(r.task_num) + 1
        for cand, side in ((1, "A"), (2, "B")):
            row = long.loc[(pid, trial, cand)]
            f = r.factors
            assert f[f"sex_{side}"] == row["conjoint_sex"]
            assert int(f[f"age_{side}"]) == row["conjoint_age"]
            assert f[f"party_{side}"] == row["conjoint_party"]
            assert f[f"behaviour_{side}"].endswith(f"({row['conjoint_dem']})")
            assert rep[f[f"reputation_{side}"]] == row["conjoint_eco"]
            # The words on screen are the level's own sentence, in its row.
            assert f"\nAge | {f['age_A']} | {f['age_B']}\n" in r.condition
        chosen = long.loc[(pid, trial, 1), "choice"]
        assert int(r.response) == (1 if chosen == "Candidate A" else 2)


# ---------------------------------------------------------------------------
# The authors' numbers from the built rows
# ---------------------------------------------------------------------------


def _wide(rows: pd.DataFrame) -> pd.DataFrame:
    arm = {v: k for k, v in ARM_OF_POST.items()}
    w = rows.pivot(index="participant_id", columns="task_num", values="response").astype(int)
    w["arm"] = rows.groupby("participant_id")["condition_num"].first().map(arm)
    return w


def _contrasts(score: pd.Series, arm: pd.Series) -> dict[str, float]:
    m = score.groupby(arm).mean()
    return {
        "anxiety - control": m["anxiety"] - m["control"],
        "anxiety - hope": m["anxiety"] - m["hope"],
        "hope - control": m["hope"] - m["control"],
    }


def _dem_pomp(w: pd.DataFrame) -> pd.Series:
    # tasks 3-9: censor, one party, question vote, respect (kept), courts, parliament, bend.
    items = [6 - w[3], 6 - w[4], 6 - w[5], w[6], 6 - w[7], 6 - w[8], 6 - w[9]]
    return (sum(items) - 7) / 28


@needs_built
def test_condition_ns(post_rows: pd.DataFrame) -> None:
    assert _wide(post_rows)["arm"].value_counts().to_dict() == N_BY_ARM


@needs_built
def test_democratic_support_and_participation_contrasts(post_rows: pd.DataFrame) -> None:
    """05_ and 07_ html, Model 1 frequentist comparison (lm, avg_comparisons), 3 decimals."""
    w = _wide(post_rows)
    dem = _contrasts(_dem_pomp(w), w["arm"])
    assert {k: round(v, 3) for k, v in dem.items()} == {
        "anxiety - control": -0.014,
        "anxiety - hope": -0.025,
        "hope - control": 0.011,
    }
    polpart = (w[[10, 11, 12, 13, 14]].sum(axis=1) - 5) / 20
    part = _contrasts(polpart, w["arm"])
    assert {k: round(v, 3) for k, v in part.items()} == {
        "anxiety - control": 0.014,
        "anxiety - hope": -0.006,
        "hope - control": 0.020,
    }
    # Swapping two arms' labels must break it: the check sees the assignment.
    swapped = w["arm"].replace({"anxiety": "hope", "hope": "anxiety"})
    assert round(_contrasts(_dem_pomp(w), swapped)["anxiety - hope"], 3) == 0.025


@needs_built
def test_share_like_and_emotion_means(post_rows: pd.DataFrame) -> None:
    """04_ html share / like pairwise tables (3 decimals); manipulation_balance.docx (2)."""
    w = _wide(post_rows)
    m = w.groupby("arm").mean()
    assert m[1].round(3).to_dict() == {"control": 2.848, "hope": 2.926, "anxiety": 3.051}
    assert m[2].round(3).to_dict() == {"control": 3.187, "hope": 3.152, "anxiety": 3.295}
    balance = {
        16: (61.11, 42.86, 47.16),  # anxious: anxiety, hope, control
        17: (55.97, 37.82, 40.10),
        18: (41.82, 57.38, 56.16),
        19: (36.08, 53.09, 51.57),
        20: (38.29, 53.56, 50.46),
    }
    for task, means in balance.items():
        got = tuple(round(float(m.loc[a, task]), 2) for a in ("anxiety", "hope", "control"))
        assert got == means, task


@needs_built
def test_information_choice_crosstab(post_rows: pd.DataFrame) -> None:
    """08_ html datasummary_crosstab: Yes 228 / 272 / 238, No 403 / 359 / 395."""
    w = _wide(post_rows)
    tab = pd.crosstab(w[15], w["arm"])
    assert tab.loc[1].to_dict() == {"anxiety": 238, "control": 228, "hope": 272}
    assert tab.loc[2].to_dict() == {"anxiety": 395, "control": 403, "hope": 359}


@needs_built
def test_conjoint_amces(conjoint_rows: pd.DataFrame) -> None:
    """conjoint_amces.docx: 06_ html's Model 0, a logit with by-person random intercepts (its
    sd is 0.01), summarised by `avg_slopes(newdata = datagrid(id = ...))`, which holds every
    other attribute at its mode and age at its mean. A plain logit on the BUILT profiles,
    evaluated at that grid, reproduces the table; the remaining gap (at most 0.001) is the
    Bayesian prior and posterior median, so 0.0015 is allowed, nothing wider."""
    recs = []
    for r in conjoint_rows.itertuples(index=False):
        for side in ("A", "B"):
            f = r.factors
            recs.append(
                {
                    "chosen": float(int(r.response) == (1 if side == "A" else 2)),
                    "age": int(f[f"age_{side}"]),
                    "sex": f[f"sex_{side}"],
                    "party": f[f"party_{side}"],
                    "democratic": f[f"behaviour_{side}"].endswith("(democratic)"),
                    "eco": f[f"reputation_{side}"],
                }
            )
    d = pd.DataFrame(recs)
    assert len(d) == 15_160
    names = ["const", "democratic", "female", "age_z", "Conservatives", "Liberal Democrats"]
    names += ["Green Party", "Reform UK", "good", "bad"]

    def design(df: pd.DataFrame, age_z: pd.Series) -> np.ndarray:
        cols = [np.ones(len(df)), df["democratic"], df["sex"] == "Female", age_z]
        cols += [df["party"] == p for p in names[4:8]]
        cols += [df["eco"] == "good", df["eco"] == "bad"]
        return np.column_stack([np.asarray(c, dtype=float) for c in cols])

    x = design(d, (d["age"] - d["age"].mean()) / d["age"].std())
    y = d["chosen"].to_numpy()
    beta = np.zeros(x.shape[1])
    for _ in range(25):  # Newton-Raphson for the logit
        p = 1 / (1 + np.exp(-x @ beta))
        beta += np.linalg.solve(x.T @ (x * (p * (1 - p))[:, None]), x.T @ (y - p))
    b = dict(zip(names, beta, strict=True))
    # The grid: every attribute at its mode, age at its mean.
    modes = {c: d[c].value_counts().idxmax() for c in ("sex", "party", "eco", "democratic")}
    assert modes == {"sex": "Male", "party": "Conservatives", "eco": "bad", "democratic": True}
    grid = dict.fromkeys(names, 0.0) | {"const": 1.0, "democratic": 1.0}
    grid |= {"Conservatives": 1.0, "bad": 1.0}

    def prob(**change: float) -> float:
        z = sum(b[n] * v for n, v in (grid | change).items())
        return float(1 / (1 + np.exp(-z)))

    labour = {"Conservatives": 0.0}
    got = {
        "Age (1 SD increase)": b["age_z"] * prob() * (1 - prob()),
        "Democratic - Undemocratic": prob() - prob(democratic=0.0),
        "Economically bad - Neither": prob() - prob(bad=0.0),
        "Economically good - Neither": prob(bad=0.0, good=1.0) - prob(bad=0.0),
        "Conservatives - Labour": prob() - prob(**labour),
        "Green Party - Labour": prob(**labour, **{"Green Party": 1.0}) - prob(**labour),
        "Liberal Democrats - Labour": prob(**labour, **{"Liberal Democrats": 1.0}) - prob(**labour),
        "Reform UK - Labour": prob(**labour, **{"Reform UK": 1.0}) - prob(**labour),
        "Female - Male": prob(female=1.0) - prob(),
    }
    published = {
        "Age (1 SD increase)": -0.018,
        "Democratic - Undemocratic": 0.147,
        "Economically bad - Neither": -0.184,
        "Economically good - Neither": 0.126,
        "Conservatives - Labour": -0.041,
        "Green Party - Labour": 0.011,
        "Liberal Democrats - Labour": -0.003,
        "Reform UK - Labour": -0.091,
        "Female - Male": 0.019,
    }
    for k, v in published.items():
        assert abs(got[k] - v) <= 0.0015, (k, round(got[k], 4), v)


# ---------------------------------------------------------------------------
# Catalogue
# ---------------------------------------------------------------------------


@needs_raw
def test_catalogued_files_are_the_repository_stimuli() -> None:
    cat = json.loads((REPO / "data" / "catalog" / "images.json").read_text())
    for post in ("anxiety", "hope", "control"):
        entry = cat[f"osf_cfst2_post_{post}"]
        path = REPO / "data" / entry["file"]
        assert path == gen.STIMULI / f"{post}_stimulus.jpg"
        assert images_mod.sha256_of(path) == entry["sha256"]
