"""The osf_fj9wa_1a recipe (Tomaino & Yalcin Williams, OSF fj9wa, Experiment 1a, first search):
Inquisita introduced as a search engine or an AI chatbot, five results generated live for each
person's own search, then satisfaction with the search.

The generator reads the screens from the authors' template .qsf and each person's saved texts
from the deposit. These tests stop a hand edit drifting from it, and re-run the authors' own
analysis file (Search vs AI 1a.do) on the raw xlsx, independently of the generator:

- the .do's exclusion (any of the 50 generated text fields missing) and its dv1 (the arm's own
  first-search satisfaction item), matched to the BUILT rows person by person;
- every built condition holds that person's own five results, in the order the template shows
  them, and nothing of the second search.

No log or published numbers are deposited, so there is no external answer key. Tests needing the
gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import contextlib
import importlib.util
import re
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_fj9wa.py"
BUILT = REPO / "data" / "processed" / "osf_fj9wa_1a.parquet"
DEPOSIT = REPO / "data" / "raw" / "osf_fj9wa" / "Search vs AI 1a.xlsx"
QSF = REPO / "data" / "raw" / "osf_fj9wa" / "Search_QSF.qsf"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_fj9wa", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_fj9wa"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_qsf = pytest.mark.skipif(not QSF.exists(), reason="osf_fj9wa not fetched")


@needs_qsf
def test_recipe_is_generated() -> None:
    assert gen.RECIPE.read_text() == gen.render()


@pytest.mark.skipif(not DEPOSIT.exists(), reason="osf_fj9wa not fetched")
def test_coded_file_is_generated() -> None:
    on_disk = pd.read_csv(gen.RAW / gen.DATA_FILE)
    fresh = gen.prep()
    fresh.to_csv(tmp := gen.RAW / ".fresh.csv", index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


@needs_qsf
def test_arm_texts() -> None:
    arms = {a["raw"]: a for a in gen.recipe()["condition"]["arms"]}
    search, ai = arms[0]["text"], arms[1]["text"]
    assert search.startswith(
        "We are currently testing people's reactions to a new search engine, Inquisita.\n\n"
        "To test this search engine, you will be asked to enter a type of product"
    )
    assert ai.startswith("We are currently testing people's reactions to a new AI chatbot, Inq")
    assert "Search Inquisita" in search and "Ask Inquisita" not in search
    assert "Hello, I'm Inquisita\n\nAsk Inquisita" in ai and "Search Inquisita" not in ai
    for t in (search, ai):
        assert t.count(gen.ENTERED) == 1
        assert "{{product}}" in t
        assert "ponsor" not in t and "proceed" not in t.lower()
        assert not re.search(r"\{\{\w+_\d_2\}\}", t)  # no second-search fill
    # The search engine page: brand, address, title, then intro and continuation, five times.
    for k in range(1, 6):
        assert f"{{{{brand_{k}}}}}\n{{{{link_{k}}}}}\n{{{{title_{k}}}}}\n" in search
        assert f"{{{{intro_{k}}}}} {{{{rest_{k}}}}}" in search
        # The AI answer: a numbered "title: intro rest", no address, no separate brand line.
        assert f"\n{k}. {{{{title_{k}}}}}: {{{{intro_{k}}}}} {{{{rest_{k}}}}}" in ai
    assert "link_" not in ai and "brand_" not in ai
    order = [int(m) for m in re.findall(r"\{\{title_(\d)\}\}", search)]
    assert order == [1, 2, 3, 4, 5] == [int(m) for m in re.findall(r"\{\{title_(\d)\}\}", ai)]
    assert ai.endswith("I hope this helps!")
    assert "Let me help you with your search! Here are some options I recommend for you." in ai


@needs_qsf
def test_outcome_wording() -> None:
    (o,) = gen.recipe()["outcomes"]
    assert o["question"] == "How satisfied are you with your search experience with Inquisita?"
    assert o["scale"] == {
        "min": 1, "max": 7, "min_label": "Not at all satisfied", "max_label": "Very satisfied",
    }  # fmt: skip


def test_clean_undoes_mojibake_and_spacing() -> None:
    assert gen.clean("Nestl√©  ") == "Nestlé"
    assert gen.clean("you‚Äôre  here") == "you're here"
    assert gen.clean("plain text") == "plain text"
    with pytest.raises(UnicodeError):
        gen.clean("café")  # a real accent is not mojibake: refused, never mangled


# --- the authors' .do, re-run independently ---------------------------------------------------
def _do_file_sample() -> pd.DataFrame:
    """Search vs AI 1a.do: drop if any round-1 or round-2 field is missing; dv1 by arm."""
    d = pd.read_excel(DEPOSIT)
    d["row"] = range(1, len(d) + 1)
    for suffix in ("", "_2"):
        for i in range(1, 6):
            fields = [
                f"recommendation_{i}{suffix}",
                f"recommendation_link_{i}{suffix}",
                f"recommendation_text_{i}_title{suffix}",
                f"recommendation_text_{i}_intro{suffix}",
                f"recommendation_text_{i}_rest{suffix}",
            ]
            d = d[d[fields].notna().all(axis=1)]
    d["dv1"] = d["satisfied_AI_1"].where(d["AI_cond"] == 1, d["satisfied_search_1"])
    return d


def _shown(s: Any) -> str:
    s = str(s)
    with contextlib.suppress(UnicodeError):
        s = s.encode("mac_roman").decode("utf-8")
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"')
    return " ".join(s.replace("”", '"').split())


@pytest.fixture(scope="module")
def built() -> pd.DataFrame:
    if not BUILT.exists() or not DEPOSIT.exists():
        pytest.skip("osf_fj9wa_1a not built")
    return pd.read_parquet(BUILT)


def test_do_sample_and_answers(built: pd.DataFrame) -> None:
    d = _do_file_sample()
    assert len(d) == 295 and d["AI_cond"].value_counts().to_dict() == {0: 145, 1: 150}
    redacted = d["product1"].astype(str).str.contains("removed by researchers")
    assert int(redacted.sum()) == 1
    d = d[~redacted].set_index("row")
    assert len(built) == len(d) == built["participant_id"].nunique() == 294
    b = built.assign(row=built["participant_id"].str.extract(r"r(\d+)$")[0].astype(int))
    b = b.set_index("row").loc[d.index]
    assert (b["response_num"].to_numpy() == d["dv1"].to_numpy()).all()
    assert (b["condition_num"].to_numpy() == d["AI_cond"].to_numpy()).all()
    # Per-arm means of dv1, as the .do's first t-tests would read them.
    for arm in (0, 1):
        assert b.loc[d["AI_cond"] == arm, "response_num"].mean() == pytest.approx(
            d.loc[d["AI_cond"] == arm, "dv1"].mean()
        )


def test_each_condition_holds_that_persons_results(built: pd.DataFrame) -> None:
    d = _do_file_sample().set_index("row")
    b = built.assign(row=built["participant_id"].str.extract(r"r(\d+)$")[0].astype(int))
    for row, r in b.set_index("row").iterrows():
        src, text = d.loc[row], r["condition"]
        assert f"Inquisita\n{_shown(src['product1'])}\n\n" in text
        pos = -1
        for i in range(1, 6):
            title = _shown(src[f"recommendation_text_{i}_title"])
            body = (
                _shown(src[f"recommendation_text_{i}_intro"])
                + " "
                + _shown(src[f"recommendation_text_{i}_rest"])
            )
            if src["AI_cond"] == 1:
                block = f"{i}. {title}: {body}"
            else:
                block = "\n".join(
                    [
                        _shown(src[f"recommendation_{i}"]),
                        _shown(src[f"recommendation_link_{i}"]),
                        title,
                        body,
                    ]
                )
            nxt = text.find(block, pos + 1)
            assert nxt > pos, (row, i)
            pos = nxt
        # Nothing of the second search.
        assert _shown(src["recommendation_text_1_rest_2"]) not in text
