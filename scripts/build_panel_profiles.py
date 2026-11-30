"""Person profiles for melange from the Innovation Panel: survey answers plus experiments.

Design: `docs/UK_PANEL_SERIES.md`, Part 4 and Appendix A. A separate pipeline from the
training rows (rich, 30 Nov 2026): it reads the panel's own survey files directly and
READS the experiment answers from the checked builds in `data/processed/`, never
re-deriving what anyone was shown, so a profile and a training row cannot disagree
about the same person.

One profile per person, two files in gitignored `data/profiles/panel/`:

    ip_<hash>.json   the record the melange loader reads
    ip_<hash>.md     the same person written out to read

Survey answers: the most recent answer to each question within the five years up to
the person's latest wave, with its year, grouped by the questionnaire module's topic.
Only core modules are kept, so experiment modules, interview admin, contact details and
the proxy interview never enter. Don't-knows, refusals and unticked checklist boxes go.
Question wording is the questionnaire's own, from the wave's PDF; a variable with no
wording there (derived and admin variables) is left out, as is a fed-forward check
("since [ff_IntDate]"), whose yes or no means nothing outside the interview.

Experiments: every row the person has in any built `ukds_6849_*` experiment, each with
its experiment number, wave and year, approved topics and kind. The text every version
shares is stated once as `intro`; each version keeps only its own text, with the questions
asked under it and the person's answers. The answer instruction the training rows end with ("Only return ...")
is split off into `answer_format`.

Nothing here prints a respondent's values. `--n` builds that many people, chosen
deterministically: interviewed in the latest wave, spread from most experiments to fewest.

    uv run python scripts/build_panel_profiles.py --n 3
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import warnings
from collections import defaultdict
from functools import cache
from pathlib import Path

import pandas as pd
import yaml

from micromotives_datasets.persona.crosswalk import Crosswalk
from micromotives_datasets.persona.render import render as render_persona
from micromotives_datasets.schema import Persona
from micromotives_datasets.sources import spss

warnings.filterwarnings("ignore")

REPO = Path(__file__).resolve().parents[1]
RAW = REPO / "data" / "raw" / "ukds_6849"
STATA = RAW / "stata" / "stata13_se"
PDF = RAW / "mrdoc" / "pdf"
TEXT_CACHE = RAW / ".profile_text"
PROCESSED = REPO / "data" / "processed"
RECIPES = REPO / "recipes"
OUT = REPO / "data" / "profiles" / "panel"

WAVES = "abcdefghijklmnopq"
WAVE_NUM = {w: i for i, w in enumerate(WAVES, 1)}
YEAR = {i: 2007 + i for i in range(1, 18)}
WINDOW = 5  # years, up to and including the person's latest wave

# Questionnaire module (wave suffix stripped, lower case) -> topic. Modules not listed
# are left out: experiments, admin, contact details, proxy, youth.
TOPICS: dict[str, list[str]] = {
    "Background and identity": [
        "demographics",
        "initialconditions",
        "familybackground",
        "ethnicityandnationalidentity",
        "religion",
        "annualresidentialhistory",
        "nationalidentity",
    ],
    "Education": ["educationalaspirations", "annualeducationhistory", "studentloans"],
    "Health and wellbeing": [
        "disability",
        "annualhealthconditions",
        "healthconditionsall",
        "healthserviceuse",
        "scasf12",
        "scaghq",
        "scasatisfaction",
        "healthandcaring",
        "health",
    ],
    "Caring for others": ["caring", "caringearly", "caringlate"],
    "Partners and children": [
        "annualpartnershiphistory",
        "partnershiphistory",
        "currentpregnancies",
        "annualfertilityhistory",
        "fertilityhistory",
        "childcare",
        "parentsreturntowork",
    ],
    "Work": [
        "ownfirstjob",
        "annualemploymenthistory",
        "currentemployment",
        "employees",
        "selfemployment",
        "otherwork",
        "nonemployment",
        "jobsearch",
        "jobsatisfaction",
    ],
    "Money": ["benefits", "pensiondrawdown", "householdfinances", "pensions", "unearnedincome"],
    "Politics": [
        "politics",
        "scageneralelection",
        "scadevolvedelectionsscotland",
        "scadevolvedelectionswales",
        "scaeureferendum",
    ],
    "Young adults": ["youngadults", "scyoungadults", "scayoungadults"],
}
TOPIC_OF = {m: t for t, ms in TOPICS.items() for m in ms}

FACTS = {
    "Age": "dvage",
    "Sex": "sex",
    "Ethnicity": "racel_dv",
    "Region": "gor_dv",
    "Work": "jbstat",
    "Qualification": "hiqual_dv",
    "Marital status": "mastat_dv",
    "Children in household": "nchild_dv",
}
# Counts are written as numbers. nchild_dv labels 0 alone ("none in this hh"), which would
# otherwise make one person's count text and another's a digit.
COUNT_FACTS = {"Age", "Children in household"}
# Ethnic group is asked when a person joins, usually before the five-year window, so it is
# taken from the latest wave that records it in any year.
LIFETIME_FACTS = {"Ethnicity"}
# The persona block as the training rows carry it (recipes/ukds_6849_*.yaml persona_map):
# each fact's label from its own wave's file, harmonised by the crosswalk, rendered by the
# pipeline's renderer, then Wave and Year. Built by the same functions, so the profile
# reads exactly as the model saw this panel in training.
PERSONA_FIELD = {
    "Age": "age",
    "Sex": "sex",
    "Ethnicity": "ethnicity",
    "Region": "region",
    "Work": "employment",
    "Qualification": "education",
    "Marital status": "marital_status",
    "Children in household": "own_children_in_household",
}


@cache
def _crosswalk() -> Crosswalk:
    return Crosswalk.load()


def persona_text(raw: dict[str, str], wave: int) -> str:
    cw = _crosswalk()
    fields: dict = {}
    extra: dict[str, str] = {}
    known = set(Persona.model_fields) - {"extra"}
    for label, field in PERSONA_FIELD.items():
        if label not in raw:
            continue
        value = cw.apply(field, raw[label])
        if field == "age":
            fields[field] = int(float(value))
        elif field in known:
            fields[field] = value
        else:
            extra[field] = value
    extra["wave"] = str(wave)
    extra["year"] = str(YEAR[wave])
    return render_persona(Persona(**fields, extra=extra))


NON_ANSWER = re.compile(
    r"^(not mentioned|no(ne)? mentioned|not applicable|does not apply|inapplicable"
    r"|not selected|missing|not available|refused|don.?t know|proxy|only available for.*)$",
    re.I,
)
FILL = re.compile(r"\{[^}]*\}")


def module_base(module: str) -> str:
    return re.sub(r"_(ip|w)\d+(pilot)?$", "", module.lower())


# ── Questionnaire wording ────────────────────────────────────────────────────

HEAD_A = re.compile(r"^\s*Question:\s+([A-Za-z0-9_]+)\.([A-Za-z0-9_]+)\s*(?:\[\s*(.*?)\s*\])?")
HEAD_B = re.compile(
    r"^\s+([A-Za-z][A-Za-z0-9]*_(?:ip|w)\d+[A-Za-z]*)\.\s+([A-Za-z0-9_]+)\.\s+(.*\S)\s*$"
)
TEXT_STOP = re.compile(
    r"^\s*(Options|Use:|Label:|Mixed Mode|Question |Box\s*$|Hard Check|Soft Check|Display"
    r"|Universe|Type|Module:|Source|Version|Notes:|Scripting|Interviewer|Post-text|Pre-text"
    r"|Telephone Text|Web Text|Interview:|Responses|Help|Fills?\b|Ask |if \[|endif|Showcard"
    r"|Page \d+ of|End |Start\b|Question:|The date you have entered)",
)


SENTENCE_END = re.compile(r"(?<=[.!?:])\s+")


def questionnaire_text(wave: int) -> list[str]:
    TEXT_CACHE.mkdir(parents=True, exist_ok=True)
    cached = TEXT_CACHE / f"w{wave}.txt"
    if not cached.exists():
        pdfs = [
            p for p in sorted(PDF.glob(f"*wave_{wave}_questionnaire*.pdf")) if "lats" not in p.name
        ]
        if not pdfs:
            return []
        subprocess.run(["pdftotext", "-layout", str(pdfs[0]), str(cached)], check=True)
    return cached.read_text(encoding="utf-8", errors="replace").splitlines()


def wording(wave: int) -> dict[str, tuple[str, str]]:
    """Variable (lower case) -> (module base, question text) for one wave's questionnaire."""
    lines = questionnaire_text(wave)
    found: dict[str, tuple[str, str]] = {}
    i = 0
    while i < len(lines):
        m = HEAD_A.match(lines[i]) or HEAD_B.match(lines[i])
        if not m:
            i += 1
            continue
        module, var = m.group(1), m.group(2).lower()
        j, text = i + 1, ""
        while j < len(lines) and not (HEAD_A.match(lines[j]) or HEAD_B.match(lines[j])):
            s = lines[j].strip()
            if not text and (s.startswith("Text:") or s == "Text"):
                parts = [s.split(":", 1)[1].strip()] if ":" in s else []
                k = j + 1
                while k < len(lines) and not TEXT_STOP.match(lines[k]):
                    if lines[k].strip() and not HEAD_B.match(lines[k]):
                        parts.append(lines[k].strip())
                    k += 1
                text = re.sub(r"\s+", " ", " ".join(parts)).strip()
                j = k
                continue
            j += 1
        if var not in found:
            found[var] = (module_base(module), text)
        i = j
    return join_grid_stems(found)


