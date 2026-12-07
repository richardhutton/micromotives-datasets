"""Voice dataset, BNC2014 half: chunk each speaker's talk into 100-150-word stretches.

Spec: docs/VOICE_DATASET_SPEC.md, "BNC chunking" (rich, 2 Dec 2026). One row is a
stretch of one speaker's consecutive turns within a conversation. The other speakers'
turns that fall inside the stretch (between the speaker's first and last turn in it) go
to `prior`, one per line, prefixed with their speaker ID.

- A row closes once the speaker's own words reach 100; a single long turn can carry it
  past 150, and the report shows how often.
- A long pause, or an event that interrupts the recording ("abrupt end", "recording
  skips"), closes the row at that point, even mid-turn. Other events are dropped.
- Rows under 30 of the speaker's words, or with fewer than three content words, are
  dropped.
- Speakers outside the metadata table (UNKFEMALE and the like) appear in `prior` only.

`bland` is left empty: it is generated in a later, paid step.

Writes data/processed/voice/bnc_rows.jsonl and data/processed/voice/bnc_report.md
(both gitignored) and prints the report's counts.
"""

from __future__ import annotations

import hashlib
import json
import random
import re
import statistics
import xml.etree.ElementTree as ET
from collections import Counter
from collections.abc import Callable
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SRC = REPO / "data" / "raw" / "bnc2014" / "extracted" / "spoken"
OUT = REPO / "data" / "processed" / "voice"
REGIONS = json.loads((REPO / "data" / "catalog" / "bnc2014_regions.json").read_text())
XWALK = json.loads((REPO / "data" / "catalog" / "voice_persona_crosswalk.json").read_text())

TARGET_WORDS = 100
MIN_WORDS = 30
MIN_CONTENT = 3
PRIOR_CAP = 250  # words of other speakers kept, most recent first
HOLDOUT = 0.05

BREAK = "\x00"  # marks a long pause or an interrupting event inside a turn
INTERRUPT_EVENTS = {"abrupt end", "recording skips"}
# One spelling per marker (rich, 2 Dec 2026): lowercase, square brackets, third-person
# present, a word of its own. The tokenizer sees markers as ordinary text, so any variant
# would split the signal. Nothing outside these tables is ever emitted.
ANON = {
    "name": "[name]",
    "place": "[place]",
    "telephoneNumber": "[number]",
    "address": "[address]",
    "email": "[email]",
    "dateOfBirth": "[date]",
}
ANON_OTHER = "[detail]"
VOCAL = {
    "laugh": "[laughs]",
    "cough": "[coughs]",
    "sigh": "[sighs]",
    "yawn": "[yawns]",
    "gasp": "[gasps]",
    "sneeze": "[sneezes]",
    "whistle": "[whistles]",
}  # "misc" and "nonsense" are dropped
CUT = "[...]"  # first line of a capped prior
MARKERS = {*ANON.values(), ANON_OTHER, *VOCAL.values()}
FILLER = {
    "yeah", "yes", "yep", "yeh", "no", "nah", "mm", "mhm", "mm-hm", "hmm", "okay", "ok",
    "right", "oh", "ah", "er", "erm", "um", "uh", "uhu", "huh", "aye", "alright", "so",
    "well", "like", "really", "sure", "cool", "yay", "wow",
}  # fmt: skip
NSSEC = {
    "1_1": "Large employers and higher managerial and administrative occupations",
    "1_2": "Higher professional occupations",
    "2": "Lower managerial, administrative and professional occupations",
    "3": "Intermediate occupations",
    "4": "Small employers and own account workers",
    "5": "Lower supervisory and technical occupations",
    "6": "Semi-routine occupations",
    "7": "Routine occupations",
    "8": "Never worked and long-term unemployed",
}
EDQUAL = {
    "1_primary": "Primary",
    "2_secondary": "Secondary",
    "3_sixthform": "Sixth-form",
    "4_graduate": "Graduate",
    "5_postgrad": "Postgrad",
}
STUDENT = re.compile(r"^(phd |uni )?student( at university|, full time)?$", re.I)
BLANK = {"", "unknown", "unspecified", "n/a"}

