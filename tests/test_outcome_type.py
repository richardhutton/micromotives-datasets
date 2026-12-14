"""Scale.outcome_type and n_options: the label every row carries (rich, 14 Dec 2026)."""

from __future__ import annotations

import pytest

from micromotives_datasets.recipe import Scale


@pytest.mark.parametrize(
    "scale, label, n",
    [
        (Scale(min=1, max=7), "ordinal_scale", 7),
        (Scale(min=0, max=10), "ordinal_scale", 11),  # 11 points is still a rating scale
        (Scale(min=1, max=3), "ordinal_scale", 3),
        (Scale(min=0, max=11), "wide_numeric", 12),  # 12 is the first wide one
        (Scale(min=0, max=100), "wide_numeric", 101),
        (Scale(min=0, max=1), "binary_ordered", 2),
        (Scale(min=1, max=2, nominal=True), "binary_unordered", 2),
        (Scale(min=1, max=3, nominal=True), "nominal_choice", 3),
        (Scale(min=1, max=12, nominal=True), "nominal_choice", 12),  # many options, no order
        (Scale(min=0, max=100, decimals=2), "decimal_amount", None),
    ],
)
def test_label_and_count(scale: Scale, label: str, n: int | None) -> None:
    assert scale.outcome_type == label
    assert scale.n_options == n


def test_one_point_scale_has_no_label() -> None:
    """Left empty, so QC rule 22 reports the row instead of the build crashing."""
    assert Scale(min=3, max=3).outcome_type is None
