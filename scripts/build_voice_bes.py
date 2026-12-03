"""Build the BES half of the voice dataset (docs/VOICE_DATASET_SPEC.md, "BES: one row per answer").

Reads the BES Internet Panel open-ended answers (Strings, waves 1-30) and the panel file
(waves 1-31) from data/raw/bes_panel/, and writes data/processed/voice/bes_rows.jsonl and
bes_report.md (gitignored: respondent text). Prints aggregate counts only.

- Questions and their word-for-word wording per wave: data/catalog/bes_voice_questions.json.
  Questions or waves with no wording we can stand behind are not built (rich, 2 Dec 2026).
- Filter: blank codes, "don't know", "none", "nothing", under three words. Text kept raw.
- Vote-reason rows carry the closed answer (the party) in `answer`; a row whose closed answer
  is missing, "don't know" or a non-vote is dropped, since the reason has nothing to explain.
- Persona from the panel wave the answer was written in. Education alone is carried forward
  from the latest earlier wave when missing and the person is 25+ (`education_from_wave`).
- Under-18s dropped; rows with no age at that wave are dropped too (adulthood unproven).
- Pool: every answer of 8+ words, one copy of each repeated wording; of 3-7 word answers, only wordings one person wrote
  (exact after lower-casing and stripping punctuation, and no near-duplicate by character
  shingles). Written to bes_pool.jsonl.
- Weighting (rich, 2 Dec 2026): the pool is sampled cell by cell (age band x education) to
  raked shares that approach Census 2021, at about TARGET_WORDS for train; eval is weighted
  the same way at the same proportion. Then at most 15 rows per respondent, long answers first.
- Split: 5% of respondents held out, by SHA-256 of "bes:{id}".

    uv run scripts/build_voice_bes.py
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import random
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import numpy as np
import pyreadstat

REPO = Path(__file__).resolve().parents[1]
RAW = REPO / "data" / "raw" / "bes_panel"
STRINGS = RAW / "BES2024_W30Strings_v30.1.sav"
PANEL = RAW / "BES2024_W31_Panel_v31.05.sav"
QUESTIONS = REPO / "data" / "catalog" / "bes_voice_questions.json"
CROSSWALK = REPO / "data" / "catalog" / "voice_persona_crosswalk.json"
OUT = REPO / "data" / "processed" / "voice"

LONG_WORDS = 8
MIN_WORDS = 3
TARGET_WORDS = 1_060_000  # rich, 2 Dec 2026: weighted towards the census at about 1.06M words
PER_PERSON = 15
HOLDOUT = 0.05
NEAR_DUP = 0.8  # Jaccard on character 4-gram shingles
SEED = 20261202

NON_ANSWERS = {
    "",
    "__na__",
    "-1",
    "-99",
    "n/a",
    "na",
    "none",
    "nothing",
    "no",
    "dont know",
    "don't know",
    "don’t know",
    "dk",
    "not sure",
    "no idea",
}
NO_ANSWER_LABELS = {"Don't know", "I would/did not vote", "I would not vote"}


# --------------------------------------------------------------------------
# text
# --------------------------------------------------------------------------


def words(text: str) -> int:
    return len(text.split())


def norm(text: str) -> str:
    """Wording key: lower case, punctuation stripped, spaces collapsed."""
    return " ".join(re.sub(r"[^\w\s]", " ", text.lower()).split())


_NON_ANSWER_KEYS = {norm(x) for x in NON_ANSWERS}


def is_non_answer(text: str) -> bool:
    """A blank code or non-answer, compared on the wording key, so case, curly apostrophes
    and trailing punctuation don't let one through."""
    return norm(text) in _NON_ANSWER_KEYS


def repair_pound(label: str) -> str:
    """The panel file's income labels are double-encoded ("Â£"); repaired on read."""
    return label.replace("Â£", "£")


