"""Every tracked experiment has one recorded mechanism family, from rich's seven.

rich (28 Dec 2026): the corpus should cover seven mechanism families, an additional
classification beside topic category and design kind. The record is
`data/catalog/experiment_families.json`, written by `scripts/experiment_families.py`
and read by the coverage page. These tests keep it complete, inside the vocabulary,
and true to rich's wording.
"""

from __future__ import annotations

import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CATALOG = REPO / "data" / "catalog"
BUILT = {"Built", "Built (risky)"}
OPEN = {"Buildable", "Needs checking", "Waiting for images"}
BASES = {"jev", "read"}
OTHER = "other"

# rich's definitions, word for word (28 Dec 2026). The catalogue file must carry exactly
# these, so a paraphrase cannot slip into the vocabulary Jev is asked over.
DEFINITIONS = {
    "Preferences Under Risk & Time": "How people weigh uncertainty, losses, and delayed "
    "rewards (risk aversion, loss aversion, impatience, discounting).",
    "Prosociality & Strategic Interaction": "How people act when outcomes depend on others "
    "(trust, fairness, cooperation, reciprocity, altruism, cheating).",
    "Social Influence & Norms": "How peer behavior, social expectations, conformity, status, "
    "and group identity shift individual choices.",
    "Beliefs, Attention & Information Processing": "How people update their beliefs (or fail "
    "to) when exposed to new facts, framing, defaults, reminders, or persuasion.",
    "Rules, Incentives & Compliance": "How people respond to formal institutions like prices, "
    "subsidies, fines, audits, laws, and monitoring.",
    "Habit, Effort & Self-Control": "How people bridge the gap between intention and action "
    "over time when tasks are costly or tedious (health, studying, saving, conservation).",
    "Human–Environment & Human–System Interaction": "How context shapes behavior inside "
    "digital interfaces, algorithms/AI advice, hiring/market structures, and resource "
    "constraints.",
}


def _recorded() -> dict[str, dict]:
    data: dict[str, dict] = json.loads((CATALOG / "experiment_families.json").read_text())[
        "families"
    ]
    return data


def _vocabulary() -> list[dict[str, str]]:
    fams: list[dict[str, str]] = json.loads((CATALOG / "mechanism_families.json").read_text())[
        "families"
    ]
    return fams


def _tracked() -> list[tuple[str, str]]:
    """(key, status) for every built or open experiment on both lists."""
    out = []
    for r in json.loads((CATALOG / "experiment_list.json").read_text())["rows"]:
        out.append((f"text:{r.get('recipe') or r['id']}", r["status"]))
    for r in json.loads((CATALOG / "image_experiment_list.json").read_text())["rows"]:
        out.append((f"image:{r['id']}", r["status"]))
    return [(k, s) for k, s in out if s in BUILT | OPEN]


def test_vocabulary_is_richs_seven_word_for_word() -> None:
    fams = _vocabulary()
    assert {f["name"]: f["definition"] for f in fams} == DEFINITIONS
    ids = [f["id"] for f in fams]
    assert len(set(ids)) == 7 and OTHER not in ids


def test_every_tracked_experiment_has_a_family() -> None:
    recorded = _recorded()
    missing = sorted(k for k, _ in _tracked() if k not in recorded)
    assert not missing, f"no family recorded in experiment_families.json for: {missing}"


def test_every_family_is_one_of_the_seven() -> None:
    allowed = {f["id"] for f in _vocabulary()} | {OTHER}
    wrong = {k: v["family"] for k, v in _recorded().items() if v["family"] not in allowed}
    assert not wrong, f"families outside mechanism_families.json: {wrong}"


def test_other_and_close_calls_were_read() -> None:
    """Never auto-accept: anything Jev called 'other', or was unsure of, must have been
    read by a person (basis 'read'), and a read entry keeps Jev's answer and a reason."""
    recorded = _recorded()
    assert {v["basis"] for v in recorded.values()} <= BASES
    unread = sorted(
        k
        for k, v in recorded.items()
        if v["basis"] == "jev"
        and (
            v["family"] == OTHER
            or v["confidence"] < 0.6
            or v["confidence"] - (v.get("runner_up_p") or 0.0) < 0.15
        )
    )
    assert not unread, f"close calls accepted without reading: {unread}"
    for k, v in recorded.items():
        if v["basis"] == "read":
            assert v.get("jev_family") and v.get("note"), k
