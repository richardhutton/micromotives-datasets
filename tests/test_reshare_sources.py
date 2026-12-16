"""UK Data Service ReShare sources (16 Dec 2026): open records are `reshare`, safeguarded
(End User Licence) ones `ukds_reshare`, and the safeguarded ones stay out of any export made
--without-ukds and out of the openly licensed layer."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str):
    sys.path.insert(0, str(ROOT / "scripts"))
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod  # dataclasses need their module registered
    spec.loader.exec_module(mod)
    return mod


def test_reshare_sources_are_known_and_layered() -> None:
    table = _load("experiments_table")
    assert {"reshare", "ukds_reshare"} <= set(table.SOURCE_LABEL)
    source = (ROOT / "scripts" / "experiments_table.py").read_text()
    assert 'self.source in ("innovation_panel", "ukds_reshare")' in source
    assert '"researchbox", "reshare")' in source  # open ReShare joins the open archives
    assert '"ukds_reshare")' in source and '"researchbox", "ukds_reshare")' not in source


def test_safeguarded_reshare_is_left_out_without_ukds() -> None:
    source = (ROOT / "scripts" / "export.py").read_text()
    assert '{"innovation_panel", "ukds_reshare"} if args.without_ukds' in source


def test_each_built_reshare_recipe_states_its_access() -> None:
    skipped = _load("skipped_report")
    for path in sorted((ROOT / "recipes").glob("reshare_*.yaml")):
        code = path.stem.split("_")[0] + "_" + path.stem.split("_")[1]
        src = skipped._reshare_source(code)
        licence = next(ln for ln in path.read_text().splitlines() if ln.startswith("licence:"))
        safeguarded = "safeguarded" in licence.lower() or "end user licence" in licence.lower()
        assert src == ("ukds_reshare" if safeguarded else "reshare"), (code, src)
