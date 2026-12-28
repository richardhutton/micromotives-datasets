#!/usr/bin/env python3
"""Write docs/SKIPPED.md — every source not built, and why.

CLAUDE.md, Working rules: "Log every skipped or failed source with the reason."
That was satisfied only in pieces — the catalog's `buildable` column, its
`has_questionnaire` column, the transfer screen's JSON — so no one place said
how many sources we had declined and on what grounds. Which means nobody could
notice that a reason had changed, or that a source had become buildable.

GENERATED, not hand-maintained, for the same reason the ledger is hand-written:
a list of 180-odd rows kept by hand goes stale in a week and then misleads. Re-run
it whenever the catalog or the screens change.

    uv run python scripts/skipped_report.py
"""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CATALOG = REPO / "data" / "catalog" / "tess_uk_foundation_sources.csv"
SCREEN = REPO / "data" / "catalog" / "uk_transfer_screen.json"
RECIPES = REPO / "recipes"
PROVENANCE = REPO / "data" / "catalog" / "uk_dataverse_provenance.json"
OUT = REPO / "docs" / "SKIPPED.md"

# Why a source is not built, most decisive reason first — a source with no
# access is not also "no questionnaire", it is simply unavailable.
REASONS = {
    "no_access": (
        "**No access.** The deposit is restricted or its files could not be "
        "retrieved. Nothing to build from."
    ),
    "no_questionnaire": (
        "**No fielded questionnaire in the deposit.** `docs/CONVENTIONS.md` makes the "
        "questionnaire the only authority on stimulus wording, and a proposal is not a "
        "substitute — the reference dataset built at least three studies from proposals "
        "using words no respondent saw. Buildable only if an instrument turns up."
    ),
    "outcome_needs_local_knowledge": (
        "**The outcome needs US knowledge.** Answering requires knowing US law, "
        "politics or institutions, so a UK respondent has no view to predict. Not "
        "rescuable by re-setting the scenario. Screened by "
        "`scripts/uk_content_screen.py`; a verdict here is the SCREEN's, and the screen "
        "agrees with hand reading on 12 of 16, so treat it as a queue order, not a "
        "ruling."
    ),
    "not_yet_reached": (
        "**Not yet reached.** Buildable, in scope, simply not built — the plan targets "
        "20% of the catalogue chosen for value, not 100%."
    ),
}


def _reshare_source(code: str) -> str | None:
    """`reshare` (open) or `ukds_reshare` (safeguarded) for a ReShare study, from its recipe."""
    if not code.startswith("reshare_"):
        return None
    for path in RECIPES.glob(f"{code}*.yaml"):
        for line in path.read_text().splitlines()[:40]:
            if line.startswith("source:"):
                return line.split(":", 1)[1].strip()
    return None


def _open_osf(code: str) -> bool:
    """An OSF study whose recipe's `licence` records a Creative Commons licence."""
    if not code.startswith("osf_"):
        return False
    for path in RECIPES.glob(f"{code}*.yaml"):
        for line in path.read_text().splitlines()[:40]:
            if line.startswith("licence:"):
                return line.split(":", 1)[1].strip().strip("'\"").upper().startswith("CC")
    return False


