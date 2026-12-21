"""`options` on unordered outcomes (micromotives-training, 18 Dec 2026; LEDGER 163).

Each check is tested both ways: the defect it must catch, and the legitimate case it
must let through. The parser is tested on every form the recipes use, and on the
texts it must REFUSE, written first (CLAUDE.md, "When widening a pattern").
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pandas as pd
import pytest

from micromotives_datasets.options import check_options, declared_ok, read_options, row_options
from micromotives_datasets.pipeline.build import build_rows
from micromotives_datasets.pipeline.qc import check
from micromotives_datasets.recipe import ItemOverride, Recipe, Scale, load
from micromotives_datasets.sources import spss

INSTR = " Only return one of 1, 2 or 3, nothing else."


# --- the parser: every form the recipes use --------------------------------


@pytest.mark.parametrize(
    "text, form",
    [
        (
            'Who? 1 means "Power"; 2 means "Achievement"; 3 means "Hedonism".' + INSTR,
            "means_quoted",
        ),
        ("Who? 1 means Power; 2 means Achievement; 3 means Hedonism." + INSTR, "means_bare"),
        ('Who? 1 "Power" 2 "Achievement" 3 "Hedonism"' + INSTR, "code_quoted"),
        ("Who?\n(1) Power\n(2) Achievement\n(3) Hedonism" + INSTR, "paren"),
        ("Who? (1) Power; (2) Achievement; (3) Hedonism" + INSTR, "paren"),
        ("Who? Options: 1 = Power, 2 = Achievement, 3 = Hedonism." + INSTR, "equals"),
    ],
)
def test_reads_each_form(text: str, form: str) -> None:
    assert read_options(text, 1, 3) == (form, ["Power", "Achievement", "Hedonism"])


def test_reads_a_plain_numbered_list_after_a_colon() -> None:
    """k7tw5 (image set): 'The snacks are: 1 Doritos Tangy Cheese; 2 ...'."""
    text = "Pick one. The snacks are: 1 Doritos Tangy Cheese; 2 Nim's crisps; 3 Gü Bar."
    assert read_options(text, 1, 3) == (
        "numbered",
        ["Doritos Tangy Cheese", "Nim's crisps", "Gü Bar"],
    )


def test_reads_bare_means_joined_by_and_in_any_order() -> None:
    """pr8zu (image set): '1 means one of the six alcoholic drinks and 0 means ...'."""
    text = "Which drink? 1 means an alcoholic drink and 0 means a soft drink."
    assert read_options(text, 0, 1) == ("means_bare", ["a soft drink", "an alcoholic drink"])


@pytest.mark.parametrize(
    "text, lo, hi",
    [
        # A quoted list after a colon must stay one form, not also read as 'numbered'.
        ('Choose: 1 means "A"; 2 means "B".', 1, 2),
        ("Choose: 1 = A, 2 = B.", 1, 2),
        # A label holding 'and' is one label, not two.
        ("Which? 1 means salt and pepper; 2 means neither.", 1, 2),
    ],
)
def test_widened_forms_do_not_misread(text: str, lo: int, hi: int) -> None:
    got = read_options(text, lo, hi)
    assert got is not None and got[0] != "numbered"
    assert "salt" not in got[1] and all(" means " not in x for x in got[1])


def test_labels_come_back_in_code_order_whatever_order_they_were_listed() -> None:
    """cmxkt lists (2), (1), (3): options[response - lo] must still be the answer's label."""
    text = "Vote?\n(2) Less likely\n(1) More likely\n(3) Neither" + INSTR
    assert read_options(text, 1, 3) == ("paren", ["More likely", "Less likely", "Neither"])


def test_a_code_outside_the_scale_is_left_out() -> None:
    """53kjy shows '(3) Not sure', which the melt drops as missing: not an option."""
    text = "True for you?\n(1) True; (2) False; (3) Not sure"
    assert read_options(text, 1, 2) == ("paren", ["True", "False"])


def test_our_order_clause_is_not_part_of_the_last_label() -> None:
    text = "Cut one? (1) Theatre; (2) English (the options were shown in a random order)"
    assert read_options(text, 1, 2) == ("paren", ["Theatre", "English"])


def test_a_real_label_ending_in_brackets_is_kept_whole() -> None:
    """Must NOT strip: the clause is ours only when it speaks of order."""
    text = "Which? (1) Yes; (2) Other (please specify)"
    assert read_options(text, 1, 2) == ("paren", ["Yes", "Other (please specify)"])


