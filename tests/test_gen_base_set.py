"""Base-set generators: each recipe must stay exactly what its generator writes.

Runs each generator in check mode (it exits non-zero on any difference). Needs the
gitignored deposits and skips without them.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
GENERATORS = {
    "gen_kv3sd": "kv3sd",
    "gen_xykr7": "xykr7",
    "gen_ams2u": "ams2u",
    "gen_prf7d": "prf7d",
    "gen_dehmv": "dehmv",
    "gen_hjn6m": "hjn6m",
    "gen_4gczb": "4gczb",
    "gen_qzd3f_candidates": "qzd3f",
    "gen_4nyuc": "4nyuc",
    "gen_UKP1": "UKP1",
    "gen_yc2qb": "yc2qb",
}


@pytest.mark.parametrize("gen,study", sorted(GENERATORS.items()))
def test_recipes_are_what_the_generator_writes(gen: str, study: str) -> None:
    if not (REPO / "data" / "raw" / study).exists():
        pytest.skip(f"{study} deposit not fetched (data/raw is gitignored)")
    run = subprocess.run(
        [sys.executable, str(REPO / "scripts" / f"{gen}.py")],
        cwd=REPO,
        capture_output=True,
        text=True,
        check=False,
    )
    assert run.returncode == 0, f"{gen} check failed: {run.stdout}{run.stderr}"