# Setting, from the header's rec_loc (445 free-text values) and relationships (a fixed
# list). First matching place wins; a location naming only a town gives no place.
# The relationship categories are the BNC's own, merged as recorded: "Close family,
# partners, very close friends" is one category, so it is never split into "family".
PLACES = [
    (r"printing house|public house|warehouse", "at work"),
    (r"\bpub\b|caf[eé]\b", "in a cafe, pub or restaurant"),
    (r"walk|footpath", "out and about"),
    (r"campervan|\bcar\b|\bbus\b|train|journey|driv|\bm\d+\b", "on a journey"),
    (r"holiday|cottage|lodge|hotel|staying in|centre parcs", "on holiday"),
    (r"home|house|kitchen|bedroom|flat\b|living ?room|sitting room|lounge|dining|halls|accom", "at home"),
    (r"office|\bwork|business|printing house|court\b|treatment room", "at work"),
    (r"pub|bar\b|restaurant|bistro|caf|coffee|tea shop|nando|spoons|chip shop|canteen", "in a cafe, pub or restaurant"),
    (r"classroom|school|college|universit|faculty|library", "at a school or university"),
    (r"park|countryside|square|street|farm|garden|yard|terrace|shopping", "out and about"),
]  # fmt: skip
RELATIONSHIP = {
    "close family, partners, very close friends": "with close family or friends",
    "friends, wider family circle": "with friends or wider family",
    "colleagues": "with colleagues",
    "acquaintances": "with acquaintances",
    "aquaintances": "with acquaintances",
    "aquaintences": "with acquaintances",
    "strangers": "with strangers",
    "friends and one stranger": "with friends and a stranger",
}


def setting(rec_loc: str, relationships: str) -> str:
    place = next((label for pat, label in PLACES if re.search(pat, rec_loc, re.I)), None)
    who = RELATIONSHIP.get(relationships.strip().lower())
    return " ".join(x for x in (place, who) if x) or "conversation"


def first_topics(topics: str, n: int = 3, prose: int = 5) -> str:
    """The first n items of the header list; empty when the header is prose, not a list.

    Prose means one of the first n items runs past `prose` words ("ANON and ANON telling
    Grannie about their camping trip"); the context then falls back to the setting alone.
    """
    items = [t.strip(" .") for t in re.split(r"[,;]", topics) if t.strip(" .")]
    first = items[:n]
    if not first or any(len(t.split()) > prose for t in first):
        return ""
    return ", ".join(first)


def clean(u: ET.Element) -> str:
    parts: list[str] = [u.text or ""]
    for el in u:
        tag = el.tag
        if tag == "anon":
            parts.append(f" {ANON.get(el.get('type', ''), ANON_OTHER)} ")
        elif tag == "vocal":
            parts.append(f" {VOCAL[el.get('desc', '')]} " if el.get("desc") in VOCAL else " ")
        elif tag == "pause":
            parts.append(f" {BREAK} " if el.get("dur") == "long" else " ")
        elif tag == "event":
            parts.append(f" {BREAK} " if el.get("desc") in INTERRUPT_EVENTS else " ")
        elif tag in ("unclear", "trunc"):
            parts.append(f" {''.join(el.itertext())} ")
        else:
            parts.append(f" {''.join(el.itertext())} ")
        parts.append(el.tail or "")
    return " ".join("".join(parts).split())


def words(text: str) -> list[str]:
    return [w for w in text.split() if not (w.startswith("[") and w.endswith("]"))]


def content_words(text: str) -> int:
    t = re.sub(r"\bi know\b", " ", " ".join(words(text)).lower())
    return sum(1 for w in re.findall(r"[a-z'\-]+", t) if w.strip("'-") not in FILLER)


def value(x: str | None) -> str | None:
    x = (x or "").strip()
    return None if x.lower() in BLANK else x