ITEM_WORDS = 8  # a grid item ("Your house/flat.") is short and asks nothing itself


def is_item(text: str) -> bool:
    return bool(text) and "?" not in text and len(text.split()) <= ITEM_WORDS


def join_grid_stems(found: dict[str, tuple[str, str]]) -> dict[str, tuple[str, str]]:
    """Give each later item of a grid the stem its first item carries.

    The questionnaire prints a grid's stem once, on the first item, followed by that
    item's own label ("... aspects of your current situation. Your health."); later items
    carry only their label ("Your house/flat."). An item takes the stem of the nearest
    earlier variable in questionnaire order whose name shares its first five letters and
    whose text is a stem (longer than an item) followed by a short label. The words are the
    survey's own; an item with no such stem is left as it is.
    """
    order = list(found)
    # Page footers on the web questionnaires would otherwise split a label off its stem.
    found = {v: (m, SCRAP.sub("", t).strip()) for v, (m, t) in found.items()}
    out = dict(found)
    for n, var in enumerate(order):
        module, text = found[var]
        if not is_item(text):
            continue
        for prev in reversed(order[:n]):
            if prev[:5] != var[:5]:
                break
            head = found[prev][1]
            if is_item(head):
                continue
            parts = SENTENCE_END.split(head)
            stem = " ".join(parts[:-1])
            label = parts[-1]
            # The first label may end in a question mark ("Your occupation?").
            if (
                len(parts) > 1
                and len(label.split()) <= ITEM_WORDS
                and len(stem.split()) > ITEM_WORDS
            ):
                out[var] = (module, stem + " " + text)
            break
    return out