def main() -> int:
    with open(CATALOG) as fh:
        rows = list(csv.DictReader(fh))
    screen = json.loads(SCREEN.read_text()) if SCREEN.exists() else {}
    # A Figshare study id keeps its underscore (`figshare_32935409`), so cutting at the
    # first one would name the archive rather than the study.
    # An OSF node outside the catalogue (`osf_ct8ae`) likewise.
    # An Oxford ORA deposit (`ora_stepup`) likewise.
    built = {
        "_".join(p.stem.split("_")[:2])
        if p.stem.startswith(("figshare_", "osf_", "ora_"))
        else p.stem.split("_")[0]
        for p in RECIPES.glob("*.yaml")
    }

    groups: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    for r in rows:
        code = r["osf_code"]
        if code in built:
            continue
        if r.get("buildable") == "no-access":
            why = "no_access"
        elif r.get("has_questionnaire") == "no":
            why = "no_questionnaire"
        elif screen.get(code, {}).get("verdict") == "us-specific":
            why = "outcome_needs_local_knowledge"
        else:
            why = "not_yet_reached"
        groups[why].append((code, r.get("year", ""), r.get("title", "")))

    total = sum(len(v) for v in groups.values())
    # Counted against THIS catalogue, not against every recipe. The UK studies come
    # from Harvard Dataverse and are not among the 202 TESS foundation sources, so
    # counting all recipes in the numerator made the headline disagree with its own
    # list — "25 built" above "178 remaining" out of 202. The corpus is bigger than
    # this catalogue now, and nothing had noticed because nothing added the two.
    catalogued = {r["osf_code"] for r in rows}
    built_here = built & catalogued
    elsewhere = sorted(built - catalogued)
    lines = [
        "# Sources not built, and why",
        "",
        "<!-- GENERATED by scripts/skipped_report.py — do not edit by hand. -->",
        "",
        f"{len(built_here)} of {len(rows)} catalogued sources are built. "
        f"The remaining {total} are listed below, grouped by the reason.",
        "",
    ]
    if elsewhere:
        # Every UK Dataverse deposit was CC0 until POMIFD (licence null, usable only
        # under the use_basis recorded in this same provenance file, never
        # redistributable) -- the per-study licence is read here rather than
        # asserted, so a future non-CC0 deposit lands on the right side of this
        # sentence without anyone remembering to edit it (the same fix made to
        # scripts/experiments_table.py, for the same reason).
        provenance = json.loads(PROVENANCE.read_text()) if PROVENANCE.exists() else {}
        # Zenodo deposits are not Dataverse studies and have no provenance entry, so
        # they would otherwise be reported as Dataverse studies stating no licence.
        # Each states its own licence on its record (recorded in its recipe).
        # Figshare deposits (figshare_32935409 the first) likewise.
        # An OSF node whose recipe records an open licence joins them (osf_ct8ae,
        # public under CC BY 4.0 since 17 Nov 2026).
        zenodo = sorted(
            c
            for c in elsewhere
            if c.startswith(("zenodo", "figshare", "researchbox", "liverpool", "leeds"))
            or _open_osf(c)
            or _reshare_source(c) == "reshare"
        )
        # Safeguarded ReShare records (End User Licence), never redistributed.
        ukds_reshare = sorted(c for c in elsewhere if _reshare_source(c) == "ukds_reshare")
        # OSF nodes outside the catalogue that state no licence are used on an approval
        # their recipe records; neither Dataverse nor licensed like Zenodo.
        osf = sorted(c for c in elsewhere if c.startswith("osf_") and not _open_osf(c))
        dataverse = [
            c for c in elsewhere if c not in zenodo and c not in osf and c not in ukds_reshare
        ]
        cc0 = sorted(
            c for c in dataverse if str(provenance.get(c, {}).get("licence", "")).startswith("CC0")
        )
        restricted = sorted(c for c in dataverse if c not in cc0)

        def _state(items: list[str]) -> str:
            return "states" if len(items) == 1 else "state"

        def _are(items: list[str]) -> str:
            return "is" if len(items) == 1 else "are"

        republish_note = (
            "The UK studies come from Harvard Dataverse rather than the TESS foundation set. "
            + (
                f"{len(cc0)} of them ({', '.join(f'`{c}`' for c in cc0)}) {_state(cc0)} a CC0 "
                "licence and are the only material here that can be republished"
                if cc0
                else "None of them currently states a redistributable licence"
            )
            + (
                f"; {len(restricted)} ({', '.join(f'`{c}`' for c in restricted)}) "
                f"{_state(restricted)} no licence and {_are(restricted)} usable for research "
                "only, under the basis recorded per-study in `uk_dataverse_provenance.json`'s "
                "`use_basis`, never redistributed."
                if restricted
                else "."
            )
            + (
                f" {len(zenodo)} ({', '.join(f'`{c}`' for c in zenodo)}) "
                f"{'comes' if len(zenodo) == 1 else 'come'} from Zenodo, Figshare, ResearchBox, "
                "UKDS ReShare or OSF, under the open licence "
                "each record states and its recipe records."
                if zenodo
                else ""
            )
            + (
                f" {len(osf)} ({', '.join(f'`{c}`' for c in osf)}) "
                f"{'comes' if len(osf) == 1 else 'come'} from OSF, {_state(osf)} no licence, "
                "and {} used on an approval recorded in {} recipe, never redistributed.".format(
                    "is" if len(osf) == 1 else "are", "its" if len(osf) == 1 else "each"
                )
                if osf
                else ""
            )
            + (
                f" {len(ukds_reshare)} ({', '.join(f'`{c}`' for c in ukds_reshare)}) "
                f"{'comes' if len(ukds_reshare) == 1 else 'come'} from UK Data Service ReShare "
                "under its End User Licence (safeguarded), downloaded with rich's account, never "
                "redistributed."
                if ukds_reshare
                else ""
            )
        )
        lines += [
            f"A further {len(elsewhere)} source(s) are built from OUTSIDE this catalogue, "
            f"and so are in neither number above: {', '.join(f'`{c}`' for c in elsewhere)}. "
            f"{republish_note}",
            "",
        ]
    lines += [
        "A reason here is a *decision*, and decisions can be revisited: a source with "
        "no questionnaire becomes buildable the moment an instrument turns up, and a "
        "screen verdict is a queue order rather than a ruling.",
        "",
    ]
    for why in REASONS:
        items = sorted(groups.get(why, []))
        if not items:
            continue
        lines += [f"## {why.replace('_', ' ').title()} — {len(items)}", "", REASONS[why], ""]
        if why == "not_yet_reached":
            lines += [
                "Listed as a count rather than individually; "
                "`data/catalog/uk_shortlist.json` holds the ones queued next.",
                "",
            ]
            continue
        lines += ["| code | year | title |", "|---|---|---|"]
        lines += [f"| `{c}` | {y} | {t[:76]} |" for c, y, t in items]
        lines.append("")

    OUT.write_text("\n".join(lines))
    print(f"wrote {OUT.relative_to(REPO)}")
    for why in REASONS:
        if groups.get(why):
            print(f"  {why:32} {len(groups[why])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