def cap_prior(turns: list[str], cap: int = PRIOR_CAP) -> list[str]:
    """Keep whole turns from the end until the next would pass `cap` words; mark a cut."""
    kept: list[str] = []
    total = 0
    for t in reversed(turns):
        n = len(t.split(": ", 1)[-1].split())
        if total + n > cap:
            break
        kept.append(t)
        total += n
    kept.reverse()
    return ([CUT] if len(kept) < len(turns) else []) + kept


def age_band(age: int | None, agerange: str | None) -> str | None:
    if age is not None:
        return next(
            (b for b in XWALK["age_band"]["bands"][:-1] if int(b[:2]) <= age <= int(b[3:])), "70+"
        )
    return XWALK["age_band"]["bnc_agerange"].get(agerange or "")


def is_minor(age: int | None, agerange: str | None) -> bool:
    if age is not None:
        return age < 18
    return agerange in ("0_10", "11_18")


def work_status(occupation: str | None) -> str | None:
    """BNC records only free-text occupation; this reads it as one of the unified work levels."""
    if occupation is None or occupation.lower() in ("n/a", "-"):
        return None
    exceptions = XWALK["work"]["bnc_occupation_exceptions"]
    if occupation in exceptions:
        return exceptions[occupation]
    if re.search(r"retire", occupation, re.I):
        return "retired"
    if re.search(r"\bstudent\b", occupation, re.I):
        return "student"
    if re.search(r"unemploy|housewife|full time mum", occupation, re.I):
        return "not working"
    return "working"


def unified(s: ET.Element) -> dict | None:
    """The persona the prompt carries, in the scheme shared with BES and the profiles.

    None for a speaker under 18: no profile is a minor (rich, 2 Dec 2026).
    """
    g = s.findtext
    raw_age = value(g("exactage"))
    age = int(raw_age) if raw_age and raw_age.isdigit() else None
    rng = value(g("agerange"))
    if is_minor(age, rng):
        return None
    return {
        "age_band": age_band(age, rng),
        "gender": XWALK["gender"]["bnc_gender"].get(g("gender") or ""),
        "region": REGIONS["dialect_l4"].get(g("dialect_l4") or "")
        or REGIONS["towns"].get((g("hab_city") or "").strip()),
        "education": XWALK["education"]["bnc_edqual"].get(g("edqual") or ""),
        "work": work_status(value(g("occupation"))),
        "ethnicity": None,  # not recorded by the BNC
        "marital_status": None,  # not recorded by the BNC
    }


def persona(s: ET.Element) -> dict:
    """Everything the BNC records about the speaker, kept as metadata (not in the prompt)."""
    g = s.findtext
    occupation = value(g("occupation"))
    student = bool(occupation and STUDENT.match(occupation))
    age = value(g("exactage"))
    rng = value(g("agerange"))
    nssec = value(g("nssec"))
    return {
        "age": int(age) if age and age.isdigit() else None,
        "age_range": rng.replace("_", "-") if rng else None,
        "gender": {"F": "female", "M": "male"}.get(g("gender") or ""),
        "nationality": value(g("nat")),
        "first_language": value(g("l1")),
        "accent": value(g("dialect_rep")),
        "lives_in": value(g("hab_city")),
        # The speaker's dialect area where given, else the town they live in.
        "region": REGIONS["dialect_l4"].get(g("dialect_l4") or "")
        or REGIONS["towns"].get((g("hab_city") or "").strip()),
        "education": EDQUAL.get(g("edqual") or ""),
        "occupation": "student" if student else occupation,
        "social_grade": None if student else value(g("socgrade")),
        "class": None if student else NSSEC.get(nssec or ""),
        "class_original": None if student or nssec not in NSSEC else f"nssec {nssec}",
    }


def split_of(speaker: str) -> str:
    h = int(hashlib.sha256(f"bnc:{speaker}".encode()).hexdigest(), 16)
    return "eval" if (h % 10_000) / 10_000 < HOLDOUT else "train"