@pytest.mark.parametrize(
    "text",
    [
        'Which? 1 means "A"; 3 means "C".',  # code 2 missing
        'Which? 1 means "A"; 1 means "B"; 2 means "C".',  # code 1 twice
        'Which? 1 means ""; 2 means "B".',  # empty label
        "Which? (1) A\nsomething else\n(2) B",  # a label running over two lines
        'Which? 1 means "the "best; 2 means "B".',  # a quoted label left open
        'Which? 1 means "A"; 2 means "the "best" one".',  # a last label cut at a quote
        "Which of options 1 and 2?",  # no list at all
    ],
)
def test_refuses_what_it_cannot_read_exactly(text: str) -> None:
    assert read_options(text, 1, 2) is None


def test_two_forms_each_reading_a_full_list_is_ambiguous() -> None:
    text = 'Which? 1 means "A"; 2 means "B". (1) C (2) D'
    assert read_options(text, 1, 2) is None


def test_condition_is_read_when_the_outcome_lists_nothing() -> None:
    """jmtyn, pjneh, qzd3f list their options with the stimulus."""
    cond = "Story.\n\nWhich?\n\n(1) Female\n(2) Male\n\nOn the same page: 'Gender?'"
    got = row_options("Which? Answer with the number of the option." + INSTR, cond, 1, 2)
    assert got == ("condition:paren", ["Female", "Male"])


def test_the_last_readable_paragraph_of_the_condition_wins() -> None:
    cond = "Earlier list:\n(1) Old\n(2) Stale\n\nNow choose:\n(1) New\n(2) Fresh"
    assert row_options("Which?", cond, 1, 2) == ("condition:paren", ["New", "Fresh"])


def test_outcome_text_is_preferred_to_the_condition() -> None:
    got = row_options('Which? 1 means "A"; 2 means "B".', "(1) X\n(2) Y", 1, 2)
    assert got == ("outcome:means_quoted", ["A", "B"])


def test_declared_options_fill_a_text_with_no_codes() -> None:
    q = "Is it better if she stays at her job, cuts back to part-time, or stays home?"
    declared = ["Stays at her job", "Cuts back to part-time", "Stays home"]
    assert row_options(q, "", 1, 3, declared) == ("declared", declared)


def test_declared_options_must_agree_with_a_list_the_text_gives() -> None:
    with pytest.raises(ValueError, match="disagree"):
        row_options('Which? 1 means "A"; 2 means "B".', "", 1, 2, ["B", "A"])


def test_declared_ok_folds_typography_and_case_only() -> None:
    text = "is it better if she stays at her job or doesn’t work?"
    assert declared_ok(["Stays at her job", "doesn't work"], text) == []
    assert declared_ok(["Stays at home"], text) == ["Stays at home"]


# --- check_options: the export's three checks -------------------------------


def test_check_options_both_ways() -> None:
    ok = [
        ("r", 0, "nominal_choice", 3, ["A", "B", "C"]),
        ("r", 0, "nominal_choice", 3, ["C", "A", "B"]),
        ("r", 1, "ordinal_scale", 5, None),
    ]
    rep = check_options(ok)
    assert not (rep.missing or rep.unexpected or rep.wrong_length or rep.label_sets)
    assert rep.with_options == {("r", 0)} and rep.order_varies == {("r", 0)}

    bad = [
        ("r", 0, "binary_unordered", 2, None),
        ("r", 1, "ordinal_scale", 5, ["x"]),
        ("r", 2, "nominal_choice", 3, ["A", "B"]),
        ("r", 3, "nominal_choice", 2, ["A", "B"]),
        ("r", 3, "nominal_choice", 2, ["A", "Z"]),
    ]
    rep = check_options(bad)
    assert rep.missing == {("r", 0): 1}
    assert rep.unexpected == {("r", 1): 1}
    assert rep.wrong_length == {("r", 2): 1}
    assert rep.label_sets == {("r", 3): 2}


# --- QC rule 27, on a real build of the shared fixture ------------------------


def _nominal(recipe: Recipe) -> Recipe:
    """The fixture's first outcome made an unordered choice of seven, named in its text."""
    names = ["Red", "Orange", "Yellow", "Green", "Blue", "Indigo", "Violet"]
    listed = "; ".join(f'{i - 3} means "{n}"' for i, n in enumerate(names))
    recipe.outcomes[0].question = f"Which colour? {listed}."
    recipe.outcomes[0].scale = Scale(min=-3, max=3, nominal=True)
    return recipe


def _qc(fixture_sav: Path, recipe: Recipe) -> list[str]:
    rows = list(build_rows(spss.read(fixture_sav), recipe))
    return check(rows, recipe).failures


