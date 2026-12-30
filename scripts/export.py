"""Write a versioned train/eval export for the training project.

    uv run python scripts/export.py v2 studies
    uv run python scripts/export.py v2 studies                  # for the private HF repo / RunPod
    uv run python scripts/export.py v2 studies --fraction 0.1   # small test export

UKDS granted permission (Oct 2026, docs/ukds_permission_granted.md) for Innovation
Panel rows on rich's private Hugging Face repo and RunPod, so exports include them by
default. --without-ukds is only for a destination that permission does not cover.

Writes data/processed/exports/<version>/<split>/ (gitignored: respondent rows):

    train.parquet    rows of the seen studies
    eval.parquet     rows of the unseen studies
    eval_small.parquet  a share of each eval study's participants, all their rows (seed 3407;
                        shares per study in data/catalog/eval_small_shares.json)
    eval_cap50.parquet  at most about 50 rows per group the eval scores, every group kept
                        (seed 3407; groups from micromotives-training's metrics.groups)
    manifest.json    what went in: counts, file hashes, the split file's hash, git commit

Only the unseen-studies split (data/catalog/splits/studies_mapping.json) for now; rich,
12 Oct 2026. Exports v1 were written before the rename (29 Oct 2026) and keep their
folder name, `participant`. Excluded studies are in neither file. A version is never
overwritten: a changed row or split makes a new version, so "trained on export vN"
always names the same rows.

`--without-socsci210-eval` scores only the non-SocSci210 held-out studies: SocSci210's 40
held-out studies leave eval.parquet (and are never in train). For a run trained on the UK
dataset, where comparing with Kolluri et al. does not apply (before v20 the folder
suffix was `_ukeval`; from v20 the folder is `core_<pct>pct`, see main)
(rich, 26 Nov 2026).

`--fraction F` keeps a fraction F of each training study's respondents, with all of
their rows, drawn with a fixed seed, into its own folder (`..._10pct`). eval.parquet
is always complete. This follows SocSci210 (Kolluri et al., §5.5), which sampled 10% of
respondents in training only and scored held-out studies in full: sampling eval rows
leaves most (condition, outcome) pairs with one or two responses, too few to compare
distributions (micromotives-training LEDGER 5, 29 Oct 2026). Every study stays on the
side the split puts it, so the held-out property is unchanged.

Every row carries `options` (micromotives-training, 18 Dec 2026): for a nominal_choice or
binary_unordered outcome, the option labels in code order, so options[response_num -
scale_min] is the answer's label; empty for every other outcome. `options_report` stops the
export if an unordered row lacks them, a list is not n_options long, or an outcome offers
different label sets in different rows without data/catalog/option_sets_vary.json saying
the design varies them, and the manifest's `options` lists per study the outcomes carrying
them and those whose order differs between rows.

`--quotes RUN_DIR [RUN_DIR ...]` joins synthetic quotes (docs/QUOTES_SPEC.md) onto
TRAIN rows only, from the quote tables those runs wrote (oldest first; a later passed
quote wins). A quote is joined only where its input hash still matches the row, so a
row changed upstream gets no stale quote. eval.parquet never carries quotes: one
written from the real response would leak it. Folder suffix `_quotes`; the manifest
records each run's models, prompts and settings, and how many rows got a quote.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_splits
from micromotives_datasets import quotes as q

ROOT = make_splits.ROOT
SPLITS = make_splits.OUT
# Under data/processed/: UKDS rows are written nowhere else (CLAUDE.md, Data handling).
EXPORTS = ROOT / "data" / "processed" / "exports"


def side_of(study: pd.Series, mapping: dict[str, list[str]]) -> pd.Series:
    """'train' for a seen study, 'eval' for an unseen one, None for neither (excluded)."""
    side = dict.fromkeys(mapping["seen"], "train") | dict.fromkeys(mapping["unseen"], "eval")
    return study.map(side)


CATALOG = ROOT / "data" / "catalog"


DOMAINS_FILE = CATALOG / "experiment_domains.json"


def experiment_labels(recipes: pd.Series, domains_file: Path = DOMAINS_FILE) -> pd.DataFrame:
    """Each row's experiment `area` (social / consumer / pricing), design `kind` (version,
    story, choice, ...) and topic `domain`, from data/catalog/experiment_{areas,kinds,domains}
    .json (rich, 16 and 17 Dec 2026: the confidence model needs them on every train and eval
    row). Exits if any recipe lacks one, or has a domain outside the file's own list."""
    areas = json.loads((CATALOG / "experiment_areas.json").read_text())["areas"]
    kinds = json.loads((CATALOG / "experiment_kinds.json").read_text())["kinds"]
    dom = json.loads(domains_file.read_text())
    domains = dom["experiments"]
    out = pd.DataFrame(
        {
            "area": recipes.map(lambda r: areas.get(f"text:{r}", {}).get("area")),
            "kind": recipes.map(lambda r: kinds.get(f"text:{r}", {}).get("kind")),
            "domain": recipes.map(lambda r: domains.get(f"text:{r}", {}).get("domain")),
        },
        index=recipes.index,
    )
    if missing := sorted(set(recipes[out.isna().any(axis=1)])):
        sys.exit(f"no area, kind or domain recorded for: {missing}")
    if outside := sorted(set(out["domain"]) - set(dom["domains"])):
        sys.exit(f"domain outside the list in {domains_file.name}: {outside}")
    return out


