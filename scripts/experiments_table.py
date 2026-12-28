"""Generate `docs/EXPERIMENTS.md` — every experiment built, with its source and category.

The doc is GENERATED, not written, because the thing it describes changes every time a
recipe lands and a hand-maintained copy would drift. That is not a hypothetical: on
5 October 2026 `data/catalog/uk_dataverse_provenance.json` was found calling three
already-built deposits "prepared", and §5a of the master doc was found claiming "(all
CC0)" three days after an audit established that one of its deposits is not. Both were
hand-maintained. So almost nothing here is typed:

- **row and participant counts** come from the built parquet
- **source, licence, title, study_id** come from the recipe
- **DOI** comes from `uk_dataverse_provenance.json`, **OSF code and category** for the
  TESS layer from `tess_uk_foundation_sources.csv`
- **category, design and description** for the UK layer come from
  `data/catalog/experiment_manifest.json`, which is the only hand-authored input and
  holds only what cannot be derived

Run `--check` in CI or before a commit: it regenerates into memory and diffs against the
file on disk, so a stale doc fails rather than merely being stale.

    uv run python scripts/experiments_table.py --write
    uv run python scripts/experiments_table.py --check
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import pandas as pd
import pyarrow.parquet as pq
import yaml

REPO = Path(__file__).resolve().parents[1]
RECIPES = REPO / "recipes"
PROCESSED = REPO / "data" / "processed"
CATALOG = REPO / "data" / "catalog"
OUT = REPO / "docs" / "EXPERIMENTS.md"

MANIFEST = CATALOG / "experiment_manifest.json"
PROVENANCE = CATALOG / "uk_dataverse_provenance.json"
# recipe -> study, as the seen/unseen split groups them (scripts/make_splits.py).
# Counts lead with studies because that is SocSci210's unit: its "210" is studies,
# and "108 experiments" beside it misled (rich, 12 Oct 2026).
STUDY_OF = CATALOG / "splits" / "study_of_recipe.json"
TESS = CATALOG / "tess_uk_foundation_sources.csv"

SOURCE_LABEL = {
    "dataverse": "Harvard Dataverse",
    "innovation_panel": "UK Data Service",
    "tess": "TESS (OSF)",
    "zenodo": "Zenodo",
    "figshare": "Figshare",
    # Oxford University Research Archive (ora_stepup, 18 Dec 2026): ORA's own terms of use,
    # non-commercial research, no item licence; with the per-record layer, flagged as not
    # redistributable.
    "ora": "Oxford ORA",
    # UK Data Service ReShare (16 Dec 2026): open records (CC BY) sit with the open archives;
    # safeguarded ones (End User Licence) with the UK Data Service layer.
    "reshare": "UKDS ReShare",
    "ukds_reshare": "UK Data Service (ReShare)",
    # UK Data Service main catalogue under its End User Licence (ukds_7886, 27 Dec 2026).
    "ukds": "UK Data Service",
    # Text recipes from an OSF node outside TESS (osf_ct8ae the first). Filed by
    # their own licence: an openly licensed node sits with Zenodo and Figshare, a
    # node stating none in its own "no licence stated" layer.
    "osf": "OSF",
    # ResearchBox boxes (researchbox3299 the first text one), CC BY 4.0 site-wide.
    "researchbox": "ResearchBox",
    # A journal's own supplementary material (abeler_truthtelling, 28 Dec 2026: the
    # Econometric Society's data-and-programs zip for doi:10.3982/ECTA14673). States no
    # licence, so it sits in the no-licence layer with OSF.
    "econometrica": "Econometrica supplement",
    # University of Liverpool DataCat (liverpool_arcoes_294, 28 Dec 2026), CC BY 4.0 on the
    # record, so it sits in the open-archive layer with Zenodo and Figshare.
    "liverpool": "Liverpool DataCat",
    # Research Data Leeds (leeds_1421, 28 Dec 2026), CC BY 4.0 on the record, so it sits in
    # the open-archive layer with Zenodo, Figshare and Liverpool.
    "leeds": "Research Data Leeds",
}


# OSF projects whose study id is not the node code (Many Labs, 10 Dec 2026).
OSF_NODE = {"manylabs1": "wx7ck", "manylabs2": "8cd4r"}


def _open_osf(e: Experiment) -> bool:
    """An OSF node outside TESS whose recipe records an open (Creative Commons) licence."""
    return e.source == "osf" and bool(e.licence and e.licence.upper().startswith("CC"))


@dataclass
class Experiment:
    """One built experiment, assembled from every place that knows part of it."""

    recipe: str
    study_id: str
    source: str
    title: str
    licence: str | None
    reference: str | None
    category: str
    design: str | None
    description: str | None
    verified_against: str | None
    rows: int | None
    participants: int | None

    @property
    def is_uk(self) -> bool:
        return self.source == "dataverse"

    @property
    def is_ukds(self) -> bool:
        """The UK Data Service layer — the Innovation Panel, under its End User Licence."""
        return self.source in ("innovation_panel", "ukds_reshare") or self.source == "ukds"

    @property
    def publishable(self) -> bool:
        """CC0 is the only thing in this corpus we may redistribute.

        Derived from the recipe's own licence string rather than from the layer,
        so a future non-CC0 Dataverse deposit or a future licensed TESS deposit
        lands on the right side of the line without anyone remembering to move it.
        """
        return bool(self.licence and self.licence.startswith("CC0"))


def _recipe_head(path: Path) -> dict[str, str]:
    """Top-level scalars from a recipe, read without parsing the whole file.

    The conjoint recipes are 13-57MB of machine-generated arms and `yaml.safe_load`
    on all of them takes over a minute. Only the header scalars are needed here,
    and they are always in the first few lines (before `condition:`, which is
    where the machine-generated arms live), so this slices the text BEFORE that
    key and parses the slice as real YAML -- a valid partial mapping, since it
    is a prefix of complete `key: value` pairs.

    This used to regex a single line per key (`^{key}: *(.*)$`), which only
    ever captures what is on the SAME line as the key. That is correct for a
    flow scalar (`licence: CC0 1.0, ...`) and for the first line of a quoted
    scalar that wraps (POMIFD's `licence: 'None stated, ...` -- the comma that
    matters is on line one). It silently returns the bare block-scalar
    indicator for the `licence: >-` / `licence: |-` style several recipes use
    (LOGVPZ's two recipes, 6MRVOM_brexit_scenario, QQM5MC and others), whose
    actual text is on the FOLLOWING indented lines -- `licence` for every one
    of those came back as the two characters `>-`, which (correctly, if for
    the wrong reason) does not start with "CC0", so `Experiment.publishable`
    silently read them as licence-restricted. It was never visible before
    because the UK/CC0 split used to be a hardcoded label rather than computed
    from `publishable` per study -- see `render()`'s own comment on that. A
    real (if partial) YAML parse reads a block scalar correctly regardless of
    style; the regex fallback below exists only so a genuinely malformed or
    unusually-shaped header produces a missing field rather than a crash.
    """
    text = path.read_text(encoding="utf-8")
    match = re.search(r"^condition:", text, re.M)
    head_text = text[: match.start()] if match else text[:8000]
    try:
        parsed = yaml.safe_load(head_text) or {}
        if isinstance(parsed, dict):
            return {
                key: str(parsed[key])
                for key in ("study_id", "source", "title", "licence", "experiment")
                if parsed.get(key) is not None
            }
    except yaml.YAMLError:
        pass  # fall through to the line-regex fallback below

    head = text[:8000]
    out: dict[str, str] = {}
    for key in ("study_id", "source", "title", "licence", "experiment"):
        line_match = re.search(rf"^{key}: *(.*)$", head, re.M)
        if line_match:
            out[key] = line_match.group(1).strip().strip("'\"")
    return out


def _tess_index() -> dict[str, pd.Series]:
    table = pd.read_csv(TESS)
    index: dict[str, pd.Series] = {}
    for _, row in table.iterrows():
        for key in ("study_id", "osf_code", "tess_id"):
            value = row.get(key)
            if isinstance(value, str) and value.strip():
                index[value.strip()] = row
    return index


def _built_name(study_id: str, experiment: str | None) -> str:
    """The parquet basename the build writes, which is NOT the recipe filename.

    `pipeline.build` names its output from `study_id` plus `experiment`, so
    `recipes/8ctbk.yaml` (experiment: desirability) lands at
    `8ctbk_desirability.parquet` and `recipes/py9q3_vignette1.yaml` at
    `py9q3_vignette1.parquet` (until 26 Nov 2026 py9q3_vignette1_married_mother). Keying on the recipe filename
    looked right for 31 of 35 recipes and silently reported the other four as
    unbuilt — which is exactly the failure this whole file exists to avoid, so
    it is derived the same way the build derives it rather than guessed from
    the path.
    """
    return f"{study_id}_{experiment}" if experiment else study_id


def _counts(study_id: str, experiment: str | None) -> tuple[int | None, int | None]:
    """Rows and distinct participants, or (None, None) if not built on this machine.

    `data/processed/` is gitignored, so a fresh clone has no parquet at all. The
    doc still generates — with the counts blank and a note saying so — rather
    than failing, because a doc that only builds on one laptop is not a doc.
    Row count comes from the parquet footer (no decompression); the participant
    count needs one column read.
    """
    path = PROCESSED / f"{_built_name(study_id, experiment)}.parquet"
    if not path.exists():
        return None, None
    rows = pq.ParquetFile(path).metadata.num_rows
    people = int(pd.read_parquet(path, columns=["participant_id"]).participant_id.nunique())
    return rows, people


def collect() -> list[Experiment]:
    manifest = json.loads(MANIFEST.read_text())
    entries: dict[str, dict] = manifest["experiments"]
    provenance = json.loads(PROVENANCE.read_text())
    tess = _tess_index()

    out: list[Experiment] = []
    for path in sorted(RECIPES.glob("*.yaml")):
        recipe = path.stem
        head = _recipe_head(path)
        study_id = head.get("study_id", recipe)
        source = head.get("source", "?")

        entry = entries.get(recipe, {})
        tess_row = tess.get(study_id)

        if entry:
            category = entry["category"]
        elif tess_row is not None:
            category = str(tess_row["category"])
        else:
            category = "UNCLASSIFIED"

        if source == "dataverse":
            doi = provenance.get(study_id, {}).get("doi")
            if not doi:
                # DEL spans ten deposits under ONE study_id (so a person keeps one
                # id across them), so the provenance file, keyed by study, cannot
                # hold a DOI per recipe. Each DEL recipe names its own deposit's
                # DOI in its licence line, read from the Dataverse API.
                m = re.search(r"doi:(10\.\d+/[^\s),;]+)", head.get("licence") or "")
                doi = m.group(1) if m else None
            reference = f"doi:{doi}" if doi else None
        elif source == "innovation_panel":
            reference = "UKDS SN 6849"
        elif source == "ukds":
            reference = f"doi:10.5255/UKDA-SN-{study_id.removeprefix('ukds_')}"
        elif source in ("reshare", "ukds_reshare"):
            reference = f"doi:10.5255/UKDA-SN-{study_id.removeprefix('reshare_')}"
        elif source == "zenodo":
            reference = f"doi:10.5281/zenodo.{study_id.removeprefix('zenodo')}"
        elif source == "figshare":
            # Figshare DOIs carry each institution's own prefix (Manchester's is
            # 10.48420), so read the DOI the recipe's licence line records.
            m = re.search(r"doi:(10\.\d+/[^\s),;]+)", head.get("licence") or "")
            reference = f"doi:{m.group(1)}" if m else None
        elif source == "ora":
            m = re.search(r"(10\.5287/ora-[\w-]+)", head.get("licence") or "")
            reference = f"doi:{m.group(1)}" if m else None
        elif source == "osf":
            # Big-team projects are filed under a readable study id; their OSF node is here.
            node = OSF_NODE.get(study_id, study_id.removeprefix("osf_"))
            reference = f"osf.io/{node}"
        elif source == "researchbox":
            reference = f"researchbox.org/{study_id.removeprefix('researchbox')}"
        elif source == "econometrica":
            m = re.search(r"doi:(10\.3982/[^\s),;]+)", head.get("licence") or "")
            reference = f"doi:{m.group(1)}" if m else None
        elif source == "liverpool":
            m = re.search(r"doi:(10\.17638/[^\s),;]+)", head.get("licence") or "")
            reference = f"doi:{m.group(1)}" if m else None
        elif source == "leeds":
            m = re.search(r"doi:(10\.5518/[^\s),;]+)", head.get("licence") or "")
            reference = f"doi:{m.group(1)}" if m else None
        elif tess_row is not None and isinstance(tess_row.get("osf_code"), str):
            reference = f"osf.io/{tess_row['osf_code']}"
        else:
            reference = None

        rows, people = _counts(study_id, head.get("experiment"))
        out.append(
            Experiment(
                recipe=recipe,
                study_id=study_id,
                source=source,
                title=head.get("title") or (str(tess_row["title"]) if tess_row is not None else ""),
                # The recipe's licence field is prose for the UK deposits (it records
                # where the licence was read from), so only the leading identifier is
                # kept here. The authority remains the recipe and the provenance file.
                licence=(head.get("licence") or "").split(",")[0].strip() or None,
                reference=reference,
                category=category,
                design=entry.get("design"),
                description=entry.get("description"),
                verified_against=entry.get("verified_against"),
                rows=rows,
                participants=people,
            )
        )
    return out


def _num(value: int | None) -> str:
    return f"{value:,}" if value is not None else "—"


def render(experiments: list[Experiment]) -> str:
    uk = [e for e in experiments if e.is_uk]
    ukds = [e for e in experiments if e.is_ukds]
    # Selected by its own source, not as "everything else": the first UKDS
    # builds were filed here as TESS (OSF) because this used to read
    # `not e.is_uk`. A source this does not know now stops the render.
    tess = [e for e in experiments if e.source == "tess"]
    # Zenodo deposits state their own licence on the record (CC BY 4.0 for the
    # first), recorded in each recipe's `licence`; shown as stated, not judged here.
    # Figshare deposits likewise (figshare_32935409 the first), so they share the layer.
    # An OSF node outside TESS joins them when its record states an open licence
    # (osf_ct8ae: made public under CC BY 4.0 by its authors on 17 Nov 2026).
    # ResearchBox states CC BY 4.0 for everything it hosts, so it joins this layer.
    zenodo = [
        e
        for e in experiments
        if e.source in ("zenodo", "figshare", "researchbox", "reshare", "ora", "liverpool", "leeds")
        or _open_osf(e)
    ]
    # OSF nodes that state no licence are used on an approval their recipe records,
    # and none is redistributable, so they are kept apart.
    osf = [
        e
        for e in experiments
        if (e.source == "osf" and not _open_osf(e)) or e.source == "econometrica"
    ]
    unknown = sorted({e.source for e in experiments} - set(SOURCE_LABEL))
    if unknown:
        raise ValueError(f"no layer for source(s) {unknown}; add them to SOURCE_LABEL and render()")
    built = [e for e in experiments if e.rows is not None]
    # Every UK Dataverse deposit was CC0 until POMIFD (null licence, usable
    # only under the use_basis recorded in uk_dataverse_provenance.json, never
    # redistributable) -- precisely the mistake this module's own docstring
    # already warns about ("found claiming '(all CC0)' three days after an
    # audit established that one of its deposits is not"), so the UK layer is
    # partitioned by each experiment's OWN `publishable` rather than assumed
    # uniform. Recompute this split whenever a new UK deposit lands.
    uk_open = [e for e in uk if e.publishable]
    uk_restricted = [e for e in uk if not e.publishable]
    tess_rows = sum(e.rows or 0 for e in tess)
    uk_open_rows = sum(e.rows or 0 for e in uk_open)
    uk_restricted_rows = sum(e.rows or 0 for e in uk_restricted)
    ukds_rows = sum(e.rows or 0 for e in ukds)
    zenodo_rows = sum(e.rows or 0 for e in zenodo)
    osf_rows = sum(e.rows or 0 for e in osf)

    study_of: dict[str, str] = json.loads(STUDY_OF.read_text())

    def studies(group: list[Experiment]) -> int:
        return len({study_of[e.recipe] for e in group})

    lines: list[str] = []
    add = lines.append

    add("# Experiments built")
    add("")
    add(
        "**This file is generated.** Run `uv run python scripts/experiments_table.py --write` "
        "after adding a recipe; `--check` fails if it is stale. Do not edit it by hand — "
        "see the module docstring for why."
    )
    add("")
    restricted_note = (
        f", {len(uk_restricted)} UK licence-restricted (usable for research under each one's "
        "own recorded basis, **not** redistributable)"
        if uk_restricted
        else ""
    )
    add(
        f"**{studies(experiments)} studies ({len(experiments)} experiments).** A study is the "
        "unit the seen/unseen split holds out whole, and SocSci210's unit (its 210 are "
        "studies): a TESS or Dataverse deposit, one DEL survey, or one Innovation Panel "
        "experiment number across its waves. An experiment is one randomised design within a "
        "study, one recipe here. By experiment: "
        f"{len(uk_open)} UK (CC0, redistributable){restricted_note}, {len(ukds)} UK Data Service "
        "(End User Licence, **not** redistributable, never sent to any external service)"
        + (
            f", {len(zenodo)} Zenodo, Figshare, ResearchBox or openly licensed OSF (each under its record's own licence)"
            if zenodo
            else ""
        )
        + (
            f", {len(osf)} OSF or journal supplement (no licence stated, used on an approval its recipe records, "
            "**not** redistributable)"
            if osf
            else ""
        )
        + f" and {len(tess)} US transfer "
        f"layer (TESS, no licence stated — usable for research, **not** redistributable)."
    )
    add("")
    if len(built) < len(experiments):
        add(
            f"> Counts below are blank for {len(experiments) - len(built)} experiment(s) not "
            f"built on this machine. `data/processed/` is gitignored, so a fresh clone shows "
            f"no counts until `mmds build` has run."
        )
        add("")

    add("| Layer | Studies | Experiments | Rows | Redistributable |")
    add("|---|---|---|---|---|")
    add(
        f"| UK — Harvard Dataverse (CC0) | {studies(uk_open)} | {len(uk_open)} | "
        f"{uk_open_rows:,} | **yes, CC0 1.0** |"
    )
    if uk_restricted:
        add(
            f"| UK — Harvard Dataverse (licence-restricted) | {studies(uk_restricted)} | "
            f"{len(uk_restricted)} | "
            f"{uk_restricted_rows:,} | **no** — see each experiment's own licence note |"
        )
    if ukds:
        add(
            f"| UK — UK Data Service (End User Licence) | {studies(ukds)} | {len(ukds)} | "
            f"{ukds_rows:,} | "
            "**no** — UKDS End User Licence |"
        )
    if zenodo:
        add(
            f"| Zenodo, Figshare, ResearchBox and open OSF | {studies(zenodo)} | {len(zenodo)} | {zenodo_rows:,} | "
            "per record — see each experiment's licence |"
        )
    if osf:
        add(
            f"| OSF and journal supplements (no licence stated) | {studies(osf)} | {len(osf)} | {osf_rows:,} | "
            "**no** — no licence stated |"
        )
    add(
        f"| US transfer — TESS | {studies(tess)} | {len(tess)} | {tess_rows:,} | "
        "**no** — no licence stated |"
    )
    add(
        f"| **Total** | **{studies(experiments)}** | **{len(experiments)}** | "
        f"**{uk_open_rows + uk_restricted_rows + ukds_rows + zenodo_rows + osf_rows + tess_rows:,}** | |"
    )
    add("")
    add("---")
    add("")

    # An at-a-glance index, because the per-experiment entries below are long and
    # the question people actually arrive with is "what have we got and what is it
    # called". rich asked for this list four separate times in one session before
    # anyone noticed the doc did not answer it plainly, which is a better argument
    # for putting it at the top than any reasoning about structure.
    add("## All experiments, at a glance")
    add("")
    add("| ID | Title | Source | Reference | Rows |")
    add("|---|---|---|---|---|")
    for e in sorted(experiments, key=lambda x: (x.source == "tess", -(x.rows or 0))):
        title = e.title if len(e.title) <= 70 else e.title[:67] + "…"
        # The source is where the data came FROM, which is also what decides
        # whether it may be redistributed — so it earns a column rather than the
        # parenthetical "(US)" it carried before, which told a reader the country
        # and left them to infer the archive and the licence from it.
        where = SOURCE_LABEL[e.source]
        flag = (
            ""
            if e.publishable
            or e.source in ("zenodo", "figshare", "liverpool", "leeds", "researchbox", "reshare")
            or _open_osf(e)
            else " ⚠"
        )
        add(f"| `{e.recipe}`{flag} | {title} | {where} | `{e.reference or '—'}` | {_num(e.rows)} |")
    add("")
    add(
        "⚠ = usable for research but **not** redistributable. The Harvard Dataverse rows "
        "without the mark are CC0 and may be published; the TESS layer is unmarked only "
        "because none of it is redistributable, as the table above says. Zenodo, Figshare and ResearchBox rows are "
        "unmarked because each carries its own record's licence, shown in its entry."
    )
    add("")
    add("---")
    add("")

    add("## UK layer — Harvard Dataverse, CC0 1.0")
    add("")
    add(
        "The publishable corpus. Every one of these reproduces a number its own authors "
        "printed — a published table, or their own estimator run over the raw deposit — "
        "rather than a number we computed and then agreed with."
    )
    add("")
    for e in sorted(uk_open, key=lambda x: -(x.rows or 0)):
        add(f"### `{e.recipe}`")
        add("")
        add(f"**{e.title}**")
        add("")
        if e.description:
            add(e.description)
            add("")
        add(f"- **Source** — {SOURCE_LABEL.get(e.source, e.source)}, `{e.reference or '—'}`")
        add(f"- **Type** — {e.design or '—'}")
        add(f"- **Category** — {e.category}")
        add(f"- **Rows** — {_num(e.rows)} from {_num(e.participants)} respondents")
        add(f"- **Licence** — {e.licence or '—'}")
        if e.verified_against:
            add(f"- **Verified against** — {e.verified_against}")
        add("")

    add("---")
    add("")

    if uk_restricted:
        add("## UK layer — Harvard Dataverse, licence-restricted")
        add("")
        add(
            "**None of this is redistributable.** Each experiment here carries its own short "
            "licence note; the full basis it is used on is recorded in "
            "`data/catalog/uk_dataverse_provenance.json`'s `use_basis` for that study. Usable "
            "for research under that basis only — never published, shared, or sent to any "
            "external service."
        )
        add("")
        for e in sorted(uk_restricted, key=lambda x: -(x.rows or 0)):
            add(f"### `{e.recipe}`")
            add("")
            add(f"**{e.title}**")
            add("")
            if e.description:
                add(e.description)
                add("")
            add(f"- **Source** — {SOURCE_LABEL.get(e.source, e.source)}, `{e.reference or '—'}`")
            add(f"- **Type** — {e.design or '—'}")
            add(f"- **Category** — {e.category}")
            add(f"- **Rows** — {_num(e.rows)} from {_num(e.participants)} respondents")
            add(
                f"- **Licence** — {e.licence or '—'} "
                "(see `uk_dataverse_provenance.json`'s `use_basis` for the full basis)"
            )
            if e.verified_against:
                add(f"- **Verified against** — {e.verified_against}")
            add("")

        add("---")
        add("")

    if ukds:
        add("## UK layer — UK Data Service, End User Licence")
        add("")
        add(
            "**None of this is redistributable, and none of it may leave the machine.** The "
            "UKDS End User Licence covers the documentation as well as the microdata; "
            '`jev.py` refuses `source="ukds"` outright. Usable for research here only.'
        )
        add("")
        for e in sorted(ukds, key=lambda x: x.recipe):
            add(f"### `{e.recipe}`")
            add("")
            add(f"**{e.title}**")
            add("")
            if e.description:
                add(e.description)
                add("")
            add(f"- **Source** — {SOURCE_LABEL[e.source]}, `{e.reference or '—'}`")
            add(f"- **Type** — {e.design or '—'}")
            add(f"- **Category** — {e.category}")
            add(f"- **Rows** — {_num(e.rows)} from {_num(e.participants)} respondents")
            # The recipe's licence is several sentences of prose; slicing it at a
            # comma or a line end leaves half a sentence in a bullet.
            add("- **Licence** — UK Data Service End User Licence; full terms in the recipe")
            if e.verified_against:
                add(f"- **Verified against** — {e.verified_against}")
            add("")

        add("---")
        add("")

    if zenodo:
        add("## Zenodo, Figshare, ResearchBox and open OSF")
        add("")
        add(
            "Deposits on Zenodo, Figshare, ResearchBox and OSF, each under the open licence its record states; the recipe's "
            "`licence` field says where and when it was read."
        )
        add("")
        for e in sorted(zenodo, key=lambda x: -(x.rows or 0)):
            add(f"### `{e.recipe}`")
            add("")
            add(f"**{e.title}**")
            add("")
            if e.description:
                add(e.description)
                add("")
            add(f"- **Source** — {SOURCE_LABEL[e.source]}, `{e.reference or '—'}`")
            add(f"- **Type** — {e.design or '—'}")
            add(f"- **Category** — {e.category}")
            add(f"- **Rows** — {_num(e.rows)} from {_num(e.participants)} respondents")
            add(f"- **Licence** — {e.licence or '—'}")
            if e.verified_against:
                add(f"- **Verified against** — {e.verified_against}")
            add("")

        add("---")
        add("")

    if osf:
        add("## OSF — no licence stated")
        add("")
        add(
            "**None of this is redistributable.** OSF nodes outside the TESS catalogue that "
            "state no licence, each used on an approval its recipe's `licence` field records "
            "(who approved it, when, and whether the authors were contacted)."
        )
        add("")
        for e in sorted(osf, key=lambda x: -(x.rows or 0)):
            add(f"### `{e.recipe}`")
            add("")
            add(f"**{e.title}**")
            add("")
            if e.description:
                add(e.description)
                add("")
            add(f"- **Source** — {SOURCE_LABEL[e.source]}, `{e.reference or '—'}`")
            add(f"- **Type** — {e.design or '—'}")
            add(f"- **Category** — {e.category}")
            add(f"- **Rows** — {_num(e.rows)} from {_num(e.participants)} respondents")
            add("- **Licence** — none stated; used on the approval the recipe records")
            if e.verified_against:
                add(f"- **Verified against** — {e.verified_against}")
            add("")

        add("---")
        add("")

    add("## US transfer layer — TESS, no licence stated")
    add("")
    add(
        "Fielded in the United States on topics judged universal enough to transfer. "
        "**None of this is redistributable**: all 202 deposits in the TESS catalogue were "
        "checked individually against the OSF API and 196 state no licence, 6 are "
        "unreachable. Usable for research here; not shippable, and not sent to any external "
        "service — `embed.py`'s licence gate refuses this text by name."
    )
    add("")
    add("| Experiment | Title | Category | Rows | Respondents | Reference |")
    add("|---|---|---|---|---|---|")
    for e in sorted(tess, key=lambda x: (x.category, x.recipe)):
        title = e.title if len(e.title) <= 70 else e.title[:67] + "…"
        add(
            f"| `{e.recipe}` | {title} | {e.category} | {_num(e.rows)} | "
            f"{_num(e.participants)} | {e.reference or '—'} |"
        )
    add("")

    add("---")
    add("")
    add("## By category")
    add("")
    add(
        "Categories are TESS's own six, reused verbatim so the two layers can be compared "
        "across one taxonomy, plus two political categories added for the UK layer — which "
        "needed them because TESS's vocabulary has no political category at all. That "
        "absence is itself a finding about how different the two corpora are. The "
        "definitions and the judgement behind the political split are in "
        "`data/catalog/experiment_manifest.json`."
    )
    add("")
    add("| Category | UK | US (TESS) | Rows |")
    add("|---|---|---|---|")
    categories = sorted({e.category for e in experiments})
    for category in categories:
        members = [e for e in experiments if e.category == category]
        add(
            f"| {category} | {len([e for e in members if e.source != 'tess'])} | "
            f"{len([e for e in members if e.source == 'tess'])} | "
            f"{sum(e.rows or 0 for e in members):,} |"
        )
    add("")

    unclassified = [e for e in experiments if e.category == "UNCLASSIFIED"]
    if unclassified:
        add(
            f"> **{len(unclassified)} experiment(s) have no category**: "
            f"{', '.join('`' + e.recipe + '`' for e in unclassified)}. "
            f"Add them to `data/catalog/experiment_manifest.json`."
        )
        add("")

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--write", action="store_true", help="write docs/EXPERIMENTS.md")
    group.add_argument("--check", action="store_true", help="fail if the file on disk is stale")
    args = parser.parse_args()

    rendered = render(collect())

    if args.write:
        OUT.write_text(rendered)
        print(f"wrote {OUT.relative_to(REPO)} ({len(rendered.splitlines())} lines)")
        return 0

    if not OUT.exists():
        print(f"{OUT.relative_to(REPO)} does not exist; run --write", file=sys.stderr)
        return 1
    current = OUT.read_text()
    if current == rendered:
        print(f"{OUT.relative_to(REPO)} is up to date")
        return 0
    diff = difflib.unified_diff(
        current.splitlines(keepends=True),
        rendered.splitlines(keepends=True),
        fromfile="on disk",
        tofile="regenerated",
    )
    sys.stderr.writelines(diff)
    print(f"\n{OUT.relative_to(REPO)} is STALE — run --write", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
