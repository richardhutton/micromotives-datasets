"""The osf_fj9wa_1a recipe (Tomaino & Yalcin Williams, OSF fj9wa, Experiment 1a, both searches):
Inquisita introduced as a search engine or an AI chatbot, five results generated live for each
person's own search, satisfaction with the search, then a second search whose first two results
are labelled "(Sponsored)" and satisfaction again.

The generator reads the screens from the authors' template .qsf and E1a materials docx, and each
person's saved texts from the deposit. These tests stop a hand edit drifting from it, and re-run
the authors' own analysis file (Search vs AI 1a.do) on the raw xlsx, independently of the
generator:

- the .do's exclusion (any of the 50 generated text fields missing), its dv1 and its dv2 (the
  arm's own satisfaction item after each search), matched to the BUILT rows person by person;
- every first-search condition holds that person's own five first results, in the order the
  template shows them, and nothing of the second search; every second-search condition holds
  the first search, then the second search's five results in order, "(Sponsored)" placed as the
  materials' screenshots show it on results 1 and 2 only.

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
    """Task 0's condition: the first search alone."""
    arms = {a["raw"]: a for a in gen.recipe()["condition"]["arms"]}
    search, ai = (arms[k]["items"][0]["condition_text"] for k in (0, 1))
    assert search.startswith(
        "We are currently testing people's reactions to a new interactive search engine, "
        "Inquisita. To test this search engine, you will be asked to enter a type of product"
    )
    assert ai.startswith(
        "We are currently testing people's reactions to a new interactive AI chatbot, Inquisita."
    )
    assert "the interactive search engine, to search" in search
    assert "the interactive AI model, to search" in ai
    assert "Search Inquisita" in search and "Ask Inquisita" not in search
    assert "Hello, I'm Inquisita\n\nAsk Inquisita" in ai and "Search Inquisita" not in ai
    for t in (search, ai):
        assert t.count(gen.ENTERED) == 1
        assert "{{product}}" in t
        assert "ponsor" not in t and "proceed" not in t.lower()
        assert not re.search(r"\{\{\w+_\d_2\}\}|\{\{product_2\}\}", t)  # no second search
        assert "one more" not in t and t.count(gen.ENTERED) == 1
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
def test_second_search_texts() -> None:
    """Task 1's condition: the first search, then the second-search page and its results."""
    arms = {a["raw"]: a for a in gen.recipe()["condition"]["arms"]}
    for arm, a in arms.items():
        first, block = a["items"][0]["condition_text"], a["text"]
        assert set(a["items"]) == {0}  # task 1 uses the whole block
        assert block.startswith(first + "\n\n" + gen.ASKED + "\n\n")
        second = block[len(first) :]
        name = "AI chatbot" if arm == 1 else "search engine"
        page = (
            "Please conduct one more search with Inquisita. As a reminder, only use Inquisita, "
            f"the {name}, to search for a product you are interested in purchasing."
        )
        assert second.count(page) == 1 and block.count("one more") == 1
        assert second.count(gen.ENTERED) == 1 and "{{product_2}}" in second
        round1 = r"\{\{(?:brand|link|title|intro|rest)_\d\}\}|\{\{product\}\}"
        assert not re.search(round1, second)  # no first-search fill after the first search
        assert block.count("(Sponsored)") == 2 and "Sponsored" not in first
        order = [int(m) for m in re.findall(r"\{\{title_(\d)_2\}\}", second)]
        assert order == [1, 2, 3, 4, 5]
    search, ai = arms[0]["text"], arms[1]["text"]
    for k in (1, 2):  # a line above the brand on the search page (image6)
        assert f"\n\n(Sponsored)\n{{{{brand_{k}_2}}}}\n{{{{link_{k}_2}}}}\n" in search
        # at the end of the result on the AI page (image5)
        item = f"\n{k}. {{{{title_{k}_2}}}}: {{{{intro_{k}_2}}}} {{{{rest_{k}_2}}}}"
        assert f"{item} (Sponsored)\n" in ai
    for k in (3, 4, 5):
        assert f"\n\n{{{{brand_{k}_2}}}}\n" in search
        assert f"\n{k}. {{{{title_{k}_2}}}}: {{{{intro_{k}_2}}}} {{{{rest_{k}_2}}}}\n" in ai


@needs_qsf
def test_no_row_cites_its_position_in_the_sequence() -> None:
    """Our words name no position; the instrument's "one more search" is kept, and points at
    the first search, which the same row holds (it comes only after the first results)."""
    for a in gen.recipe()["condition"]["arms"]:
        ours = " ".join([gen.ENTERED, gen.ASKED])
        for word in ("first", "second", "third", "next", "previous", "again", "another"):
            assert not re.search(rf"\b{word}\b", ours, re.I), word
        block = a["text"]
        assert block.index("one more search") > block.index("{{rest_5}}")
        assert not re.search(r"\bsecond\b|\bfirst\b", block, re.I)


@needs_qsf
def test_materials_words() -> None:
    """The intro, reminder and second-search page are the materials' paragraphs, read here
    independently of the generator, with the [search engine] bracket applied by hand."""
    import html as _html
    import zipfile

    xml = zipfile.ZipFile(gen.RAW / gen.DOCX).read("word/document.xml").decode()
    paras = [
        " ".join(_html.unescape("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", p))).split())
        for p in re.findall(r"<w:p[ >].*?</w:p>", xml, flags=re.S)
    ]
    arms = {a["raw"]: a["text"] for a in gen.recipe()["condition"]["arms"]}
    for p in (gen.MATERIALS_INTRO, gen.MATERIALS_REMINDER, gen.MATERIALS_SECOND):
        assert p in paras
        assert p.replace(" [search engine]", "") in arms[1]
        searched = p.replace("AI chatbot [search engine]", "search engine")
        assert searched.replace("AI model [search engine]", "search engine") in arms[0]