def label_counts(frame: pd.DataFrame, label: str) -> dict:
    """Studies and rows per value of an experiment label (domain, population), for the
    manifest; checks each recipe has exactly one value."""
    per_recipe = frame.groupby("recipe")[label].nunique()
    if (per_recipe != 1).any():
        sys.exit(f"recipes with more than one {label}: {sorted(per_recipe[per_recipe != 1].index)}")
    g = frame.groupby(label)
    return {
        d: {"studies": int(g.get_group(d)["study"].nunique()), "rows": len(g.get_group(d))}
        for d in sorted(g.groups)
    }


def domain_counts(frame: pd.DataFrame) -> dict:
    """Studies and rows per domain; checks each recipe has one domain."""
    return label_counts(frame, "domain")


POPULATIONS_FILE = CATALOG / "experiment_populations.json"
UNKNOWN_POPULATION = "Unknown"


def experiment_populations(
    recipes: pd.Series, populations_file: Path = POPULATIONS_FILE
) -> pd.Series:
    """Each row's `population` (UK, US or General: where the experiment's respondents lived,
    read from the source; rich, 18 Dec 2026), from data/catalog/experiment_populations.json.
    A recipe the file records as unknown (its sources were read and do not name a country)
    exports as "Unknown": that is a finding, and it is reported, not guessed (rich, 18 Dec
    2026, so the core export is not blocked by 51 ResearchBox experiments). Exits if a
    recipe is absent from the file or has a value outside the file's own list."""
    pop = json.loads(populations_file.read_text())
    exps = pop["experiments"]
    if absent := sorted({r for r in recipes if f"text:{r}" not in exps}):
        sys.exit(f"no population recorded for: {absent}")
    out = recipes.map(lambda r: exps[f"text:{r}"].get("population") or UNKNOWN_POPULATION)
    if outside := sorted(set(out) - set(pop["populations"]) - {UNKNOWN_POPULATION}):
        sys.exit(f"population outside the list in {populations_file.name}: {outside}")
    return out.rename("population")


def all_rows() -> pd.DataFrame:
    """Every built row, with the study the split uses, its experiment's area, kind and domain, in a
    fixed order."""
    make_splits.corpus_lock()
    study_of = json.loads((SPLITS / "study_of_recipe.json").read_text())
    recipe_of = {}
    for path in make_splits.RECIPES.glob("*.yaml"):
        h = make_splits.recipe_header(path)
        recipe_of[(h["study_id"], h.get("experiment") or None)] = path.stem
    frames = []
    for pq in sorted(make_splits.PROCESSED.glob("*.parquet")):
        df = pd.read_parquet(pq)
        # factors is a per-experiment dict; as JSON text every file shares one schema.
        df["factors"] = df["factors"].map(lambda f: json.dumps(f, sort_keys=True))
        # A parquet built before 18 Dec 2026 and holding no unordered outcome has no
        # options column; its rows carry none, which is what they should carry.
        if "options" not in df:
            df["options"] = None
        df["options"] = df["options"].map(lambda o: None if o is None else [str(x) for x in o])
        exp = df["experiment"].where(df["experiment"].notna() & (df["experiment"] != ""), None)
        df["recipe"] = [recipe_of[(s, e)] for s, e in zip(df["study_id"], exp, strict=True)]
        df["study"] = df["recipe"].map(study_of)
        frames.append(df)
    rows = pd.concat(frames, ignore_index=True)
    rows = rows.join(experiment_labels(rows["recipe"]))
    return rows.sort_values(["study", "recipe", *make_splits.ROW_ORDER], kind="stable")


SAMPLE_SEED = 3407
EVAL_SMALL_SHARES = ROOT / "data" / "catalog" / "eval_small_shares.json"


