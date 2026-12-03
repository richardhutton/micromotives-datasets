"""Choose the BNC training rows for the voice dataset: option A (rich, 2 Dec 2026).

Reads data/processed/voice/bnc_rows.jsonl (scripts/build_voice_bnc.py) and writes
data/processed/voice/bnc_selected.jsonl (train + quota-matched eval), bnc_eval_full.jsonl and
bnc_selection_report.md (all gitignored).

1. **Quotas.** Each train speaker's row quota starts at 40 and is raked towards Census 2021
   (England and Wales adults) on age band and education, weights kept within 0.25-4, at least
   5 rows and never more than the speaker has. Region is not weighted (rich).
2. **Order within a speaker.** Rows with colleagues, acquaintances or strangers come first (all
   of them, even past the quota), then the speaker's other rows in a fixed shuffled order. No
   speaker gives more than SPEAKER_MAX (120) rows (rich, 3 Dec 2026).
3. **Region cap.** No speaker gives more than 15% of their region's rows (rich); trimmed from
   the end of their order, so unfamiliar-setting rows go last. Repeated until stable, because
   trimming one speaker shrinks the region's total.
4. **Northern Ireland** (one speaker) is dropped (rich).

Eval speakers (split "eval", 5% of speakers by hash) go through the same quotas and setting
order, raked on their own, to give the headline eval set with the training mix (rich, 2 Dec).
The region cap is not applied to them: with 27 speakers most regions have one or two, and a 15%
cap would empty them. All their rows are also written whole to bnc_eval_full.jsonl, used only
for per-group reporting (rich).

    uv run scripts/select_voice_bnc.py
"""

from __future__ import annotations

import json
import random
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[1]
VOICE = REPO / "data" / "processed" / "voice"

BASE = 40
MIN_QUOTA = 5
SPEAKER_MAX = 120  # no speaker gives more than this, unfamiliar rows included (rich, 3 Dec)
W_MIN, W_MAX = 0.25, 4.0
STEP_CLIP = 3.0
REGION_CAP = 0.15
DROP_REGIONS = {"Northern Ireland"}
UNFAMILIAR = ("colleague", "acquaint", "stranger")

# Census 2021, England and Wales adults 18+, from scripts/select_panel.py TARGETS. The census
# bands are 18-24, 25-34, ... 65+; our ten-year bands take half of each split band, and 65+ is
# split 30/70 between 60-69 and 70+. Approximate, and said so in the report.
TARGETS: dict[str, dict[str, float]] = {
    "age_band": {
        "18-29": 10.5 + 17.1 / 2,
        "30-39": 17.1 / 2 + 16.4 / 2,
        "40-49": 16.4 / 2 + 16.8 / 2,
        "50-59": 16.8 / 2 + 15.9 / 2,
        "60-69": 15.9 / 2 + 23.4 * 0.30,
        "70+": 23.4 * 0.70,
    },
    "education": {
        "Degree or other higher education": 34.7,
        "A level or equivalent": 17.3,
        "GCSE or below": 12.3 + 9.6 + 5.4 + 2.8 + 17.9,
    },
}
REGION_CENSUS = {
    "South East": 15.5,
    "London": 14.6,
    "North West": 12.4,
    "East of England": 10.6,
    "West Midlands": 9.9,
    "South West": 9.8,
    "Yorkshire and the Humber": 9.2,
    "East Midlands": 8.2,
    "Wales": 5.3,
    "North East": 4.5,
}


def setting(row: dict[str, Any]) -> str:
    return str(row["context"]).split(";")[0]


def unfamiliar(row: dict[str, Any]) -> bool:
    return any(u in setting(row) for u in UNFAMILIAR)


def quotas(
    available: dict[str, int],
    persona: dict[str, dict[str, Any]],
    targets: dict[str, dict[str, float]] = TARGETS,
    rounds: int = 30,
) -> dict[str, int]:
    """Per-speaker quotas raked so the quota totals approach the target shares."""
    w = dict.fromkeys(available, 1.0)

    def q(s: str) -> int:
        return min(available[s], max(MIN_QUOTA, round(BASE * w[s])))

    for _ in range(rounds):
        for field, t in targets.items():
            tot: Counter[str] = Counter()
            for s in available:
                if persona[s].get(field) in t:
                    tot[persona[s][field]] += q(s)
            total, tsum = sum(tot.values()), sum(t.values())
            for s in available:
                v = persona[s].get(field)
                if v in t and tot[v]:
                    ratio = (t[v] / tsum) / (tot[v] / total)
                    w[s] *= min(STEP_CLIP, max(1 / STEP_CLIP, ratio)) ** 0.5
        for s in w:
            w[s] = min(W_MAX, max(W_MIN, w[s]))
    return {s: q(s) for s in available}


def ordered(rows: list[dict[str, Any]], seed: str) -> list[dict[str, Any]]:
    """A speaker's rows: unfamiliar settings first, then the rest, each in a fixed shuffle."""
    unf = [r for r in rows if unfamiliar(r)]
    rest = [r for r in rows if not unfamiliar(r)]
    random.Random(f"{seed}:u").shuffle(unf)
    random.Random(f"{seed}:r").shuffle(rest)
    return unf + rest