# Print scrap from the web-rendered questionnaires: "447 of 739 12/04/2022, 14:50 Ip14. ..."
# or "485 of 693 01-May-20, 04:01 PM Ip12. ...
# http://...", and a bare page number left at the end of a question.
SCRAP = re.compile(
    r"\b\d+ of \d+ (?:\d\d/\d\d/\d{4}|\d\d-[A-Za-z]{3}-\d\d), \d\d:\d\d(?: [AP]M)? .*?https?://\S+"
    r"|\s\d{1,4}$"
)
# A fed-forward check ("since [ff_IntDate]", "still [ff_jbsize] people?") confirms last
# year's answer; out of the interview its yes or no says nothing.
FED_FORWARD = re.compile(r"\[ff_|\{ff_", re.I)
# Confirmation and check screens read the person's own earlier answer back to them
# ("You said you spend [X] hours ..."), and an array screen lists their jobs. Neither
# is a question about them.
CHECK_SCREEN = re.compile(
    r"^(You said|You have said|We have your|\[Array)|\bEnd (CASI|Module)\b", re.I
)


def clean_question(text: str) -> str:
    """Drop the program's fill conditions and print scrap; keep the words."""
    text = SCRAP.sub("", FILL.sub("", text))
    return drop_repeated_tail(re.sub(r"\s+", " ", text).strip())