def eval_small_sample(
    held: pd.DataFrame, dataset: str, path: Path = EVAL_SMALL_SHARES
) -> pd.DataFrame:
    """eval_small.parquet: per eval study, a share of its participants with all their rows in
    that study (sample_respondents, seed 3407). Shares per study for a dataset listed in the
    shares file (training's request, 9 Dec 2026), else its `default`. For a listed dataset, a
    study with no share stops the export, unless it is `never_scored` (then it is left out)."""
    spec = json.loads(path.read_text())
    entry = spec.get(dataset)
    if entry is None:
        return sample_respondents(held, spec["default"])
    shares, never = entry["shares"], set(entry.get("never_scored", []))
    studies = set(held["study"])
    if missing := sorted(studies - set(shares) - never):
        sys.exit(f"eval studies with no eval_small share: {missing}")
    if extra := sorted(set(shares) - studies):
        sys.exit(f"eval_small shares for studies not in eval: {extra}")
    parts = [sample_respondents(held[held["study"] == s], share) for s, share in shares.items()]
    return held.loc[held.index.isin(pd.Index([]).append([p.index for p in parts]))]


TRAINING_SRC = ROOT.parent / "micromotives-training" / "src"
EVAL_CAP = 50


def training_modules(src: Path = TRAINING_SRC) -> tuple[Any, Any]:
    """micromotives-training's own `metrics` and `outcomes`, imported from the sibling repo.

    eval_cap50 must keep exactly the groups training's eval scores, so it uses training's
    code for them rather than a second version here (CLAUDE.md: two resolvers answering the
    same question must agree). Both modules need only pandas and numpy."""
    if not training_available(src):
        sys.exit(f"eval_cap50 needs micromotives-training's grouping code under {src}")
    if str(src) not in sys.path:
        sys.path.insert(0, str(src))
    # Training arranged its code by model on 29 Dec 2026 (dbb9558): metrics.py became the
    # package behaviour/metrics, outcomes.py moved to behaviour/. The names used are the same.
    from micromotives_training.behaviour import metrics, outcomes

    return metrics, outcomes


def training_available(src: Path = TRAINING_SRC) -> bool:
    """Whether training's grouping code (behaviour/metrics/grouping.py) is under `src`."""
    return (src / "micromotives_training" / "behaviour" / "metrics" / "grouping.py").exists()


def eval_cap_sample(
    held: pd.DataFrame, metrics: Any, outcomes: Any, cap: int = EVAL_CAP, seed: int = SAMPLE_SEED
) -> tuple[pd.DataFrame, dict]:
    """eval_cap50.parquet: at most about `cap` rows per scored group, every group kept
    (micromotives-training's request, 22 Dec 2026; docs/EVAL_CAPPED_REQUEST.md there).

    Only rows training's eval scores: not a LEFT_OUT_OF_EVAL study, not an excluded outcome
    type, no picture in the condition. Groups come from training's `metrics.groups` in both
    groupings (the eval's, always_levels=False, and the distortion metrics',
    always_levels=True); a group counts when it has MIN_GROUP rows. Rows are taken in a fixed
    random order and each is kept while ANY of its groups has fewer than `cap`, so a row
    counts towards every group it sits in. Stops the export unless every group keeps at least
    min(its rows, cap) and every scored study and source survives. `held` must be the frame
    as read back from eval.parquet, the form training reads."""
    images = held["condition_images"].map(lambda v: v is not None and len(v) > 0)
    scored = (
        ~held["study"].isin(list(metrics.LEFT_OUT_OF_EVAL))
        & (outcomes.excluded(held) == "")
        & ~images
    )
    rows = held[scored].reset_index(drop=False)
    member: list[pd.DataFrame] = []
    sizes: dict[int, int] = {}
    for i, always in enumerate((False, True)):
        g = metrics.groups(rows, min_group=metrics.MIN_GROUP, always_levels=always)
        size = g.groupby("group")["row"].transform("size")
        g = g[size >= metrics.MIN_GROUP]
        gid = g["group"].astype("int64") + i * 10**9
        member.append(pd.DataFrame({"row": g["row"].to_numpy(), "gid": gid.to_numpy()}))
        sizes |= gid.value_counts().to_dict()
    membership = pd.concat(member, ignore_index=True)
    of_row = membership.groupby("row")["gid"].apply(list).to_dict()
    counts: dict[int, int] = dict.fromkeys(sizes, 0)
    keep: list[int] = []
    for r in np.random.default_rng(seed).permutation(len(rows)):
        groups_of = of_row.get(int(r))
        if groups_of and any(counts[g] < cap for g in groups_of):
            keep.append(int(r))
            for g in groups_of:
                counts[g] += 1
    if short := [g for g, n in sizes.items() if counts[g] < min(n, cap)]:
        sys.exit(f"eval_cap50: {len(short)} groups kept fewer than min(rows, {cap})")
    in_groups = rows.loc[sorted(of_row)]
    capped = held.loc[sorted(rows.loc[keep, "index"])]
    for col in ("study", "source"):
        if lost := sorted(set(in_groups[col]) - set(capped[col])):
            sys.exit(f"eval_cap50 lost {col}: {lost}")
    return capped, {
        "cap": cap,
        "sample_seed": seed,
        "groups": len(sizes),
        "rows_in_scored_groups": len(in_groups),
        "built_from": "eval.parquet",
    }