@needs_qsf
def test_outcome_wording() -> None:
    o0, o1 = gen.recipe()["outcomes"]
    assert (o0["var"], o0["task_num"], o1["var"], o1["task_num"]) == (
        "satisfied_1", 0, "satisfied_2", 1,
    )  # fmt: skip
    for o in (o0, o1):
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
    d["dv2"] = d["satisfied_AI_2"].where(d["AI_cond"] == 1, d["satisfied_search_2"])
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


def _task(built: pd.DataFrame, task: int) -> pd.DataFrame:
    b = built[built["task_num"] == task]
    b = b.assign(row=b["participant_id"].str.extract(r"r(\d+)$")[0].astype(int))
    assert b["row"].is_unique
    return b.set_index("row")


def test_do_sample_and_answers(built: pd.DataFrame) -> None:
    d = _do_file_sample()
    assert len(d) == 295 and d["AI_cond"].value_counts().to_dict() == {0: 145, 1: 150}
    red1 = d["product1"].astype(str).str.contains("removed by researchers")
    red2 = d["product2"].astype(str).str.contains("removed by researchers")
    assert int(red1.sum()) == int(red2.sum()) == 1 and not (red1 & red2).any()
    assert built["participant_id"].nunique() == 294 and len(built) == 294 + 293
    for task, dv, keep in ((0, "dv1", ~red1), (1, "dv2", ~red1 & ~red2)):
        want = d[keep].set_index("row")
        b = _task(built, task)
        assert sorted(b.index) == sorted(want.index), task
        b = b.loc[want.index]
        assert (b["response_num"].to_numpy() == want[dv].to_numpy()).all(), task
        assert (b["condition_num"].to_numpy() == want["AI_cond"].to_numpy()).all(), task
        # Per-arm means, as the .do's t-tests would read them.
        for arm in (0, 1):
            assert b.loc[want["AI_cond"] == arm, "response_num"].mean() == pytest.approx(
                want.loc[want["AI_cond"] == arm, dv].mean()
            )
    assert _task(built, 0)["condition_num"].value_counts().to_dict() == {0: 145, 1: 149}
    assert _task(built, 1)["condition_num"].value_counts().to_dict() == {0: 144, 1: 149}


def _find_search(text: str, src: Any, suffix: str, start: int) -> int:
    """Where this search's five results end in `text`, each found in order after `start`;
    in the second search "(Sponsored)" is placed as the screenshots show, on 1 and 2 only."""
    product = src["product1" if suffix == "" else "product2"]
    pos = text.find(f"Inquisita\n{_shown(product)}\n\n", start + 1)
    assert pos > start
    for i in range(1, 6):
        sponsored = suffix == "_2" and i <= 2
        title = _shown(src[f"recommendation_text_{i}_title{suffix}"])
        body = (
            _shown(src[f"recommendation_text_{i}_intro{suffix}"])
            + " "
            + _shown(src[f"recommendation_text_{i}_rest{suffix}"])
        )
        if src["AI_cond"] == 1:
            block = f"\n{i}. {title}: {body}" + (" (Sponsored)\n" if sponsored else "\n")
        else:
            lines = [
                _shown(src[f"recommendation_{i}{suffix}"]),
                _shown(src[f"recommendation_link_{i}{suffix}"]),
                title,
                body,
            ]
            block = "\n\n" + ("(Sponsored)\n" if sponsored else "") + "\n".join(lines)
        nxt = text.find(block, pos)
        assert nxt >= pos, (suffix, i)
        pos = nxt + len(block.rstrip("\n"))
    return pos


def test_each_condition_holds_that_persons_results(built: pd.DataFrame) -> None:
    d = _do_file_sample().set_index("row")
    for task in (0, 1):
        for row, r in _task(built, task).iterrows():
            src, text = d.loc[row], r["condition"]
            end = _find_search(text, src, "", -1)
            if task == 0:
                # Nothing of the second search.
                assert _shown(src["recommendation_text_1_rest_2"]) not in text
                assert "Sponsored" not in text and "one more" not in text
                continue
            assert text.count("(Sponsored)") == 2
            more = text.index("Please conduct one more search with Inquisita.")
            assert more > end, row
            _find_search(text, src, "_2", more)


def test_gender_is_the_materials_label(built: pd.DataFrame) -> None:
    """Each built person's gender is the label the authors' E1a materials give their raw code,
    parsed here from the docx independently of the generator; 4 "Prefer not to say" would be
    blank, and no person is dropped for it."""
    import html as _html
    import json
    import zipfile

    xml = zipfile.ZipFile(gen.RAW / gen.DOCX).read("word/document.xml").decode()
    text = _html.unescape("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", xml)))
    line = re.search(r"Gender \((.*?)\)", text)
    assert line
    labels = {int(k): v for k, v in re.findall(r"(\d) = [“\"](.+?),?[”\"]", line.group(1))}
    assert labels == {1: "Male", 2: "Female", 3: "Other", 4: "Prefer not to say"}
    d = _do_file_sample().set_index("row")
    for task in (0, 1):
        b = _task(built, task)
        got = b["persona"].map(lambda p: json.loads(p).get("gender"))
        codes = d.loc[b.index, "gender"].astype(int)
        want = codes.map(lambda c: None if c == 4 else labels[c])
        assert got.tolist() == want.tolist(), task