# Interviewer template the questionnaire fills at run time ("[TITLE] at [FIRM]",
# "{if MULTIJOBSTOTAL > 1?", "I I we", "child children", "on interview date"), and the
# program's own validation messages ("can't be greater than your current age", "Hard
# check", "//" comments). We cannot fill a template without guessing, so the question is
# left out.
TEMPLATE = re.compile(
    r"[\[\]{}]|//|\bSource (UKHLS|BHPS)\b|\bOptions \d|\bM issing\b|https?://|\bIp\d\d\.|\bI I\b|\bchild children\b|\binterview date\b|\b(hard|soft) check\b"
    r"|\b(can'?t|cannot) be (greater|earlier|later|more|less)\b",
    re.I,
)
# A value label that tells the interviewer what to do ("Write in age") is not an answer;
# the answer itself is in another variable.
INSTRUCTION = re.compile(
    r"^(write in|type in|enter|please (write|type|enter|specify)|specify)\b", re.I
)
WORD = re.compile(r"[\w']+")


def drop_repeated_tail(text: str) -> str:
    """Remove a closing run of four or more words that repeats the words just before it.

    pdftotext joins a question's two routed wordings: "Even though you may not want to
    move, do you expect you will move in the coming year Do you expect you will move in
    the coming year ?". The second copy is cut; nothing else is changed.
    """
    tokens = text.split()
    norm = [" ".join(WORD.findall(t.lower())) for t in tokens]
    for k in range(len(tokens) // 2, 3, -1):
        tail = [x for x in norm[-k:] if x]
        head = [x for x in norm[:-k] if x]
        if len(tail) < 4:
            continue
        if head[-len(tail) :] == tail:
            kept = " ".join(tokens[:-k]).rstrip(" ,")
            return kept + "?" if text.rstrip().endswith("?") and not kept.endswith("?") else kept
    return text


# The approved topics and kind of each experiment, kept by the service
# (micromotives-service docs/specs/topics-spec.md; approved by rich, 30 Nov 2026).
TOPIC_FILE = REPO.parent / "micromotives-service" / "data" / "topics" / "panel-experiments.json"
TOPIC_LABELS: dict[str, dict] = (
    {e["recipe"]: e for e in json.loads(TOPIC_FILE.read_text())["experiments"]}
    if TOPIC_FILE.exists()
    else {}
)


def split_intro(shown: list[str]) -> tuple[str | None, list[str]]:
    """The text every version shares, once, and what is left of each version.

    The shared part is the longest common run of whole sentences at the start, so a
    version's own text never begins mid-sentence. One version, or nothing shared, gives
    no intro and each version whole. Words are never changed, only divided.
    """
    if len(shown) < 2:
        return None, shown
    split = [SENTENCE_END.split(" ".join(t.split())) for t in shown]
    n = 0
    while all(len(x) > n + 1 for x in split) and len({x[n] for x in split}) == 1:
        n += 1
    if n == 0:
        return None, shown
    return " ".join(split[0][:n]), [" ".join(x[n:]) for x in split]


# ── People ──────────────────────────────────────────────────────────────────


def person_hash(pidp: int) -> str:
    """Same construction as every Innovation Panel build. Never the raw pidp."""
    return "ip_" + hashlib.sha256(f"ukds6849:{pidp}".encode()).hexdigest()[:12]


def experiment_rows() -> pd.DataFrame:
    frames = []
    for f in sorted(PROCESSED.glob("ukds_6849_*.parquet")):
        d = pd.read_parquet(
            f,
            columns=[
                "participant_id",
                "experiment",
                "condition",
                "outcome",
                "response",
                "task_num",
            ],
        )
        frames.append(d)
    rows = pd.concat(frames, ignore_index=True)
    rows["person"] = rows["participant_id"].str.split(":").str[-1]
    return rows


def experiment_meta() -> dict[str, dict]:
    meta = {}
    for f in sorted(RECIPES.glob("ukds_6849_*.yaml")):
        r = yaml.safe_load(f.read_text())
        title = " ".join(str(r["title"]).split())
        number = re.search(r"experiment (\d+\.\d+)", title)
        wave = re.search(r"\(wave (\d+)", title)
        short = re.sub(r"^.*?experiment \d+\.\d+:\s*", "", title)
        short = re.sub(r"\s*\(wave[^)]*\)\s*$", "", short)
        meta[r["experiment"]] = {
            "number": number.group(1) if number else None,
            "wave": int(wave.group(1)) if wave else None,
            "title": short,
        }
    return meta


def choose(rows: pd.DataFrame, latest: dict[str, int], n: int, least: int) -> list[str]:
    """People interviewed in the latest wave with at least `least` experiments, spread evenly
    from most experiments to fewest."""
    last = max(latest.values())
    per = rows.groupby("person")["experiment"].nunique()
    pool = sorted(
        (p for p in per.index if latest.get(p) == last and per[p] >= least),
        key=lambda p: (-per[p], p),
    )
    if n >= len(pool):
        return pool
    step = (len(pool) - 1) / max(n - 1, 1)
    return [pool[round(i * step)] for i in range(n)]


# ── Build ───────────────────────────────────────────────────────────────────


# Fact values are labelled from the latest wave's label set, so one code reads the same for
# everyone: older waves label some codes differently ("retired" against "Retired") or not
# at all (racel_dv in several waves). A code the latest wave lacks keeps its own wave's label.
_LATEST_LABELS: dict[str, dict] = {}


def fact_label(var: str, code: int, own: dict) -> str:
    if not _LATEST_LABELS:
        w = WAVES[-1]
        vl = pd.io.stata.StataReader(STATA / f"{w}_indresp_ip.dta").value_labels()
        _LATEST_LABELS.update({k[len(w) + 1 :]: v for k, v in vl.items() if k.startswith(f"{w}_")})
    latest = _LATEST_LABELS.get(var, {})
    return str(latest.get(code) or own.get(code) or code).strip()


def build(n: int, least: int, people: list[str] | None = None) -> list[dict]:
    files = {w: STATA / f"{w}_indresp_ip.dta" for w in WAVES}
    ids: dict[int, set[int]] = {}
    for w, f in files.items():
        ids[WAVE_NUM[w]] = set(
            pd.read_stata(f, columns=["pidp"], convert_categoricals=False)["pidp"].astype(int)
        )
    pid_of = {person_hash(p): p for s in ids.values() for p in s}
    latest = {h: max(k for k, s in ids.items() if p in s) for h, p in pid_of.items()}

    rows = experiment_rows()
    chosen = people if people is not None else choose(rows, latest, n, least)
    meta = experiment_meta()

    needed = {wv for h in chosen for wv in range(latest[h] - WINDOW + 1, latest[h] + 1)}
    survey: dict[str, dict[str, dict]] = defaultdict(dict)  # person -> var -> answer
    facts: dict[str, dict] = defaultdict(dict)
    raw: dict[str, dict[str, str]] = defaultdict(dict)  # person -> fact -> own-wave label
    for wv in sorted(WAVE_NUM.values()):  # oldest first; the window pass below overwrites
        w = WAVES[wv - 1]
        for label in sorted(LIFETIME_FACTS):
            col = f"{w}_{FACTS[label]}"
            reader = pd.io.stata.StataReader(files[w])
            if col not in reader.variable_labels():
                continue
            d = pd.read_stata(files[w], columns=["pidp", col], convert_categoricals=False)
            d = d[d["pidp"].astype(int).map(person_hash).isin(chosen) & (d[col] >= 0)]
            labels = pd.io.stata.StataReader(files[w]).value_labels().get(col, {})
            for pidp, code in zip(d["pidp"], d[col], strict=True):
                raw[person_hash(int(pidp))][label] = str(labels.get(int(code), int(code)))
                facts[person_hash(int(pidp))][label] = {
                    "value": fact_label(FACTS[label], int(code), labels),
                    "source": {"wave": wv, "year": YEAR[wv], "variable": FACTS[label]},
                }
    stats = defaultdict(int)
    for wv in sorted(needed):
        w = WAVES[wv - 1]
        words = wording(wv)
        ds = spss.read(files[w])
        df = ds.df
        df = df[df["pidp"].astype(int).map(person_hash).isin(chosen)]
        for _, row in df.iterrows():
            h = person_hash(int(row["pidp"]))
            if wv < latest[h] - WINDOW + 1:
                continue
            for label, var in FACTS.items():
                col = f"{w}_{var}"
                # Waves run oldest first, so each fact ends up from the most recent wave in
                # the window that records it (wave 17 leaves some people's age and sex empty).
                if col in df.columns:
                    num = pd.to_numeric(row[col], errors="coerce")
                    if not pd.isna(num) and num >= 0:
                        raw[h][label] = ds.label(col, row[col])
                        facts[h][label] = {
                            "value": (
                                str(int(num))
                                if label in COUNT_FACTS
                                else fact_label(var, int(num), ds.value_labels.get(col, {}))
                            ),
                            "source": {"wave": wv, "year": YEAR[wv], "variable": var},
                        }
            for col in df.columns:
                var = col[2:] if col.startswith(f"{w}_") else None
                if not var or var not in words:
                    continue
                base, text = words[var]
                topic = TOPIC_OF.get(base)
                if (
                    topic is None
                    or not text
                    or FED_FORWARD.search(text)
                    or CHECK_SCREEN.search(text.strip())
                    or TEMPLATE.search(text)
                ):
                    continue  # not a core module, no wording to show, or a fed-forward check
                num = pd.to_numeric(row[col], errors="coerce")
                if pd.isna(row[col]) or (not pd.isna(num) and num < 0):
                    continue
                answer = str(ds.label(col, row[col])).strip().rstrip(",")
                if not answer or NON_ANSWER.match(answer) or INSTRUCTION.match(answer):
                    continue
                levels = [v for k, v in ds.value_labels.get(col, {}).items() if k > 0]
                if len(levels) < 2 and re.fullmatch(r"no|none", answer, re.I):
                    continue  # an unticked checklist box
                question = clean_question(text)
                if len(question.split()) < 4:
                    continue  # a lead-in or grid label with no stem ("Are you...")
                prev = survey[h].get(var)
                if prev is None or prev["wave"] < wv:
                    survey[h][var] = {
                        "topic": topic,
                        "module": base,
                        "variable": var,
                        "question": question,
                        "answer": answer,
                        "wave": wv,
                        "year": YEAR[wv],
                    }
                    stats["answers"] += 1

    profiles = []
    for h in chosen:
        mine = rows[rows["person"] == h].sort_values(["experiment", "task_num"])
        experiments = []
        for exp, grp in mine.groupby("experiment", sort=False):
            m = meta.get(exp, {})
            versions: dict[str, list[dict]] = {}
            for _, r in grp.iterrows():
                q, _, fmt = str(r["outcome"]).partition(" Only return")
                versions.setdefault(str(r["condition"]), []).append(
                    {
                        "asked": q.strip(),
                        "answer_format": ("Only return" + fmt).strip() if fmt else None,
                        "answered": r["response"],
                    }
                )
            intro, varying = split_intro(list(versions))
            t = TOPIC_LABELS.get(exp, {})
            experiments.append(
                {
                    "experiment": exp,
                    "number": m.get("number"),
                    "title": m.get("title"),
                    "wave": m.get("wave"),
                    "year": YEAR.get(m.get("wave") or 0),
                    "kind": t.get("kind"),
                    "topics": t.get("topics"),
                    "intro": intro,
                    "versions": [
                        {"shown": v, "questions": qs}
                        for v, qs in zip(varying, versions.values(), strict=True)
                    ],
                }
            )
        experiments.sort(key=lambda e: (e["year"] or 0, e["experiment"]))
        answers = sorted(
            survey[h].values(),
            key=lambda a: (list(TOPICS).index(a["topic"]), a["module"], -a["year"]),
        )
        f = {label: facts[h][label] for label in FACTS if label in facts[h]}
        missing = [label for label in FACTS if label not in f]
        if missing:
            raise SystemExit(f"{h}: no wave in the window records {', '.join(missing)}")
        card = " · ".join(
            v
            for v in (
                f.get("Age", {}).get("value"),
                f.get("Region", {}).get("value"),
                f.get("Work", {}).get("value"),
                f.get("Marital status", {}).get("value"),
            )
            if v
        )
        profiles.append(
            {
                "version": 1,
                "personType": 3,
                "id": h,
                "name": f"Panel member {h}",
                "card": card,
                "source": "Understanding Society Innovation Panel, UKDS SN 6849",
                "waves": sorted(k for k, s in ids.items() if pid_of[h] in s),
                "latest_wave": latest[h],
                "window_years": WINDOW,
                "facts": f,
                "persona": persona_text(raw[h], latest[h]),
                "answers": answers,
                "experiments": experiments,
            }
        )
    return profiles


def render(p: dict) -> str:
    out = [
        f"# {p['name']}",
        "",
        p["card"],
        "",
        f"Source: {p['source']}. Waves: " + ", ".join(f"{w} ({YEAR[w]})" for w in p["waves"]),
        "",
        "## Persona",
        "",
        p["persona"],
        "",
        "## Facts",
        "",
    ]
    for k, v in p["facts"].items():
        out.append(f"- {k}: {v['value']} (wave {v['source']['wave']}, {v['source']['year']})")
    out += ["", f"## Survey answers (most recent within {p['window_years']} years)", ""]
    topic = None
    for a in p["answers"]:
        if a["topic"] != topic:
            topic = a["topic"]
            out += ["", f"### {topic}", ""]
        out.append(f"- {a['question']} → {a['answer']} ({a['year']})")
    out += ["", "## Experiments", ""]
    for e in p["experiments"]:
        tags = f"{e['kind']}; {', '.join(e['topics'] or [])}" if e.get("kind") else ""
        out += [
            f"### {e['title']} (experiment {e['number']}, wave {e['wave']}, {e['year']})"
            + (f" [{tags}]" if tags else ""),
            "",
        ]
        if e["intro"]:
            out += [f"Intro: {e['intro']}", ""]
        for i, v in enumerate(e["versions"], 1):
            label = f"Version {i}: " if len(e["versions"]) > 1 else "Shown: "
            out.append(f"- {label}{v['shown']}")
            for q in v["questions"]:
                out.append(f"  - Asked: {q['asked']}")
                if q["answer_format"]:
                    out.append(f"    Format: {q['answer_format']}")
                out.append(f"    Answered: {q['answered']}")
        out.append("")
    return "\n".join(out) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--n", type=int, default=3)
    ap.add_argument("--min-experiments", type=int, default=5)
    ap.add_argument(
        "--selection",
        type=Path,
        help="build exactly these people: a panel_selection.json from select_panel.py",
    )
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    people = (
        [p["id"] for p in json.loads(args.selection.read_text())["people"]]
        if args.selection
        else None
    )
    profiles = build(args.n, args.min_experiments, people)
    for p in profiles:
        (OUT / f"{p['id']}.json").write_text(json.dumps(p, indent=2, ensure_ascii=False))
        (OUT / f"{p['id']}.md").write_text(render(p))
    # Counts only: never a respondent's values.
    for p in profiles:
        print(
            f"{p['id']}: {len(p['answers'])} survey answers, "
            f"{len(p['experiments'])} experiments, "
            f"{sum(len(q) for e in p['experiments'] for q in (v['questions'] for v in e['versions']))} experiment answers"
        )
    print(f"written to {OUT}")


if __name__ == "__main__":
    main()