def chunk(
    root: ET.Element,
    drops: Counter,
    target: Callable[[], int] = lambda: TARGET_WORDS,
    min_words: int = MIN_WORDS,
) -> list[dict]:
    """One speaker's stretches. `target` gives each stretch its word target and `min_words`
    the shortest kept; the defaults build the main rows, and scripts/voice_short_rows.py
    passes a random 10-60 target for the short pieces (voice-v6, rich, 7 Dec 2026)."""
    header = root.find("header")

    def head(tag: str) -> str:
        return " ".join(((header.findtext(tag) if header is not None else "") or "").split())

    # Fallback until the blanding pass supplies a topic for the stretch itself.
    context = "; ".join(
        x
        for x in (setting(head("rec_loc"), head("relationships")), first_topics(head("topics")))
        if x
    )
    speakers = {s.get("id"): s for s in root.iter("speaker")}
    turns = [(u.get("n"), u.get("who"), clean(u)) for u in root.iter("u")]
    rows = []
    for sid, s in speakers.items():
        p = unified(s)
        if p is None:
            drops["speaker under 18"] += 1
            continue
        meta = persona(s)
        row: dict | None = None
        pending: list[str] = []

        def close(sid: str = sid, p: dict = p, meta: dict = meta) -> None:
            nonlocal row
            if row is not None:
                text = " ".join(row["own"]).strip()
                n = len(words(text))
                if n < min_words:
                    drops[f"under {min_words} words"] += 1
                elif content_words(text) < MIN_CONTENT:
                    drops["backchannel only"] += 1
                else:
                    rows.append(
                        {
                            "source": "bnc",
                            "speaker_id": sid,
                            "conversation_id": root.get("id"),
                            "turns": f"{row['start']}-{row['end']}",
                            "wave": None,
                            "register": "spoken",
                            "context": context,
                            "topic": None,
                            "prior": "\n".join(cap_prior(row["prior"])),
                            "prior_uncapped_words": sum(
                                len(t.split(": ", 1)[-1].split()) for t in row["prior"]
                            ),
                            "persona": p,
                            "persona_source": meta,
                            "text": text,
                            "bland": None,
                            "split": split_of(sid),
                            "words": n,
                        }
                    )
            row = None

        for n, who, text in turns:
            pieces = [x.strip() for x in text.split(BREAK)]
            if who != sid:
                if row is not None:
                    if len(pieces) > 1:
                        close()  # an interruption inside someone else's turn ends the stretch
                        pending = []
                    elif pieces[0]:
                        pending.append(f"{who}: {pieces[0]}")
                continue
            for i, piece in enumerate(pieces):
                if i > 0:
                    close()
                    pending = []
                if not piece:
                    continue
                if row is None:
                    row = {"start": n, "end": n, "own": [], "prior": [], "target": target()}
                    pending = []
                row["prior"] += pending
                pending = []
                row["own"].append(piece)
                row["end"] = n
                if len(words(" ".join(row["own"]))) >= row["target"]:
                    close()
        close()
    return rows


