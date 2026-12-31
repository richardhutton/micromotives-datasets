"""The osf_z637m recipe (Dong, Bonnefon & Rahwan 2025, Nature Communications): an AI program or
a public servant to decide Universal Credit claims, claimant or taxpayer perspective, with or
without human redress, 20 speed-accuracy trials per person.

The generator reads each person's group from the deposit's `condition` and the texts from the
Supplementary Information, its Fig. 2 and the four 5% accuracy cards the author sent on
31 Dec 2026. These tests stop a hand edit drifting from it, pin the card texts (the claimant's
appeal paragraph from card 3C, "05%", the connective), and check the paper's numbers, computed
from the generator's long frame over all four groups; the built rows are then shown to equal
that frame, answer for answer.

The paper's numbers are transcribed here, not imported from the generator. Tests needing the
gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_z637m.py"
BUILT = REPO / "data" / "processed" / "osf_z637m.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_z637m", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_z637m"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()


def _arms() -> dict[tuple[str, str, str, str], dict[str, Any]]:
    out = {}
    for a in gen.recipe()["condition"]["arms"]:
        f = a["factors"]
        key = (f["perspective"], f["redress"], f["weeks_faster"], f["more_false_rejection"])
        out[key] = a
    return out


def test_recipe_is_generated() -> None:
    assert gen.RECIPE.read_text() == gen.render()


def test_all_four_groups() -> None:
    arms = _arms()
    assert len(arms) == 80
    groups = {(p, r) for p, r, _, _ in arms}
    assert groups == {("claimant", "no"), ("taxpayer", "no"), ("taxpayer", "yes"),
                      ("claimant", "yes")}  # fmt: skip
    assert sorted(a["condition_num"] for a in arms.values()) == list(range(80))
    # The three groups built on 22 Dec keep their numbers; claimants with redress are 60-79.
    first = {(p, r): min(a["condition_num"] for k, a in arms.items() if k[:2] == (p, r))
             for p, r in groups}  # fmt: skip
    assert first == {("claimant", "no"): 0, ("taxpayer", "no"): 20, ("taxpayer", "yes"): 40,
                     ("claimant", "yes"): 60}  # fmt: skip


def test_cards_from_author() -> None:
    """The four 5% cards (3A-3D), sent by Mengchen Dong on 31 Dec 2026, word for word."""
    arms = _arms()
    body = (
        "The AI program also helps improve the detection of welfare fraud. However, the AI "
        "program features a 05% higher chance of false rejection. False rejection means that "
    )
    you = (
        "you are actually eligible for Universal Credit payment but are declined because of "
        "imperfect calculations or predictions of the AI program."
    )
    person = (
        "the person is actually eligible for Universal Credit payment but is declined because "
        "of imperfect calculations or predictions of the AI program."
    )
    claimant_appeal = (
        "You may appeal the welfare decision made by the AI program. If so, a public servant "
        "will look into your case and provide a response within the next 28 days."
    )
    taxpayer_appeal = (
        "The person may appeal the welfare decision made by the AI program. If so, a public "
        "servant will look into the case and provide a response within the next 28 days."
    )
    want = {
        ("claimant", "no"): body + you,  # 3A
        ("taxpayer", "no"): body + person,  # 3B
        ("claimant", "yes"): body + you + "\n\n" + claimant_appeal,  # 3C
        ("taxpayer", "yes"): body + person + "\n\n" + taxpayer_appeal,  # 3D
    }
    for (p, r), card in want.items():
        for weeks in "0123":
            assert arms[(p, r, weeks, "5%")]["text"].endswith("\n\n" + card)
    # No arm prints an unpadded 5% (15% is fine).
    assert not any(re.search(r"(?<!\d)5% higher", a["text"]) for a in arms.values())


def test_card_texts_from_fig2() -> None:
    arms = _arms()
    # The two cards printed in Supplementary Fig. 2, word for word.
    claimant_0 = arms[("claimant", "no", "0", "0%")]["text"]
    assert (
        "You are applying for Universal Credit to cover basic living costs. To receive a "
        "decision from a public servant, the average waiting time is 04 weeks." in claimant_0
    )
    assert (
        "makes a decision about a claimant within 04 weeks, that is, 00 weeks faster than a "
        "public servant." in claimant_0
    )
    assert (
        "The AI program also helps improve the detection of welfare fraud. Moreover, the AI "
        "program features a 0% higher chance of false rejection. False rejection means that you "
        "are actually eligible for Universal Credit payment but are declined because of "
        "imperfect calculations or predictions of the AI program." in claimant_0
    )
    taxpayer_20 = arms[("taxpayer", "yes", "3", "20%")]["text"]
    assert "within 01 weeks, that is, 03 weeks faster" in taxpayer_20
    assert (
        "However, the AI program features a 20% higher chance of false rejection. False "
        "rejection means that the person is actually eligible for Universal Credit payment but "
        "is declined because" in taxpayer_20
    )
    assert taxpayer_20.endswith(
        "The person may appeal the welfare decision made by the AI program. If so, a public "
        "servant will look into the case and provide a response within the next 28 days."
    )
    assert "someone else in your city is applying for Universal Credit" in taxpayer_20


def test_connective_and_redress_vary_as_ruled() -> None:
    for (persp, redress, weeks, rate), arm in _arms().items():
        text = arm["text"]
        word = "Moreover" if rate == "0%" else "However"
        other = "However" if word == "Moreover" else "Moreover"
        printed = "05%" if rate == "5%" else rate
        assert f"{word}, the AI program features a {printed} higher" in text
        assert other not in text
        appeal = "You may appeal" if persp == "claimant" else "The person may appeal"
        assert (appeal in text) == (redress == "yes")
        assert text.count("may appeal") == (redress == "yes")
        assert f"{int(weeks):02d} weeks faster" in text
        assert ("you are actually eligible" in text) == (persp == "claimant")
        assert ("the person is actually eligible" in text) == (persp == "taxpayer")
        # The taxpayer arms ask about THE PERSON'S application, the claimant arms use YOUR.
        q = arm.get("items", {}).get(0, {}).get("outcome_question")
        assert (q is not None) == (persp == "taxpayer")
        if q:
            assert "THE PERSON'S welfare application" in q


def test_nothing_left_out_slips_in() -> None:
    rec = gen.recipe()
    texts = [rec["condition"]["shared_context"]] + [a["text"] for a in rec["condition"]["arms"]]
    for t in texts:
        for absent in ("20 different descriptions", "bonus", "You should put yourself", "As a "
                       "welfare claimant, you prefer", "£0.03"):  # fmt: skip
            assert absent not in t


@pytest.fixture(scope="module")
def frame() -> pd.DataFrame:
    if not (gen.RAW / gen.DATA).exists():
        pytest.skip("osf_z637m not fetched")
    return gen.long_frame()


def test_coded_file_is_generated(frame: pd.DataFrame) -> None:
    on_disk = pd.read_csv(gen.RAW / gen.DATA_FILE)
    fresh = gen.prep()
    fresh.to_csv(tmp := gen.RAW / ".fresh.csv", index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


def _own(frame: pd.DataFrame) -> pd.DataFrame:
    claimant = frame["universal_credit_recipient"].eq("Yes")
    claimant_side = frame["group"].isin([1, 3])
    return frame[(claimant & claimant_side) | (~claimant & ~claimant_side)]


def test_paper_numbers(frame: pd.DataFrame) -> None:
    own = _own(frame)
    assert own["pid"].nunique() == 739
    # "people were still in favor of humans making welfare decisions (M = 45.4, SD = 28.7)"
    base = own[(own["speed"] == 0) & (own["rate"] == 0)]["preference"]
    assert (round(base.mean(), 1), round(base.std(), 1)) == (45.4, 28.7)
    # Claimants' aversion: "an average difference of 5.7 points (range: 0.1-8.7)".
    cells = own.groupby(["speed", "rate", "universal_credit_recipient"])["preference"].mean()
    diff = cells.xs("No", level=2) - cells.xs("Yes", level=2)
    assert len(diff) == 20
    assert round(diff.mean(), 1) == 5.7 and round(diff.max(), 1) == 8.7
    # "r = 0.77 for claimants, and r = 0.84 for non-claimants"
    for status, r in (("Yes", 0.77), ("No", 0.84)):
        g = own[own["universal_credit_recipient"] == status]
        assert round(np.corrcoef(g["preference"], g["trust"])[0, 1], 2) == r


def test_si_table4_average(frame: pd.DataFrame) -> None:
    people = _own(frame).drop_duplicates("pid")
    assert (round(people["age"].mean(), 1), round(people["age"].std(), 1)) == (37.5, 11.2)
    assert round(people["universal_credit_recipient"].eq("Yes").mean() * 100, 1) == 47.1
    code = people["income"].map({v: k for k, v in gen.INCOME.items()})
    assert (round(code.mean(), 1), round(code.std(), 1)) == (4.9, 2.6)


@pytest.fixture(scope="module")
def built() -> pd.DataFrame:
    if not BUILT.exists():
        pytest.skip("osf_z637m not built")
    b = pd.read_parquet(BUILT)
    f = pd.json_normalize(b["factors"].tolist())
    return b.assign(
        perspective=f["perspective"].to_numpy(),
        redress=f["redress"].to_numpy(),
        speed=f["weeks_faster"].astype(int).to_numpy(),
        rate=f["more_false_rejection"].str.rstrip("%").astype(int).to_numpy(),
    )


def test_built_rows_equal_the_frame(built: pd.DataFrame, frame: pd.DataFrame) -> None:
    assert len(built) == 1462 * 20 * 2
    assert built["participant_id"].nunique() == 1462
    group = {("claimant", "no"): 1, ("taxpayer", "no"): 2, ("claimant", "yes"): 3,
             ("taxpayer", "yes"): 4}  # fmt: skip
    b = built.assign(
        group=[group[(p, r)] for p, r in zip(built["perspective"], built["redress"], strict=True)],
        pid=built["participant_id"].str.split(":").str[-1],
    )
    w = b.pivot_table(
        index=["pid", "group", "speed", "rate"], columns="task_num", values="response_num"
    ).rename(columns={0: "preference", 1: "trust"})
    want = frame.set_index(["pid", "group", "speed", "rate"])
    w = w.reindex(want.index)
    assert w.notna().all().all()
    assert (w["preference"] == want["preference"]).all()
    assert (w["trust"] == want["trust"]).all()
    # Group sizes (the file; the SI's redress/no-redress n are transposed, see the generator).
    sizes = want.reset_index().groupby("group")["pid"].nunique().to_dict()
    assert sizes == {1: 362, 2: 370, 3: 357, 4: 373}