def one_per_wording(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """One row for each wording (the norm key), so a stock answer given word for word by
    several people appears once (rich, 3 Dec 2026). Which copy is kept is fixed: the one whose
    respondent, question and wave hash lowest."""

    def rank(r: dict[str, Any]) -> str:
        return hashlib.sha256(f"{r['speaker_id']}|{r['question']}|{r['wave']}".encode()).hexdigest()

    best: dict[str, dict[str, Any]] = {}
    for r in rows:
        k = norm(r["text"])
        if k not in best or rank(r) < rank(best[k]):
            best[k] = r
    keep = {id(r) for r in best.values()}
    return [r for r in rows if id(r) in keep]


# Text the repair cannot rescue: a half-decoded apostrophe ("€™") or Cyrillic decoded as
# Latin-1 (runs of Ð and Ñ). Such rows are dropped. Accented letters in real words ("débâcle")
# are not matched.
ENCODING_JUNK = re.compile("\u20ac\u2122|[\u00d0\u00d1]")

_QUOTES = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"'})


def repair_text(text: str) -> str:
    """Typography only; the words are untouched (CLAUDE.md, rich 3 Dec 2026).

    1. UTF-8 that was read as Latin-1 ("Â£", "Ã©", "â" + two control bytes for a curly
       apostrophe) is decoded back, when the whole string decodes cleanly.
    2. Any remaining C1 control byte is Windows-1252 punctuation read as Latin-1 (\x92 is an
       apostrophe, \x96 a dash) and is mapped to that character.
    3. Curly quotes become straight ones, the form 99% of answers already use, so the model
       sees one spelling of an apostrophe.
    """
    if re.search("[\u0080-\u00ff]", text):
        with contextlib.suppress(UnicodeEncodeError, UnicodeDecodeError):
            text = text.encode("latin1").decode("utf8")
    text = re.sub(
        "[\u0080-\u009f]", lambda m: m.group(0).encode("latin1").decode("cp1252", "ignore"), text
    )
    return text.translate(_QUOTES)


def shingles(text: str, k: int = 4) -> set[str]:
    t = f" {norm(text)} "
    return {t[i : i + k] for i in range(max(1, len(t) - k + 1))}


def near_duplicates(texts: list[str], threshold: float = NEAR_DUP) -> set[int]:
    """Indexes of texts with at least one near-duplicate among `texts` (MinHash + LSH on
    character shingles, then an exact Jaccard check on each candidate pair)."""
    n_hash, bands = 64, 16
    rows = n_hash // bands
    rng = np.random.default_rng(SEED)
    prime = (1 << 61) - 1
    a = rng.integers(1, prime, n_hash, dtype=np.uint64)
    b = rng.integers(0, prime, n_hash, dtype=np.uint64)
    sh = [shingles(t) for t in texts]
    buckets: dict[tuple[int, bytes], list[int]] = defaultdict(list)
    for i, s in enumerate(sh):
        x = np.array(
            [int.from_bytes(hashlib.blake2b(g.encode(), digest_size=7).digest()) for g in s],
            dtype=np.uint64,
        )
        sig = ((np.outer(a, x) + b[:, None]) % np.uint64(prime)).min(axis=1)
        for band in range(bands):
            buckets[(band, sig[band * rows : (band + 1) * rows].tobytes())].append(i)
    hit: set[int] = set()
    for members in buckets.values():
        if len(members) < 2:
            continue
        for i_pos, i in enumerate(members):
            for j in members[i_pos + 1 :]:
                if i in hit and j in hit:
                    continue
                inter = len(sh[i] & sh[j])
                if inter / (len(sh[i]) + len(sh[j]) - inter) >= threshold:
                    hit.update((i, j))
    return hit


# Census 2021, England and Wales adults, as in scripts/select_voice_bnc.py (ten-year age bands
# split from the census's own bands, so approximate).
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
CELL_FIELDS = ("age_band", "education")


def cell_factors(
    cell_words: dict[tuple[Any, ...], int],
    total_words: float,
    targets: dict[str, dict[str, float]] = TARGETS,
    rounds: int = 200,
) -> dict[tuple[Any, ...], float]:
    """The share of each (age band, education) cell's words to keep, raked so the kept words
    approach the census shares and sum to `total_words`. A share never exceeds 1: a cell
    cannot give more than it has, which is where the census stops being reachable."""
    f = dict.fromkeys(cell_words, 1.0)
    for _ in range(rounds):
        for i, field in enumerate(CELL_FIELDS):
            t = targets[field]
            tot: dict[Any, float] = defaultdict(float)
            for k, w in cell_words.items():
                if k[i] in t:
                    tot[k[i]] += f[k] * w
            got, tsum = sum(tot.values()), sum(t.values())
            for k in cell_words:
                if k[i] in t and tot[k[i]]:
                    f[k] *= ((t[k[i]] / tsum) / (tot[k[i]] / got)) ** 0.5
        cur = sum(f[k] * w for k, w in cell_words.items())
        f = {k: min(1.0, v * total_words / cur) for k, v in f.items()}
    return f


def weighted_pick(
    rows: list[dict[str, Any]], total_words: float, seed: int = SEED
) -> list[dict[str, Any]]:
    """Rows sampled cell by cell to the raked shares, in a fixed shuffled order."""
    cells: dict[tuple[Any, ...], list[dict[str, Any]]] = defaultdict(list)
    for r in rows:
        cells[tuple(r["persona"][f] for f in CELL_FIELDS)].append(r)
    cw = {k: sum(words(r["text"]) for r in rs) for k, rs in cells.items()}
    f = cell_factors(cw, total_words)
    out = []
    for k, rs in sorted(cells.items(), key=lambda kv: str(kv[0])):
        rs = rs[:]
        random.Random(f"{seed}:{k}").shuffle(rs)
        budget, used = f[k] * cw[k], 0
        for r in rs:
            if used >= budget:
                break
            out.append(r)
            used += words(r["text"])
    return out


def split_of(pid: str) -> str:
    h = int(hashlib.sha256(f"bes:{pid}".encode()).hexdigest(), 16)
    return "eval" if (h % 10_000) / 10_000 < HOLDOUT else "train"


# --------------------------------------------------------------------------
# persona
# --------------------------------------------------------------------------


def age_band(age: float, bands: list[str]) -> str | None:
    if age < 18:
        return None
    for band in bands[:-1]:
        lo, hi = (int(x) for x in band.split("-"))
        if lo <= age <= hi:
            return band
    return bands[-1]


def code(v: Any) -> str | None:
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return None
    return str(int(v)) if isinstance(v, float) else str(v)


def carry_education(
    levels: dict[int, str | None], wave: int, age: float
) -> tuple[str | None, int | None]:
    """Education at `wave`; when missing and the person is 25+, the latest earlier wave's."""
    if levels.get(wave):
        return levels[wave], None
    if age < 25:
        return None, None
    for w in sorted((w for w in levels if w < wave), reverse=True):
        if levels[w]:
            return levels[w], w
    return None, None


# --------------------------------------------------------------------------
# build
# --------------------------------------------------------------------------


def main() -> None:
    qcat = json.loads(QUESTIONS.read_text(encoding="utf-8"))["questions"]
    xw = json.loads(CROSSWALK.read_text(encoding="utf-8"))
    bands = xw["age_band"]["bands"]
    regions = set(xw["region"]["regions"])

    _, smeta = pyreadstat.read_sav(STRINGS, metadataonly=True, encoding="latin1")
    wanted: list[tuple[str, str, int]] = []  # (column, question, wave)
    for col in smeta.column_names:
        m = re.match(r"^(.*?)W(\d+)$", col)
        if not m or m.group(1) not in qcat:
            continue
        q, w = m.group(1), int(m.group(2))
        if qcat[q]["waves"] == "all" or w in qcat[q]["waves"]:
            wanted.append((col, q, w))
    strings, _ = pyreadstat.read_sav(
        STRINGS, usecols=["id"] + [c for c, _, _ in wanted], encoding="latin1"
    )

    waves = sorted({w for _, _, w in wanted})
    all_waves = range(1, 32)
    pcols = {"id", "gender"}
    for w in waves:
        pcols |= {
            f"{v}W{w}"
            for v in (
                "age",
                "gor",
                "p_work_stat",
                "p_ethnicity2",
                "p_marital",
                "partyId",
                "euRefVote",
                "p_gross_household",
                "p_socgrade",
                "generalElectionVote",
                "generalElectionVotePost",
                "euroElectionVote",
            )
        }
    pcols |= {f"p_edlevelW{w}" for w in all_waves}
    _, pmeta = pyreadstat.read_sav(PANEL, metadataonly=True)
    have = set(pmeta.column_names)
    panel, _ = pyreadstat.read_sav(PANEL, usecols=sorted(pcols & have))
    vl = pmeta.variable_value_labels
    people: dict[Any, dict[Any, Any]] = panel.set_index("id").to_dict("index")
    edu_cache: dict[Any, dict[int, str | None]] = {}

    def label(col: str, v: Any) -> str | None:
        c = code(v)
        if c is None:
            return None
        lab = vl.get(col, {}).get(float(c)) if c.lstrip("-").isdigit() else c
        return repair_pound(str(lab)) if lab is not None else c

    drops: Counter[str] = Counter()
    rows: list[dict[str, Any]] = []
    for col, q, w in wanted:
        spec = qcat[q]
        question = spec["wording"].get("all") or spec["wording"][str(w)]
        for pid, raw in zip(strings["id"], strings[col], strict=True):
            if raw is None or (isinstance(raw, float) and np.isnan(raw)):
                continue
            text = repair_text(str(raw).strip())
            if ENCODING_JUNK.search(text):
                drops["encoding junk left after repair"] += 1
                continue
            if is_non_answer(text):
                drops["non-answer"] += 1
                continue
            if words(text) < MIN_WORDS:
                drops["under 3 words"] += 1
                continue
            p = people.get(pid)
            if p is None:
                drops["not in panel"] += 1
                continue

            def get(name: str, p: Any = p) -> Any:
                return p.get(name)

            age = get(f"ageW{w}")
            if age is None or np.isnan(age) or age < 0:
                drops["no age at wave"] += 1
                continue
            if age < 18:
                drops["under 18"] += 1
                continue
            answer = None
            if spec["answer"]:
                answer = label(f"{spec['answer']}W{w}", get(f"{spec['answer']}W{w}"))
                if not answer or answer in NO_ANSWER_LABELS:
                    drops["vote reason without a party"] += 1
                    continue
            if pid not in edu_cache:
                edu_cache[pid] = {
                    ww: xw["education"]["bes_p_edlevel"].get(code(get(f"p_edlevelW{ww}")) or "")
                    for ww in all_waves
                }
            levels = edu_cache[pid]
            education, from_wave = carry_education(levels, w, age)
            gor = label(f"gorW{w}", get(f"gorW{w}"))
            gor = xw["region"]["bes_gor"].get(gor, gor) if gor else None
            persona = {
                "age_band": age_band(age, bands),
                "gender": xw["gender"]["bes_gender"].get(code(get("gender")) or ""),
                "region": gor if gor in regions else None,
                "education": education,
                "work": xw["work"]["bes_p_work_stat"].get(code(get(f"p_work_statW{w}")) or ""),
                "ethnicity": xw["ethnicity"]["bes_p_ethnicity2"].get(
                    code(get(f"p_ethnicity2W{w}")) or ""
                ),
                "marital_status": xw["marital_status"]["bes_p_marital"].get(
                    code(get(f"p_maritalW{w}")) or ""
                ),
            }
            source = {
                "age": int(age),
                "party_id": label(f"partyIdW{w}", get(f"partyIdW{w}")),
                "eu_ref_vote": label(f"euRefVoteW{w}", get(f"euRefVoteW{w}")),
                "income_band": label(f"p_gross_householdW{w}", get(f"p_gross_householdW{w}")),
                "social_grade": label(f"p_socgradeW{w}", get(f"p_socgradeW{w}")),
            }
            row = {
                "source": "bes",
                "speaker_id": str(int(pid)) if isinstance(pid, float) else str(pid),
                "conversation_id": None,
                "turns": None,
                "wave": w,
                "question": q,
                "register": "written",
                "context": question,
                "answer": answer,
                "topic": None,
                "prior": "",
                "persona": persona,
                "persona_source": source,
                "text": text,
                "bland": None,
                "question_source": spec["source"],
                "education_from_wave": from_wave,
            }
            row["split"] = split_of(row["speaker_id"])
            rows.append(row)

    # ---- selection ----------------------------------------------------------
    long = one_per_wording([r for r in rows if words(r["text"]) >= LONG_WORDS])
    short = [r for r in rows if words(r["text"]) < LONG_WORDS]
    key_count = Counter(norm(r["text"]) for r in short)
    single = [r for r in short if key_count[norm(r["text"])] == 1]
    near = near_duplicates([r["text"] for r in single])
    unique_short = [r for i, r in enumerate(single) if i not in near]
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "bes_pool.jsonl").open("w", encoding="utf-8") as fh:
        for r in long + unique_short:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    pool = one_per_wording(long + unique_short)  # also across the 8-word line
    ptrain = [r for r in pool if r["split"] == "train"]
    peval = [r for r in pool if r["split"] == "eval"]
    eval_words = (
        TARGET_WORDS
        * sum(words(r["text"]) for r in peval)
        / max(1, sum(words(r["text"]) for r in ptrain))
    )
    picked = weighted_pick(ptrain, TARGET_WORDS) + weighted_pick(peval, eval_words)
    short_pool = [r for r in picked if words(r["text"]) < LONG_WORDS]

    by: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in picked:
        by[r["speaker_id"]].append(r)
    selected: list[dict[str, Any]] = []
    capped = 0
    for pid, rs in by.items():
        lr = [r for r in rs if words(r["text"]) >= LONG_WORDS]
        sr = [r for r in rs if words(r["text"]) < LONG_WORDS]
        random.Random(f"{SEED}:{pid}:l").shuffle(lr)
        random.Random(f"{SEED}:{pid}:s").shuffle(sr)
        keep = (lr + sr)[:PER_PERSON]
        capped += len(rs) - len(keep)
        selected += keep

    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "bes_rows.jsonl").open("w", encoding="utf-8") as fh:
        for r in selected:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")

    # ---- report (aggregates only) ---------------------------------------------
    def wc(rs: list[dict[str, Any]]) -> int:
        return sum(words(r["text"]) for r in rs)

    tr = [r for r in selected if r["split"] == "train"]
    ev = [r for r in selected if r["split"] == "eval"]
    lines = [
        "# BES voice rows",
        "",
        f"Answers kept after filtering: {len(rows):,} ({len(long):,} of 8+ words, "
        f"{len(short):,} of 3-7).",
        f"Short answers: {len(single):,} single-use wordings, {len(near):,} of them with a "
        f"near-duplicate, {len(unique_short):,} left; {len(short_pool):,} picked by the weighting.",
        f"Per-person cap of {PER_PERSON}: {capped:,} rows removed.",
        f"Selected: {len(selected):,} rows, {wc(selected):,} words, "
        f"{len(by):,} respondents. Train {len(tr):,} rows ({wc(tr):,} words); "
        f"eval {len(ev):,} rows ({wc(ev):,} words), "
        f"{len({r['speaker_id'] for r in ev}):,} respondents.",
        "",
        "## Dropped",
        "",
        *(f"- {k}: {v:,}" for k, v in drops.most_common()),
        "",
        "## By question",
        "",
        "| Question | Source | Rows | Words | With answer |",
        "|---|---|---|---|---|",
    ]
    for q in qcat:
        rs = [r for r in selected if r["question"] == q]
        if rs:
            lines.append(
                f"| {q} | {qcat[q]['source']} | {len(rs):,} | {wc(rs):,} | "
                f"{sum(r['answer'] is not None for r in rs):,} |"
            )
    lines += ["", "## Persona coverage (share of rows with the field)", ""]
    for f in ("age_band", "gender", "region", "education", "work", "ethnicity", "marital_status"):
        n = sum(r["persona"][f] is not None for r in selected)
        lines.append(f"- {f}: {100 * n / len(selected):.1f}%")
    carried = sum(r["education_from_wave"] is not None for r in selected)
    lines += [f"- education carried forward: {carried:,} rows", ""]
    for f in ("age_band", "education", "work", "region"):
        c = Counter(r["persona"][f] for r in selected)
        lines += [
            f"### {f}",
            "",
            *(f"- {k}: {100 * v / len(selected):.1f}%" for k, v in c.most_common()),
            "",
        ]
    (OUT / "bes_report.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