def take(n_unfamiliar: int, quota: int) -> int:
    """All unfamiliar-setting rows, then family and friends rows up to the quota."""
    return min(max(quota, n_unfamiliar), SPEAKER_MAX)


def region_cap(
    counts: dict[str, int], region: dict[str, str | None], cap: float = REGION_CAP
) -> dict[str, int]:
    """Trim speakers so none gives more than `cap` of their region's rows. Speakers with no
    region are untouched. Repeats until stable, since a trim shrinks the region total."""
    out = dict(counts)
    members: dict[str, list[str]] = defaultdict(list)
    for s, r in region.items():
        if r and s in out:
            members[r].append(s)
    for spk in members.values():
        while True:
            limit = int(cap * sum(out[s] for s in spk))
            over = [s for s in spk if out[s] > limit]
            if not over or limit == 0:
                break
            for s in over:
                out[s] = limit
    return out


def main() -> None:
    rows = [json.loads(line) for line in (VOICE / "bnc_rows.jsonl").open(encoding="utf-8")]
    rows = [r for r in rows if r["persona"].get("region") not in DROP_REGIONS]
    train = [r for r in rows if r["split"] == "train"]
    evals = [r for r in rows if r["split"] == "eval"]

    by: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in train:
        by[r["speaker_id"]].append(r)
    persona = {s: rs[0]["persona"] for s, rs in by.items()}
    order = {s: ordered(rs, s) for s, rs in by.items()}
    quota = quotas({s: len(rs) for s, rs in by.items()}, persona)
    before = {s: take(sum(map(unfamiliar, rs)), quota[s]) for s, rs in by.items()}
    region = {s: persona[s].get("region") for s in by}
    after = region_cap(before, region)
    selected = [r for s in by for r in order[s][: after[s]]]

    eby: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in evals:
        eby[r["speaker_id"]].append(r)
    epersona = {s: rs[0]["persona"] for s, rs in eby.items()}
    eorder = {s: ordered(rs, s) for s, rs in eby.items()}
    equota = quotas({s: len(rs) for s, rs in eby.items()}, epersona)
    eval_rows = [
        r for s, rs in eby.items() for r in eorder[s][: take(sum(map(unfamiliar, rs)), equota[s])]
    ]

    with (VOICE / "bnc_selected.jsonl").open("w", encoding="utf-8") as fh:
        for r in selected + eval_rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    with (VOICE / "bnc_eval_full.jsonl").open("w", encoding="utf-8") as fh:
        for r in evals:
            fh.write(json.dumps({**r, "split": "eval_full"}, ensure_ascii=False) + "\n")

    def words(rs: list[dict[str, Any]]) -> int:
        return sum(len(r["text"].split()) for r in rs)

    lines = [
        "# BNC selection (option A)",
        "",
        f"Train: {len(selected):,} rows, {words(selected):,} words, {len(by)} speakers. "
        f"Eval (headline, quota-matched): {len(eval_rows):,} rows, {words(eval_rows):,} words, "
        f"{len(eby)} speakers ({100 * len(eval_rows) / (len(selected) + len(eval_rows)):.1f}% "
        f"of rows). eval_full (per-group reporting only): {len(evals):,} rows. "
        "Northern Ireland dropped.",
        "",
        f"The headline eval rests on {len(eby)} speakers: use it for run-to-run comparison, not "
        "for population fit. Group-level fit comes from eval_full.",
        "",
        "Census age bands are approximate (ten-year bands split from the census's own).",
        "",
        "## Region cap (15% of a region's rows per speaker)",
        "",
        "| Region | Speakers | Rows before cap | Rows after | Lost | Speakers trimmed |",
        "|---|---|---|---|---|---|",
    ]
    regions = sorted(
        {r for r in region.values() if r},
        key=lambda x: -sum(before[s] for s in by if region[s] == x),
    )
    for reg in regions:
        spk = [s for s in by if region[s] == reg]
        b, a = sum(before[s] for s in spk), sum(after[s] for s in spk)
        trimmed = sum(after[s] < before[s] for s in spk)
        lines.append(f"| {reg} | {len(spk)} | {b:,} | {a:,} | {b - a:,} | {trimmed} |")

    lines += ["", "## Mix", ""]
    flat = [r for s in by for r in order[s][:BASE]]
    for field in ("age_band", "education", "work", "gender", "region"):
        c = Counter(r["persona"].get(field) for r in selected)
        fc = Counter(r["persona"].get(field) for r in flat)
        t = TARGETS.get(field) or (REGION_CENSUS if field == "region" else {})
        tsum = sum(t.values()) or 1
        lines += [
            f"### {field}",
            "",
            "| Value | Flat 40 | Selected | Census |",
            "|---|---|---|---|",
        ]
        for v, n in c.most_common():
            cen = f"{100 * t[v] / tsum:.1f}%" if v in t else "–"
            lines.append(
                f"| {v} | {100 * fc[v] / len(flat):.1f}% | {100 * n / len(selected):.1f}% | {cen} |"
            )
        lines.append("")
    sc = Counter(
        next((u for u in UNFAMILIAR if u in setting(r)), "family/friends") for r in selected
    )
    lines += ["### setting", "", *(f"- {k}: {v:,}" for k, v in sc.most_common()), ""]
    (VOICE / "bnc_selection_report.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