def main() -> None:
    files = sorted((SRC / "untagged").glob("*.xml"))
    drops: Counter = Counter()
    rows: list[dict] = []
    for f in files:
        rows += chunk(ET.parse(f).getroot(), drops)
    # Fail the build on any bracketed token that is not a declared marker.
    found: Counter = Counter()
    for r in rows:
        for field in ("text", "prior"):
            for tok in re.findall(r"\S*\[[^\]]*\]\S*", r[field]):
                found[(field, tok)] += 1
    stray = {k: v for k, v in found.items() if k[1] not in MARKERS and k != ("prior", CUT)}
    if stray:
        raise SystemExit(f"undeclared bracketed tokens: {sorted(stray.items())[:20]}")
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "bnc_rows.jsonl").open("w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(
                json.dumps(
                    {k: v for k, v in r.items() if k not in ("words", "prior_uncapped_words")},
                    ensure_ascii=False,
                )
            )
            fh.write("\n")

    per = Counter(r["speaker_id"] for r in rows)
    speakers = {r["speaker_id"]: r["persona"] for r in rows}
    wc = [r["words"] for r in rows]
    q = statistics.quantiles(wc, n=20)
    cw = [len(r["context"].split()) for r in rows]

    def pw(r: dict) -> int:
        return sum(
            len(t.split(": ", 1)[-1].split()) for t in r["prior"].split("\n") if t != "[...]"
        )

    def dist(xs: list[float], fmt: str = "g") -> str:
        q = statistics.quantiles(xs, n=20)
        return (
            f"min {min(xs):{fmt}}, 5% {q[0]:{fmt}}, median {statistics.median(xs):{fmt}}, "
            f"95% {q[-1]:{fmt}}, max {max(xs):{fmt}}"
        )

    before = [r["prior_uncapped_words"] for r in rows]
    after = [pw(r) for r in rows]
    cut = sum(1 for r in rows if r["prior"].startswith("[...]"))
    ratio = [r["words"] / (len(r["context"].split()) + pw(r) + r["words"]) for r in rows]
    over = sum(1 for w in wc if w > 150)
    capped = sum(min(v, 200) for v in per.values())
    ev = {r["speaker_id"] for r in rows if r["split"] == "eval"}
    lines = [
        "# BNC2014 voice rows: report",
        "",
        f"- Conversations {len(files):,}; rows {len(rows):,}; speakers with rows {len(per)}",
        f"- Dropped: under 30 words {drops['under 30 words']:,}; "
        f"backchannel only {drops['backchannel only']:,}; "
        f"speakers under 18 (per recording) {drops['speaker under 18']:,}",
        "- Persona fields filled (speakers): "
        + "; ".join(
            f"{k} {sum(1 for q in speakers.values() if q[k]) / len(speakers):.0%}"
            for k in next(iter(speakers.values()))
        ),
        *(
            f"  - {k}: "
            + ", ".join(
                f"{v or 'blank'} {n}"
                for v, n in Counter(q[k] for q in speakers.values()).most_common()
            )
            for k in ("age_band", "education", "work", "region")
        ),
        f"- Rows per speaker: min {min(per.values())}, median {statistics.median(per.values()):g}, "
        f"max {max(per.values())}; after the 200 cap {capped:,} rows",
        f"- Speaker words per row: min {min(wc)}, 5% {q[0]:g}, median {statistics.median(wc):g}, "
        f"95% {q[-1]:g}, max {max(wc)}; over 150 words {over:,} ({over / len(wc):.1%})",
        f"- Rows with empty prior: {sum(1 for r in rows if not r['prior']):,}",
        f"- Prior words before the {PRIOR_CAP}-word cap: {dist(before)}",
        f"- Prior words after the cap: {dist(after)}",
        f"- Cap applied: {cut:,} rows ({cut / len(rows):.1%}); of these, nothing kept "
        f"{sum(1 for r in rows if r['prior'] == '[...]'):,}",
        f"- Text share of prompt words (context + prior + text): {dist(ratio, '.2f')}",
        "- Context words: "
        + ", ".join(
            f"{k} {v:g}"
            for k, v in zip(
                ["min", "median", "95%", "max"],
                [min(cw), statistics.median(cw), statistics.quantiles(cw, n=20)[-1], max(cw)],
                strict=True,
            )
        )
        + f"; no place found {sum(1 for r in rows if not any(r['context'].startswith(lbl) for _, lbl in PLACES)):,} rows",
        "- Markers (text / prior): "
        + "; ".join(
            f"{m} {found[('text', m)]:,} / {found[('prior', m)]:,}"
            for m in [*VOCAL.values(), *ANON.values(), ANON_OTHER, CUT]
        ),
        f"- Eval speakers {len(ev)} ({sum(1 for r in rows if r['split'] == 'eval'):,} rows)",
        "",
        "## Twenty random rows",
        "",
    ]
    rnd = random.Random(2026)
    for r in rnd.sample(rows, 20):
        p = r["persona"]
        who = ", ".join(str(v) for v in p.values() if v)
        lines += [
            f"### {r['conversation_id']} {r['speaker_id']} turns {r['turns']} ({r['words']} words)",
            f"Persona: {who}",
            f"Context: {r['context']}",
            "",
            "Prior:",
            "```",
            r["prior"] or "(none)",
            "```",
            "Text:",
            "```",
            r["text"],
            "```",
            "",
        ]
    (OUT / "bnc_report.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines[:9]))


if __name__ == "__main__":
    main()