def _git_commit_of(repo: Path) -> str | None:
    try:
        out = subprocess.run(
            ["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True
        )
    except OSError:
        return None
    return out.stdout.strip() or None


def sample_respondents(frame: pd.DataFrame, fraction: float) -> pd.DataFrame:
    """A fraction of each study's respondents with ALL their rows, fixed seed, original order.

    Per study, so every study keeps its share; at least one respondent per study, so a
    small study is not silently dropped. Whole respondents, so each one sampled still
    answers every outcome they answered.
    """
    if not 0 < fraction <= 1:
        raise ValueError(f"fraction must be in (0, 1], got {fraction}")
    keep = []
    for _, rows in frame.groupby("study", sort=True):
        people = pd.Series(sorted(rows["participant_id"].unique()))
        n = max(1, round(len(people) * fraction))
        chosen = set(people.sample(n=n, random_state=SAMPLE_SEED))
        keep.append(rows.index[rows["participant_id"].isin(chosen)])
    return frame.loc[frame.index.isin(pd.Index([]).append(keep))]


def no_synthetic_quotes(held: pd.DataFrame) -> None:
    """Stop the export if any eval row carries a synthetic quote: one written from the
    real response would leak it. A real quote from the source is not a leak."""
    if held["synthetic_quote"].astype(bool).any():
        sys.exit("eval rows carry synthetic quotes: a quote written from the response leaks it")


def add_quotes(train: pd.DataFrame, runs: list[Path]) -> tuple[pd.DataFrame, dict]:
    """Train rows with quotes joined from the runs' tables, and what the manifest records."""
    table = q.merge_tables(pd.read_parquet(run / "quotes.parquet") for run in runs)
    joined, counts = q.join_quotes(train, table)
    has = joined["synthetic_quote"]
    return joined, {
        "runs": [
            json.loads((run / "run.json").read_text())
            | {"quotes_sha256": _sha256(run / "quotes.parquet")}
            for run in runs
        ],
        "train_rows": counts.rows,
        "with_quote": counts.with_quote,
        "stale_not_joined": counts.stale,
        "without_quote": counts.without_quote,
        "with_quote_by_source": joined.loc[has, "source"].value_counts().sort_index().to_dict(),
    }


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _git_commit() -> str:
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True)
    dirty = subprocess.run(
        ["git", "status", "--porcelain", "--", "data/catalog", "recipes"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    return head.stdout.strip() + ("-dirty" if dirty.stdout.strip() else "")


def without_sources(rows: pd.DataFrame, sources: set[str]) -> pd.DataFrame:
    """Rows from every source except those named; a source left out is left out whole."""
    return rows[~rows["source"].isin(sources)]


# micromotives-training reads one in-range whole number per row (its `prepare` stops on
# anything else). A `decimal_amount` outcome (CONVENTIONS, "Outcome types"; a price or
# amount with pence) legitimately holds answers such as 2.5, so it cannot go to training
# as it is. Rounding is forbidden ("never rounded") and dropping only the fractional rows
# would leave out exactly the people who answered with pence, so each such OUTCOME is
# left out whole and listed in the manifest. The rows stay built in data/processed.
# Found by training on v21 (docs/BUG_V21_RESPONSES_NOT_WHOLE_NUMBERS.md, 30 Dec 2026).
WHOLE_NUMBER = r"-?\d+"


def without_decimal_amounts(rows: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Rows of every outcome except `decimal_amount` ones, and what was left out, per
    recipe: the outcomes (task_num), their rows, and how many held a fractional answer."""
    drop = rows["outcome_type"] == "decimal_amount"
    left = rows[drop]
    fractional = ~left["response"].astype(str).str.fullmatch(WHOLE_NUMBER)
    by_recipe = {
        str(recipe): {
            "outcomes": sorted(int(t) for t in g["task_num"].unique()),
            "rows": len(g),
            "fractional_answers": int(fractional[g.index].sum()),
        }
        for recipe, g in left.groupby("recipe", sort=True)
    }
    return rows[~drop], {"rows": int(drop.sum()), "by_recipe": by_recipe}


def whole_numbers_only(frame: pd.DataFrame, name: str) -> None:
    """Stop the export if any response is not a whole number (the text, and the number)."""
    text_ok = frame["response"].astype(str).str.fullmatch(WHOLE_NUMBER)
    num = pd.to_numeric(frame["response_num"], errors="coerce")
    bad = ~text_ok | num.isna() | (num % 1 != 0)
    if bad.any():
        counts = frame.loc[bad, "recipe"].value_counts().sort_index().to_dict()
        sys.exit(f"{name}: {int(bad.sum())} responses are not whole numbers: {counts}")


SOCSCI210_EVAL_SET = ROOT / "data" / "catalog" / "base_set.json"


def socsci210_eval_studies() -> set[str]:
    """SocSci210's 40 held-out studies: the base set's Eval rows (our Eval set)."""
    rows = json.loads(SOCSCI210_EVAL_SET.read_text())["rows"]
    return {r["id"] for r in rows if r["set"] == "Eval"}


def socsci210_base_studies() -> set[str]:
    """Our rebuild of SocSci210's training studies: the base set's Base rows."""
    rows = json.loads(SOCSCI210_EVAL_SET.read_text())["rows"]
    return {r["id"] for r in rows if r["set"] == "Base"}


def only_studies(frame: pd.DataFrame, studies: set[str]) -> pd.DataFrame:
    """Rows of the named studies only."""
    return frame[frame["study"].isin(studies)]


def without_studies(held: pd.DataFrame, studies: set[str]) -> pd.DataFrame:
    """Held-out rows minus the named studies. Applied to EVAL only: the studies stay
    held out (never trained on), they are just not scored in this export."""
    return held[~held["study"].isin(studies)]


def has_persona(rows: pd.DataFrame) -> pd.Series:
    """True where a row says something about who answered: a non-blank persona_text.

    rich, 20 Nov 2026: a training row with no persona at all (a respondent who left
    every persona question blank, e.g. age outside 18-100 and no gender) teaches nothing
    about who answers, so exports leave it out and count it. The built rows keep it: the
    response is real, and the export decides what is fit to train or score on."""
    return rows["persona_text"].fillna("").str.strip() != ""


def background_everywhere_or_nowhere(rows: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Keep the `background` column only when every row has one; otherwise drop it.

    Ruled 24 Nov 2026 (rich): one line of who ran the survey, where and when, for every
    study or for none. A line on some rows and not others would let a model learn from
    its presence alone, so a partly filled corpus exports with no background at all.
    """
    if "background" not in rows:
        return rows, {"included": False, "recipes_with": 0, "recipes": rows["recipe"].nunique()}
    filled = rows["background"].fillna("").str.strip() != ""
    with_bg = rows.loc[filled, "recipe"].nunique()
    report = {"recipes_with": int(with_bg), "recipes": int(rows["recipe"].nunique())}
    if bool(filled.all()):
        return rows, {"included": True, **report}
    return rows.drop(columns="background"), {"included": False, **report}


MEMBERSHIP = make_splits.ROOT / "data" / "catalog" / "dataset_membership.json"


def only_dataset(rows: pd.DataFrame, dataset: str, path: Path = MEMBERSHIP) -> pd.DataFrame:
    """Rows of one dataset only, from data/catalog/dataset_membership.json (rich, 9 Dec 2026):
    `core` (UK and general) or `socsci210` (our US rebuild, never in a core export). A built
    recipe with no entry stops the export, so nothing joins a dataset by default."""
    members = json.loads(path.read_text())["recipes"]
    if unknown := sorted(set(rows["recipe"]) - set(members)):
        sys.exit(f"recipes with no dataset_membership.json entry: {unknown}")
    return rows[rows["recipe"].map(lambda r: members[r]["dataset"]) == dataset]


def check_sides(
    train: pd.DataFrame, held: pd.DataFrame, dataset: str, path: Path = MEMBERSHIP
) -> None:
    """Every exported recipe must belong to `dataset`, on the side membership gives it."""
    members = json.loads(path.read_text())["recipes"]
    for side, frame in (("train", train), ("eval", held)):
        for recipe in set(frame["recipe"]):
            m = members[recipe]
            if (m["dataset"], m["side"]) != (dataset, side):
                sys.exit(f"{recipe} in {side} but membership says {m['dataset']} {m['side']}")


OPTION_SETS_VARY = CATALOG / "option_sets_vary.json"


def options_report(rows: pd.DataFrame, vary_file: Path = OPTION_SETS_VARY) -> dict:
    """Check `options` on every row and say, per study, which outcomes carry them.

    micromotives-training's request of 18 Dec 2026: the eval compares choices between
    conditions by label, since a code can mean a different option in each condition.
    Exits unless (1) every nominal_choice and binary_unordered row has options and no
    other row does, (2) each list is n_options long, and (3) within one outcome
    (recipe, task_num) every row offers the same SET of labels, except outcomes that
    data/catalog/option_sets_vary.json lists as varying by design; and no outcome may
    spell one label two ways that differ only in typography. Reports, per study, the
    outcomes with options, those whose order differs between rows, and those whose
    label sets vary by design."""
    from micromotives_datasets.options import check_options, fold

    vary = {
        (name, int(t))
        for name, v in json.loads(vary_file.read_text())["recipes"].items()
        for t in v["tasks"]
    }
    cols = ["recipe", "task_num", "outcome_type", "n_options", "options"]
    tuples = (
        (r, int(t), k, None if pd.isna(n) else int(n), o)
        for r, t, k, n, o in rows[cols].itertuples(index=False, name=None)
    )
    rep = check_options(tuples)
    problems = []
    if rep.missing:
        problems.append(f"unordered rows with no options: {_keyed(rep.missing)}")
    if rep.unexpected:
        problems.append(f"options on rows that are not unordered: {_keyed(rep.unexpected)}")
    if rep.wrong_length:
        problems.append(f"options not n_options long: {_keyed(rep.wrong_length)}")
    if unlisted := {k: v for k, v in rep.label_sets.items() if k not in vary}:
        problems.append(
            f"outcomes offering different option sets, not in {vary_file.name}: {_keyed(unlisted)}"
        )
    labels = rows.loc[rows["options"].notna(), ["recipe", "task_num", "options"]]
    spellings: dict[tuple[str, int, str], set[str]] = {}
    for r, t, opts in labels.itertuples(index=False, name=None):
        for label in opts:
            spellings.setdefault((r, int(t), fold(label)), set()).add(label)
    if drift := sorted(f"{r}:{t}" for (r, t, _), v in spellings.items() if len(v) > 1):
        problems.append(f"outcomes spelling one option two ways: {sorted(set(drift))}")
    if problems:
        sys.exit("options check failed:\n  " + "\n  ".join(problems))

    study_of = rows.drop_duplicates("recipe").set_index("recipe")["study"]
    by_study: dict[str, dict[str, list[str]]] = {}
    for name, keys in (
        ("with_options", rep.with_options),
        ("order_varies", rep.order_varies),
        ("label_sets_vary", set(rep.label_sets)),
    ):
        for r, t in sorted(keys):
            entry = by_study.setdefault(
                str(study_of[r]), {"with_options": [], "order_varies": [], "label_sets_vary": []}
            )
            entry[name].append(f"{r}:{t}")
    return {
        "outcomes_with_options": len(rep.with_options),
        "outcomes_order_varies": len(rep.order_varies),
        "outcomes_label_sets_vary": len(rep.label_sets),
        "rows_with_options": int(rows["options"].notna().sum()),
        "catalog_sha256": _sha256(vary_file),
        "by_study": dict(sorted(by_study.items())),
    }


def _keyed(counts: dict[tuple[str, int], int]) -> dict[str, int]:
    return {f"{r}:{t}": n for (r, t), n in sorted(counts.items())}


STUDY_DATES = make_splits.ROOT / "data" / "catalog" / "study_dates.json"


def add_dates(rows: pd.DataFrame, path: Path = STUDY_DATES) -> tuple[pd.DataFrame, dict]:
    """`date` and `date_source` from data/catalog/study_dates.json (scripts/study_dates.py;
    rich, 9 Dec 2026), for temporal grounding. Metadata only: no prompt changes. `date` is
    ISO 8601 at the source's precision (a day range, a month or a year); `date_source` is
    `fielded` or `published` (ran no later than). A recipe with no sourced date gets None,
    never a guess."""
    dates = json.loads(path.read_text())["recipes"]
    rows = rows.assign(
        date=rows["recipe"].map(lambda r: dates.get(r, {}).get("date")),
        date_source=rows["recipe"].map(lambda r: dates.get(r, {}).get("date_source")),
    )
    known = rows["date"].notna()
    report = {
        "rows_with_date": int(known.sum()),
        "rows": len(rows),
        "recipes_without_date": sorted(rows.loc[~known, "recipe"].unique().tolist()),
        "by_source": rows["date_source"].value_counts().to_dict(),
        "catalog_sha256": _sha256(path),
    }
    return rows, report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("version")
    parser.add_argument("split", choices=["studies"])
    parser.add_argument(
        "--without-ukds",
        action="store_true",
        help="leave out Innovation Panel rows, only for a destination the UKDS permission "
        "does not cover (it covers rich's private HF repo and RunPod)",
    )
    parser.add_argument(
        "--without-researchbox",
        action="store_true",
        help="leave out ResearchBox rows (source: researchbox), to train with or without "
        "that source (rich, 19 Nov 2026)",
    )
    parser.add_argument(
        "--without-socsci210-eval",
        action="store_true",
        help="score only the non-SocSci210 held-out studies: leave SocSci210's 40 "
        "held-out studies out of eval.parquet (they stay out of train too). For a run "
        "trained on the UK dataset, where the comparison with Kolluri et al. does not "
        "apply (rich, 26 Nov 2026)",
    )
    parser.add_argument(
        "--socsci210-only",
        action="store_true",
        help="stage 1 of the two-stage plan: train only on our SocSci210 rebuild (the "
        "base set's Base studies on the seen side) and score only SocSci210's 40 held-out "
        "studies. Base studies the main split holds out stay out of train, so the later "
        "UK eval stays clean (rich, 27 Nov 2026)",
    )
    parser.add_argument(
        "--fraction",
        type=float,
        default=1.0,
        help="keep this fraction of each training study's respondents (e.g. 0.1), "
        "for a small test export; eval is always complete",
    )
    parser.add_argument(
        "--quotes",
        type=Path,
        nargs="+",
        help="quote run folders (quotes.parquet + run.json), oldest first; train rows only",
    )
    args = parser.parse_args()

    if args.socsci210_only and args.without_socsci210_eval:
        sys.exit("--socsci210-only scores the SocSci210 eval; it cannot go without it")
    # The folder names the DATASET first (core or socsci210) and holds train and every
    # eval file. From v20 (rich, 22 Dec 2026): the old `studies_20pct_ukeval` read as an
    # eval-only folder. The split is always by study, so it is not in the name; a core
    # export that keeps SocSci210's held-out studies in eval says so.
    folder = "socsci210" if args.socsci210_only else "core"
    if args.fraction != 1.0:
        folder += f"_{round(args.fraction * 100):g}pct"
    folder += "_without_ukds" if args.without_ukds else ""
    folder += "_without_researchbox" if args.without_researchbox else ""
    if args.quotes:
        folder += "_quotes"
    if not args.socsci210_only and not args.without_socsci210_eval:
        folder += "_with_socsci210_eval"
    out = EXPORTS / args.version / folder
    if out.exists():
        sys.exit(f"{out} exists: a version is never overwritten; use a new version")

    mapping_file = SPLITS / "studies_mapping.json"
    mapping = json.loads(mapping_file.read_text())
    rows = all_rows()
    rows = without_sources(
        rows,
        ({"innovation_panel", "ukds_reshare"} if args.without_ukds else set())
        | ({"ukds"} if args.without_ukds else set())  # UKDS main catalogue (ukds_7886)
        | ({"researchbox"} if args.without_researchbox else set()),
    )
    rows, decimal_amounts = without_decimal_amounts(rows)
    persona = has_persona(rows)
    no_persona = rows.loc[~persona, "recipe"].value_counts().sort_index().to_dict()
    rows = rows[persona].copy()
    rows, background = background_everywhere_or_nowhere(rows)
    rows, dates = add_dates(rows)
    dataset = "socsci210" if args.socsci210_only else "core"
    rows = only_dataset(rows, dataset)
    rows["population"] = experiment_populations(rows["recipe"])
    options = options_report(rows)
    rows["side"] = side_of(rows["study"], mapping)

    excluded = rows["side"].isna()
    if not set(rows.loc[excluded, "study"]) <= set(make_splits.EXCLUDED):
        sys.exit("rows on neither side are not exactly the excluded studies")
    train = rows[rows["side"] == "train"].drop(columns="side")
    held = rows[rows["side"] == "eval"].drop(columns="side")
    if args.socsci210_only:
        train = only_studies(train, socsci210_base_studies())
        held = only_studies(held, socsci210_eval_studies())
    if args.fraction != 1.0:
        train = sample_respondents(train, args.fraction)
    if args.without_socsci210_eval:
        held = without_studies(held, socsci210_eval_studies())
    if overlap := set(train["study"]) & set(held["study"]):
        sys.exit(f"studies on both sides: {sorted(overlap)}")
    check_sides(train, held, dataset)
    quotes_manifest = None
    if args.quotes:
        train, quotes_manifest = add_quotes(train, args.quotes)
    no_synthetic_quotes(held)
    # Panels (Innovation Panel, the DEL panel waves) put the same person in several
    # studies, so a person can be in train for one study and eval for another. That is
    # not a leak of the held-out study; it is counted so it is known, not hidden.
    shared_people = set(held["participant_id"]) & set(train["participant_id"])

    # Before anything is written: eval_small and eval_cap50 are drawn from `held`.
    whole_numbers_only(train, "train")
    whole_numbers_only(held, "eval")
    out.mkdir(parents=True)
    # A quarter of each eval study's participants with all their rows, for quicker
    # comparisons; the full eval stays the reference (training's request, 9 Dec 2026).
    eval_small = eval_small_sample(held, dataset)
    files = {"train.parquet": train, "eval.parquet": held, "eval_small.parquet": eval_small}
    for name, frame in files.items():
        frame.to_parquet(out / name, index=False)
    # Capped eval (training's request, 22 Dec 2026): built from eval.parquet as written,
    # the form training reads, with training's own grouping code.
    metrics, outcomes = training_modules()
    eval_cap, cap_info = eval_cap_sample(pd.read_parquet(out / "eval.parquet"), metrics, outcomes)
    eval_cap.to_parquet(out / "eval_cap50.parquet", index=False)

    def summary(frame: pd.DataFrame) -> dict:
        return {
            "rows": len(frame),
            "studies": frame["study"].nunique(),
            "experiments": frame["recipe"].nunique(),
            "participants": frame["participant_id"].nunique(),
            "rows_by_source": frame["source"].value_counts().sort_index().to_dict(),
            "by_domain": domain_counts(frame),
            "by_population": label_counts(frame, "population"),
        }

    manifest = {
        "version": args.version,
        "split": args.split,
        "fraction": args.fraction,
        "sample_seed": SAMPLE_SEED if args.fraction != 1.0 else None,
        "created": datetime.now(UTC).isoformat(timespec="seconds"),
        "git_commit": _git_commit(),
        "split_file": {
            "path": str(mapping_file.relative_to(ROOT)),
            "sha256": _sha256(mapping_file),
        },
        "excluded_studies": sorted(make_splits.EXCLUDED),
        "excluded_rows": int(excluded.sum()),
        "no_persona_rows": {"rows": sum(no_persona.values()), "by_recipe": no_persona},
        "left_out_decimal_amount": decimal_amounts,
        "background": background,
        "dates": dates,
        "dataset": dataset,
        "membership_sha256": _sha256(MEMBERSHIP),
        "domains_file": {
            "path": str(DOMAINS_FILE.relative_to(ROOT)),
            "sha256": _sha256(DOMAINS_FILE),
        },
        "populations_file": {
            "path": str(POPULATIONS_FILE.relative_to(ROOT)),
            "sha256": _sha256(POPULATIONS_FILE),
        },
        "participants_in_both": {
            "count": len(shared_people),
            "eval_rows": int(held["participant_id"].isin(shared_people).sum()),
            "by_source": held.loc[held["participant_id"].isin(shared_people), "source"]
            .value_counts()
            .sort_index()
            .to_dict(),
        },
        "quotes": quotes_manifest,
        "options": options,
        "includes_ukds": bool(
            rows.loc[~excluded, "source"].isin(["innovation_panel", "ukds_reshare", "ukds"]).any()
        ),
        "includes_researchbox": bool((rows.loc[~excluded, "source"] == "researchbox").any()),
        "eval_without_socsci210_held_out": args.without_socsci210_eval,
        "socsci210_only": args.socsci210_only,
        "train": summary(train) | {"sha256": _sha256(out / "train.parquet")},
        "eval": summary(held) | {"sha256": _sha256(out / "eval.parquet")},
        "eval_small": summary(eval_small)
        | {
            "shares_file": {
                "path": str(EVAL_SMALL_SHARES.relative_to(ROOT)),
                "sha256": _sha256(EVAL_SMALL_SHARES),
            },
            "sample_seed": SAMPLE_SEED,
            "sha256": _sha256(out / "eval_small.parquet"),
        },
        "eval_cap50": summary(eval_cap)
        | cap_info
        | {
            "training_commit": _git_commit_of(TRAINING_SRC.parent),
            "sha256": _sha256(out / "eval_cap50.parquet"),
        },
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    keys = ("train", "eval", "excluded_rows", "participants_in_both")
    print(json.dumps({k: manifest[k] for k in keys}, indent=2))
    print(json.dumps({k: v for k, v in options.items() if k != "by_study"}, indent=2))


if __name__ == "__main__":
    main()