def test_rule27_passes_a_clean_nominal_outcome(fixture_sav, fixture_recipe) -> None:
    recipe = _nominal(fixture_recipe)
    rows = list(build_rows(spss.read(fixture_sav), recipe))
    assert check(rows, recipe).passed
    nominal = [r for r in rows if r.task_num == 0]
    assert nominal and all(r.options is not None for r in nominal)
    assert all(r.options is None for r in rows if r.task_num == 1)
    r = nominal[0]
    assert r.options is not None and r.response_num is not None and r.scale_min is not None
    assert f'means "{r.options[int(r.response_num) - r.scale_min]}"' in r.outcome


def test_rule27_fails_a_list_it_cannot_read(fixture_sav, fixture_recipe) -> None:
    recipe = _nominal(fixture_recipe)
    recipe.outcomes[0].question = "Which colour, from red to violet?"
    assert any("no options" in f for f in _qc(fixture_sav, recipe))


def test_rule27_fails_options_that_disagree_with_the_text(fixture_sav, fixture_recipe) -> None:
    recipe = _nominal(fixture_recipe)
    rows = list(build_rows(spss.read(fixture_sav), recipe))
    for r in rows:
        if r.options:
            r.options = list(reversed(r.options))
    assert any("not the row's own text" in f for f in check(rows, recipe).failures)


def test_our_answer_line_is_not_part_of_the_last_label() -> None:
    # k7tw5_study2 (verifier, 21 Dec 2026): the last snack carried our own sentence.
    text = (
        "The snacks are: 1 Doritos; 2 Galaxy; 3 Pressed by KIND Dark Chocolate Banana bar. "
        "Answer with the number of the snack you choose." + INSTR
    )
    assert read_options(text, 1, 3) == (
        "numbered",
        ["Doritos", "Galaxy", "Pressed by KIND Dark Chocolate Banana bar"],
    )


def test_a_list_of_sentences_keeps_every_full_stop() -> None:
    # Stripping only the last label's stop would make the list inconsistent (jmtyn).
    text = "Which?\n(1) Men earn.\n(2) Both earn.\n(3) Women earn." + INSTR
    assert read_options(text, 1, 3) == ("paren", ["Men earn.", "Both earn.", "Women earn."])


def test_rule27_fails_a_label_holding_our_instruction(fixture_sav, fixture_recipe) -> None:
    recipe = _nominal(fixture_recipe)
    rows = list(build_rows(spss.read(fixture_sav), recipe))
    assert check(rows, recipe).passed
    for r in rows:
        if r.options:
            r.options[-1] += ". Answer with the number of the option"
    assert any("instruction inside a label" in f for f in check(rows, recipe).failures)


def test_rule27_fails_options_on_an_ordered_outcome(fixture_sav, fixture_recipe) -> None:
    rows = list(build_rows(spss.read(fixture_sav), fixture_recipe))
    rows[0].options = ["a"] * 7
    assert any("not unordered" in f for f in check(rows, fixture_recipe).failures)


def _two_wordings(recipe: Recipe, second: str) -> Recipe:
    """Arm 1 words the same outcome's options its own way."""
    recipe = _nominal(recipe)
    recipe.condition.arms[1].items[0] = ItemOverride(
        outcome_question=recipe.outcomes[0].question.replace('"Red"', f'"{second}"')
    )
    return recipe


def test_rule27_fails_undeclared_set_variation_and_passes_declared(
    fixture_sav, fixture_recipe
) -> None:
    recipe = _two_wordings(fixture_recipe, "Scarlet")
    assert any("different option sets" in f for f in _qc(fixture_sav, recipe))
    recipe.option_sets_vary = {0: "arm 1 names the first colour differently"}
    assert not any("rule 27" in f for f in _qc(fixture_sav, recipe))


def test_rule27_fails_a_declaration_that_varies_nothing(fixture_sav, fixture_recipe) -> None:
    recipe = _nominal(fixture_recipe)
    recipe.option_sets_vary = {0: "claimed, never true"}
    assert any("all offer one set" in f for f in _qc(fixture_sav, recipe))


def test_rule27_fails_one_option_spelled_two_ways(fixture_sav, fixture_recipe) -> None:
    """Declared variation does not excuse a typographic double spelling."""
    recipe = _two_wordings(fixture_recipe, "red")
    recipe.option_sets_vary = {0: "declared, but the difference is only case"}
    assert any("spells one option more than one way" in f for f in _qc(fixture_sav, recipe))


def test_rule27_fails_a_declared_label_the_text_never_shows(fixture_sav, fixture_recipe) -> None:
    recipe = _nominal(fixture_recipe)
    recipe.outcomes[0].question = "Which colour: red, orange, yellow, green, blue, indigo?"
    names = ["Red", "Orange", "Yellow", "Green", "Blue", "Indigo", "Violet"]
    recipe.outcomes[0].scale = Scale(min=-3, max=3, nominal=True, options=names)
    failures = _qc(fixture_sav, recipe)
    assert any("appear nowhere" in f and "Violet" in f for f in failures)
    recipe.outcomes[0].question += " Or violet?"
    assert not any("rule 27" in f for f in _qc(fixture_sav, recipe))


