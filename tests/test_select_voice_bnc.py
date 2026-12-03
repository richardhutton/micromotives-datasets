"""BNC row selection for the voice dataset (scripts/select_voice_bnc.py)."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import select_voice_bnc as sel


def test_region_cap_holds_every_speaker_to_15_percent() -> None:
    counts = {"a": 100, "b": 10, "c": 10, "d": 10, "e": 10, "f": 10, "g": 10, "h": 10}
    region = dict.fromkeys(counts, "North East")
    out = sel.region_cap(counts, region)
    total = sum(out.values())
    assert all(n <= 0.15 * total for n in out.values())
    assert out["a"] < 100 and out["b"] == 10  # only the dominant speaker is trimmed


def test_region_cap_leaves_balanced_regions_and_no_region_alone() -> None:
    counts = {f"s{i}": 10 for i in range(10)} | {"x": 500}
    region: dict[str, str | None] = {f"s{i}": "Wales" for i in range(10)}
    region["x"] = None
    assert sel.region_cap(counts, region) == counts


def test_unfamiliar_rows_first_and_kept_past_quota() -> None:
    rows = [
        {"context": "at home with close family or friends; x", "i": 0},
        {"context": "at work with colleagues; y", "i": 1},
        {"context": "at home with strangers", "i": 2},
    ]
    order = sel.ordered(rows, "S0001")
    assert {r["i"] for r in order[:2]} == {1, 2}
    assert sel.take(n_unfamiliar=2, quota=1) == 2
    assert sel.take(n_unfamiliar=2, quota=5) == 5


def test_quotas_raise_the_underrepresented_group() -> None:
    avail = {f"y{i}": 200 for i in range(9)} | {"old": 200}
    persona = {s: {"age_band": "18-29"} for s in avail} | {"old": {"age_band": "70+"}}
    q = sel.quotas(avail, persona, {"age_band": {"18-29": 50, "70+": 50}})
    assert q["old"] > sel.BASE > q["y0"]


def test_no_speaker_over_the_ceiling_even_with_many_unfamiliar_rows() -> None:
    assert sel.take(n_unfamiliar=281, quota=40) == sel.SPEAKER_MAX
    assert sel.take(n_unfamiliar=10, quota=160) == sel.SPEAKER_MAX
    assert sel.take(n_unfamiliar=10, quota=40) == 40