# --- the recipe fields ------------------------------------------------------


@pytest.mark.parametrize(
    "kwargs, message",
    [
        ({"min": 1, "max": 3, "options": ["a", "b", "c"]}, "only for a nominal"),
        ({"min": 1, "max": 3, "nominal": True, "options": ["a", "b"]}, "2 options declared"),
        ({"min": 1, "max": 2, "nominal": True, "options": ["a", "a"]}, "distinct"),
    ],
)
def test_scale_refuses_bad_declared_options(kwargs: dict, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        Scale(**kwargs)


def test_a_recipe_may_not_declare_option_sets_vary_itself(tmp_path: Path) -> None:
    src = Path(__file__).resolve().parents[1] / "recipes" / "jmtyn.yaml"
    bad = tmp_path / "jmtyn.yaml"
    bad.write_text(src.read_text() + "\noption_sets_vary: {0: why}\n")
    with pytest.raises(ValueError, match=r"belongs in option_sets_vary\.json"):
        load(bad)


ROOT = Path(__file__).resolve().parents[1]


def test_every_catalogued_variation_names_a_real_recipe_and_a_reason() -> None:
    entries = json.loads((ROOT / "data/catalog/option_sets_vary.json").read_text())["recipes"]
    for name, v in entries.items():
        assert (ROOT / "recipes" / f"{name}.yaml").exists(), name
        assert v["tasks"] and v["why"].strip(), name
    assert load(ROOT / "recipes" / "osf_ct8ae_maxdiff.yaml").option_sets_vary


# --- export.options_report ----------------------------------------------------

_spec = importlib.util.spec_from_file_location("export", ROOT / "scripts" / "export.py")
assert _spec and _spec.loader
export = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(export)


def _frame(rows: list[tuple]) -> pd.DataFrame:
    cols = ["study", "recipe", "task_num", "outcome_type", "n_options", "options"]
    return pd.DataFrame(rows, columns=cols)


def _vary(tmp_path: Path, recipes: dict) -> Path:
    path = tmp_path / "vary.json"
    path.write_text(json.dumps({"recipes": recipes}))
    return path


def test_options_report_summarises_per_study(tmp_path: Path) -> None:
    rows = _frame(
        [
            ("s", "s_a", 0, "nominal_choice", 3, ["A", "B", "C"]),
            ("s", "s_a", 0, "nominal_choice", 3, ["B", "C", "A"]),
            ("s", "s_a", 1, "binary_unordered", 2, ["Yes", "No"]),
            ("s", "s_a", 2, "ordinal_scale", 5, None),
        ]
    )
    rep = export.options_report(rows, _vary(tmp_path, {}))
    assert rep["outcomes_with_options"] == 2 and rep["outcomes_order_varies"] == 1
    assert rep["by_study"]["s"]["order_varies"] == ["s_a:0"]


@pytest.mark.parametrize(
    "bad, message",
    [
        (("s", "s_a", 0, "nominal_choice", 3, None), "no options"),
        (("s", "s_a", 2, "ordinal_scale", 5, ["x"]), "not unordered"),
        (("s", "s_a", 0, "nominal_choice", 3, ["A", "B"]), "n_options"),
        (("s", "s_a", 0, "nominal_choice", 3, ["A", "B", "D"]), "different option sets"),
    ],
)
def test_options_report_stops_the_export(tmp_path: Path, bad: tuple, message: str) -> None:
    rows = _frame([("s", "s_a", 0, "nominal_choice", 3, ["A", "B", "C"]), bad])
    with pytest.raises(SystemExit, match=message):
        export.options_report(rows, _vary(tmp_path, {}))


def test_options_report_accepts_catalogued_variation_but_not_drift(tmp_path: Path) -> None:
    vary = _vary(tmp_path, {"s_a": {"tasks": [0], "why": "subsets"}})
    subsets = [
        ("s", "s_a", 0, "nominal_choice", 2, ["A", "B"]),
        ("s", "s_a", 0, "nominal_choice", 2, ["C", "D"]),
    ]
    assert export.options_report(_frame(subsets), vary)["outcomes_label_sets_vary"] == 1
    drift = [*subsets, ("s", "s_a", 0, "nominal_choice", 2, ["A", "b"])]
    with pytest.raises(SystemExit, match="spelling one option two ways"):
        export.options_report(_frame(drift), vary)
