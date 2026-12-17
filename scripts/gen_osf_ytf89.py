#!/usr/bin/env python3
"""Write the three osf_ytf89 image recipes: the UK samples of the climate intervention
tournament, one recipe per UK Qualtrics instrument.

    uv run python scripts/gen_osf_ytf89.py --prep        # fetch the pictures (live, else the Wayback Machine)
    uv run python scripts/gen_osf_ytf89.py --catalogue   # (re)write this study's images.json entries
    uv run python scripts/gen_osf_ytf89.py               # write the derived data files and the recipes
    uv run python scripts/gen_osf_ytf89.py --check       # exit 1 if any of them differs

Vlasceanu M, Doell KC, Bak-Coleman JB, ... Van Bavel JJ, "Addressing climate change with
behavioral science: A global intervention tournament in 63 countries", Science Advances 10,
eadj5778 (2024). Deposit: OSF ytf89 ("Climate Manylabs"), data CC0 (the OSF node's licence).
Fetched 17 Dec 2026 into data/raw/osf_ytf89/ (gitignored): READme.txt, ClimateManylabs_Data/
{codebook.xlsx, cleaned/data_countries.csv, raw/data_raw.csv, data_submission_survey/},
ClimateManylabs_QSF/uk_{1,2,3}.qsf, ClimateManylabs_Supplementary/ and ClimateManylabs_Code/.

WHICH UK SAMPLE USED WHICH INSTRUMENT. The data hold four UK teams (`teams` uk_1 .. uk_4 in the
cleaned file; `country` is "uk" for all four) and the deposit three UK .qsf files. Matched by
the instruments' own content and the collaborators' data-submission survey
(manylabsclimate_datasubmission.csv), not by the file numbers, which do not line up:
  - uk_1.qsf ("Many labs UK Birm", Ayoub Bouguettaya, Birmingham): teams uk_1 (MTurk) AND uk_3
    (Birmingham social-media / SONA sample, Mahmoud Elsherif). The instrument asks "Where did
    you get this survey? ... Prolific/MTurk / Via Reddit, Facebook, or other social media
    site" and carries the lift / quid UK-knowledge check that the uk_3 submission says
    "Dr Ayoub Bouguettaya introduced ... to ensure our sample was British". The adaptation
    overview (intervention_translation_and_adaptation_overview.xlsx) lists "UK_1, UK_3" on one
    line, with the same binding-moral-foundations note ("no picture at all"), which is what
    uk_1.qsf shows. Its "other comments" cell says "uk_1 and uk_4 used the same qsf"; uk_4's
    own line contradicts that ("picture type changed (no globe)"), as do the data, below.
  - uk_2.qsf ("UK Climate master survey MSI", Jo Cutler, Birmingham): team uk_2 (MSI panel,
    the only UK team with UserLanguage EN-GB).
  - uk_3.qsf ("Climate Action UK sample (ARU)", Sarah Gradidge, Anglia Ruskin, Prolific): team
    uk_4. Its education question has a sixth answer, "12-13 (up to college/sixth form)", code
    6, and the authors' cleaning (datapaper_cleaning.R) recodes Education.2 6 -> 3 for uk_4
    alone; its pictures are hosted on aruspsych.eu.qualtrics.com; uk_4's merge step renames
    "Debrief_timer" columns, the spelling this .qsf alone uses.
Recipe names follow the .qsf: osf_ytf89_uk1, osf_ytf89_uk2, osf_ytf89_uk3.

SAMPLE. The authors' cleaned file (data_countries.csv), filtered to the four UK teams: 1,975
people (uk_1 235, uk_2 952, uk_3 287, uk_4 501). Its exclusions are the authors' (consent,
preview rows, no condition, age outside 18-100, the two attention checks, and failing either
practice grid of the tree-planting task); the second attention check and the practice grids
come after the outcomes it would otherwise be odd to condition on, but they define the sample
the paper analyses and the deposit's cleaned data, so they are kept as the authors' rule.

THE DESIGN. `cond` 1-12, one intervention per person, drawn by the instrument's block
randomiser (FL_49, "evenly present" one of twelve embedded-data settings). Every person first
reads the "Climate Change Information Overview for all" page; the control group reads a
passage from Great Expectations BEFORE it, everyone else reads their intervention AFTER it
(the survey flow, FL_5 then FL_3 then FL_85 ...). Then three outcome blocks in a recorded random
order (FL_17_DO): climate beliefs, policy support, social-media sharing; then the tree-planting
task (WEPT); then, for control only, extra items; then an attention check and demographics.

PICTURES. Every arm's pictures are the <img> tags of its own instrument's blocks, in order.
Each is fetched by --prep from the URL in the .qsf; a URL that no longer serves a picture is
tried in the Wayback Machine at the capture nearest 15 Nov 2022 (the UK fieldwork ran October
to December 2022); for a LIVE picture on a non-Qualtrics host the 2022 capture is fetched too
and, where one exists and differs, the 2022 capture is used, being the nearer evidence of what
respondents saw. An arm with any picture neither source holds is NOT BUILT (CLAUDE.md, image
stimuli in hand: a picture study is built with its pictures or not at all). The fetch log
(data/raw/osf_ytf89/images/fetch_log.json) records each URL, its status and the copy used,
and the arms built are DERIVED from it and asserted equal to BUILT below:
  - negative emotions (3), effective collective action (5), letter to future generations (9):
    not built in any instrument. Each shows Qualtrics-library pictures that now return 404/400
    (negEmo_passage1/3/4, collectiveA_graphic1/4/13, FutGenTxt3) and that the Wayback Machine
    never captured.
  - psychological distance (7): built from uk_1.qsf only. uk_2.qsf and uk_3.qsf replace its
    two event pictures with a TIME heatwave photograph (rescued from a 3 Nov 2022 capture) and
    a US News / Reuters flood photograph that fails to load and was never captured.
  - system justification (6): built in all three. uk_1.qsf and uk_2.qsf take six of their
    twelve pictures from the Wayback Machine: four whose URLs no longer serve a picture
    (cornishmutual.co.uk, greatbritishmag.co.uk, theweek.co.uk, telegraph.co.uk; captured
    September to December 2022) and two whose URLs now serve a different file from the 2022
    capture (thetimes.co.uk, captured April 2022; istockphoto.com, August 2022).

CONDITION. Each arm's text is its blocks' words in order, word-for-word after typography
(HTML tags removed; line breaks kept; paragraphs and pages separated by a blank line),
`<image>` where each picture sat. Our words, all recorded in the notes, are only:
  - the joins of narration (CONVENTIONS, "Narrating what the respondent did"): "You were then
    asked:" before every question asked INSIDE an arm (an in-arm question is part of the
    manipulation; it is narrated as asked, never as answered; the person's own writing is
    never shown). A rating grid's items follow its stem, joined by "; ". Answer scales are
    not described.
  - in the work-together-norm arm, whose fifteen question pages each repeat the flyer above
    one slider, one join: "You were then asked these questions, each on its own page with the
    flyer above it:", then the fifteen questions, one per line.
DROPPED: every sentence saying when the page can be advanced ("You will be able to advance
the page shortly", "... after at least 3 minutes have passed", "After 20 seconds you will be
able to advance the page."), as survey mechanics (CONVENTIONS, "Sequence signposting"); the
page timers. Everything else on the arm's pages is kept, including "On the next page, please
write this letter.", which points at text in the same row.
FILLS (CONVENTIONS, "A per-respondent value the deposit does hold"):
  - pluralistic ignorance: "You estimated ${q://QID268/...}% of British people agree" prints
    the person's own slider answer, plurIg_Estimate_1, an integer 0-100 in the data.
  - psychological distance: "You said you think climate change will cause the following where
    you live: ${q://QID426/ChoiceGroup/SelectedChoices}" prints the impacts the person ticked,
    from `Q8..Geo` (comma-separated choice codes), as the choice labels of uk_1.qsf in the
    question's own (fixed) order, joined by ", " (Qualtrics pipes selected choices as a
    comma-separated list; the separator is typography, the words are the labels).
  - the sharing message ends "#ManyLabsClimate${e://Field/cond}": the person's own condition
    number, printed from `cond`.

OUTCOMES (each recipe, in this task order; each a separate row; earlier outcome blocks are
not narrated, as in osf_cfst2: they are measures, not treatment):
  0-3   Belief.in.CC_1/2/4/5: "Instructions: How accurate do you think these statements are?"
        then the statement; slider 0 "Not at all accurate" .. 100 "Extremely accurate".
  4-12  CC_policy_1/2/3/5/6/7/8/9/10: the block's instruction paragraph, then "I support..."
        and the item; slider 0 "Not at all", 50 "Moderately", 100 "Very much so"; its "Not
        Applicable" box is blank in the data and dropped.
  13    Share: the message, then "Are you willing to share this information (above) on your
        social media? If yes, please do it now, by copying and pasting the entire message."
        THREE answers, nominal, in the screen's order: 1 "Yes, I am willing to share this
        information.", 2 "I do not use social media.", 3 "I'm not willing to share that."
        (the data's authors' recode 1 / 2 / 0). "I do not use social media" is a real answer
        on the screen, not a non-answer, so it stays (CONVENTIONS, "Outcome types").
  14    WEPT: the number of the eight tree pages the person chose to complete, 0-8 (the
        authors' WEPTcc: the sum of WEPTkconfirm = yes; answering no ends the task). The
        question is the task's instruction screens word-for-word (the practice instruction,
        the tree-planting explanation, "It is up to you ...") and the first page's question,
        then OUR sentence "Your answer is how many of the 8 pages you chose to complete."
        The pictures on these screens cannot reach an outcome; each is replaced by one clause
        of OUR description, "(here the screen showed the Eden Reforestation Projects logo)" and
        "(here the screen showed a row of eight tree outlines, the first coloured in)"
        (CONVENTIONS, "Never invent stimulus text" and "A per-respondent fill the deposit does
        not hold": a clause of plain description in the form already used, said to be ours).
NOT BUILT as outcomes: Share2 (platforms, asked only of "yes"); the control group's extra
items (asked after the outcomes); the arms' own in-arm answers (part of the treatment);
PerceivedSciConsensu (asked after the outcomes, among the demographics); attention checks.

PERSONA, all asked at the END of the survey (demographics block): age (`Age`, typed), gender
(`Gender`: Male / Female / Non-binary/third gender/other; "Prefer not to say" blank;
one typed age, "19.6", is not a whole number and is left absent, never rounded),
education (`Education.2`, the instrument's labels; for uk_4 read from data_raw.csv, before the
authors' 6 -> 3 merge, which would otherwise put "12-13 (up to college/sixth form)" under
"14-16 (undergraduate university training)"), household income (`Income`, the instrument's
labels; "Prefer not to respond" blank). These are facts a treatment cannot move. NOT mapped:
Politics2 (political orientation sliders) and MacArthur_SES (subjective status), attitudes
asked after treatment; Indirect_SES (possessions; no persona field).

INDEPENDENT REFERENCE (tests/test_gen_osf_ytf89.py): the paper reports effects pooled over
countries, not per country, so the reference is the authors' own cleaned file and their own
outcome definitions (datapaper_figures_code.R: CCBelief_i = row mean of the four belief
items, Policy_i = row mean of the nine policy items, Share as recoded, WEPTcc = sum of the
eight confirms), reproduced per UK team and condition from the BUILT rows.

Jev (scripts/recipe_prep.py) was not run: a paid call (rich's cost rule), and every question
it asks is answered by the instrument: the assignment is the embedded field `cond` set by the
flow's randomiser, the persona questions are the demographics block's, and the non-answers are
the instrument's own "Prefer not to ..." options.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import subprocess
import sys
import urllib.parse
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_ytf89"
RAW = REPO / "data" / "raw" / STUDY_ID
QSF_DIR = RAW / "ClimateManylabs_QSF"
CLEAN_CSV = RAW / "ClimateManylabs_Data" / "cleaned" / "data_countries.csv"
RAW_CSV = RAW / "ClimateManylabs_Data" / "raw" / "data_raw.csv"
IMG_DIR = RAW / "images"
FETCH_LOG = IMG_DIR / "fetch_log.json"
RECIPE_DIR = REPO / "recipes" / "images"
CATALOG = REPO / "data" / "catalog" / "images.json"

LICENCE = (
    "Data CC0 1.0 (OSF ytf89, the project's stated licence). The pictures are third-party "
    "images the instruments embedded by URL (news sites, Wikimedia, stock libraries, the "
    "collaborators' Qualtrics libraries); each image entry names its host. Used privately "
    "for model training, never redistributed."
)

# recipe experiment -> (.qsf file, teams fielded with it)
VERSIONS: dict[str, tuple[str, tuple[str, ...]]] = {
    "uk1": ("uk_1.qsf", ("uk_1", "uk_3")),
    "uk2": ("uk_2.qsf", ("uk_2",)),
    "uk3": ("uk_3.qsf", ("uk_4",)),
}
TEAM_N = {"uk_1": 235, "uk_2": 952, "uk_3": 287, "uk_4": 501}

# cond -> (factor level, the flow's condName, the block's description prefix)
INTERVENTIONS: dict[int, tuple[str, str, str]] = {
    1: ("control", "Control", "1. Control Distracter"),
    2: ("work_together_norm", "Identity-Social-Norms-Intervention", "2. Identity-Social-Norms"),
    3: ("negative_emotions", "NegativeEmotions", "3. Negative-Emotion"),
    4: ("scientific_consensus", "SciConsens", "4. Scientific Consensus"),
    5: ("effective_collective_action", "CollectAction", "5. Collective Action"),
    6: ("system_justification", "SystemJust", "6. System Justification"),
    7: ("psychological_distance", "PsychDistance", "7. Decreasing Psychological Distance"),
    8: ("pluralistic_ignorance", "PluralIgnorance", "8. Correcting Pluralistic Ignorance"),
    9: ("letter_to_future_generations", "Letter2Future", "9. A Letter to Future Generations"),
    10: ("dynamic_social_norms", "DynamicNorm", "10. Dynamic Social Norms"),
    11: ("future_self_continuity", "FutureSelfCont", "11. Future Self-Continuity"),
    12: ("binding_moral_foundations", "BindingMoral", "12. A Binding Moral Foundations"),
}
OVERVIEW_BLOCK = "Climate Change Information Overview for all"

# The arms built per instrument. DERIVED from the fetch log and asserted equal to this.
BUILT: dict[str, tuple[int, ...]] = {
    "uk1": (1, 2, 4, 6, 7, 8, 10, 11, 12),
    "uk2": (1, 2, 4, 6, 8, 10, 11, 12),
    "uk3": (1, 2, 4, 6, 8, 10, 11, 12),
}

WAYBACK_AT = "20221115"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko)"


# ---------------------------------------------------------------------------
# Reading the instruments
# ---------------------------------------------------------------------------

_BLOCK_TAGS = r"(?:p|div|br|h[1-6]|li|ul|ol|table|tr|td|center)"
_IMG = re.compile(r"<img\b[^>]*?\bsrc\s*=\s*[\"']([^\"']+)[\"'][^>]*>", re.I)


def html_parts(s: str | None) -> list[tuple[str, str]]:
    """An HTML fragment as ("text", line) and ("img", url) parts, in screen order.

    Block tags end a line; inline tags (b, i, span, strong, a) vanish without a space, so
    "<b>much more quickly</b>, and" reads "much more quickly, and". Entities are decoded and
    runs of spaces (non-breaking ones included) collapse to one.
    """
    s = s or ""
    s = _IMG.sub(lambda m: f"\x00IMG:{html.unescape(m.group(1))}\x00", s)
    s = re.sub(rf"</?{_BLOCK_TAGS}\b[^>]*>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s).replace("\xa0", " ")
    out: list[tuple[str, str]] = []
    for part in s.split("\x00"):
        if part.startswith("IMG:"):
            out.append(("img", part[4:]))
            continue
        for line in part.split("\n"):
            line = re.sub(r"[ \t\r\u200b]+", " ", line).strip()
            if line:
                out.append(("text", line))
    return out


@cache
def qsf(version: str) -> dict[str, Any]:
    return json.loads((QSF_DIR / VERSIONS[version][0]).read_text())


@cache
def questions(version: str) -> dict[str, dict[str, Any]]:
    """QID -> question payload."""
    return {
        e["PrimaryAttribute"]: e["Payload"]
        for e in qsf(version)["SurveyElements"]
        if e["Element"] == "SQ"
    }


@cache
def blocks(version: str) -> dict[str, dict[str, Any]]:
    """Block description -> block."""
    payload = next(e for e in qsf(version)["SurveyElements"] if e["Element"] == "BL")["Payload"]
    listed = list(payload.values()) if isinstance(payload, dict) else payload
    return {b["Description"].replace("\xa0", " "): b for b in listed if "Description" in b}


def block(version: str, prefix: str) -> dict[str, Any]:
    found = [b for d, b in blocks(version).items() if d.startswith(prefix)]
    assert len(found) == 1, (version, prefix, len(found))
    return found[0]


def block_items(version: str, prefix: str) -> list[tuple[str, dict[str, Any]]]:
    """(kind, payload) for a block's displayed elements: 'page' breaks and non-timer questions."""
    out: list[tuple[str, dict[str, Any]]] = []
    qs = questions(version)
    for el in block(version, prefix)["BlockElements"]:
        if el["Type"] == "Page Break":
            out.append(("page", {}))
        elif el["Type"] == "Question":
            p = qs[el["QuestionID"]]
            if p["QuestionType"] != "Timing":
                out.append(("q", p))
    return out


def by_tag(version: str, tag: str) -> dict[str, Any]:
    found = [p for p in questions(version).values() if p.get("DataExportTag") == tag]
    assert len(found) == 1, (version, tag, len(found))
    return found[0]


def check_flow(version: str) -> None:
    """cond -> condName -> the block the flow branches to, as INTERVENTIONS says."""
    flow = next(e for e in qsf(version)["SurveyElements"] if e["Element"] == "FL")["Payload"]
    text = json.dumps(flow)
    names = dict(
        re.findall(r'"Field": "cond", [^}]*?"Value": "(\d+)"\}, \{[^}]*?"Value": "([^"]+)"', text)
    )
    for cond, (_, cond_name, prefix) in INTERVENTIONS.items():
        assert names.get(str(cond)) == cond_name, (version, cond, names.get(str(cond)))
        block(version, prefix)  # exists, exactly once


def arm_image_urls(version: str, cond: int) -> list[str]:
    urls = [u for kind, u in arm_parts_raw(version, cond) if kind == "img"]
    return urls


def arm_parts_raw(version: str, cond: int) -> list[tuple[str, str]]:
    """Every part shown in an arm's own blocks (control: the distracter; plus the overview)."""
    parts: list[tuple[str, str]] = []
    for prefix in (INTERVENTIONS[cond][2], OVERVIEW_BLOCK):
        for kind, p in block_items(version, prefix):
            if kind == "q":
                parts.extend(html_parts(p.get("QuestionText")))
    return parts


# ---------------------------------------------------------------------------
# Fetching the pictures (--prep)
# ---------------------------------------------------------------------------


def _curl(url: str, dest: Path) -> tuple[int, str]:
    r = subprocess.run(
        [
            "curl",
            "-sL",
            "--max-time",
            "90",
            "-A",
            UA,
            "-o",
            str(dest),
            "-w",
            "%{http_code} %{content_type}",
            url,
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    code, _, ctype = r.stdout.partition(" ")
    return (int(code) if code.isdigit() else 0), ctype


def _is_image(code: int, ctype: str, dest: Path) -> bool:
    return code == 200 and ctype.startswith("image/") and dest.exists() and dest.stat().st_size > 0


def _qualtrics(url: str) -> bool:
    return "qualtrics.com/CP/Graphic.php" in url


def _ext(ctype: str) -> str:
    return {"image/jpeg": "jpg", "image/png": "png", "image/gif": "gif", "image/webp": "webp"}[
        ctype.split(";")[0].strip()
    ]


def all_image_urls() -> dict[str, list[tuple[str, int]]]:
    """URL -> every (version, cond) showing it, over all twelve arms of every instrument."""
    out: dict[str, list[tuple[str, int]]] = {}
    for v in VERSIONS:
        for cond in INTERVENTIONS:
            for u in arm_image_urls(v, cond):
                out.setdefault(u, []).append((v, cond))
    return out


def prep() -> None:
    """Fetch every arm picture; write the fetch log. Network; run once, by hand."""
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    tmp = IMG_DIR / "_tmp"
    log: dict[str, Any] = {}
    for url in sorted(all_image_urls()):
        entry: dict[str, Any] = {"url": url}
        code, ctype = _curl(url, tmp)
        entry["live"] = code
        live_ok = _is_image(code, ctype, tmp)
        live_bytes = tmp.read_bytes() if live_ok else None
        live_type = ctype if live_ok else None
        wb_bytes = wb_type = None
        if not live_ok or not _qualtrics(url):
            wb = f"https://web.archive.org/web/{WAYBACK_AT}id_/{url}"
            code, ctype = _curl(wb, tmp)
            entry["wayback"] = code
            if _is_image(code, ctype, tmp):
                wb_bytes, wb_type = tmp.read_bytes(), ctype
                r = subprocess.run(
                    ["curl", "-sIL", "--max-time", "60", "-A", UA, wb],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                stamps = re.findall(r"web\.archive\.org/web/(\d{14})id_/", r.stdout)
                entry["wayback_capture"] = stamps[-1] if stamps else None
        if wb_bytes is not None and (live_bytes is None or wb_bytes != live_bytes):
            data, ctype, used = wb_bytes, wb_type, "wayback"
        elif live_bytes is not None:
            data, ctype, used = live_bytes, live_type, "live"
        else:
            entry["used"] = None
            log[url] = entry
            print(f"DEAD  {url}")
            continue
        assert ctype is not None
        digest = hashlib.sha256(data).hexdigest()
        name = f"{digest[:16]}.{_ext(ctype)}"
        (IMG_DIR / name).write_bytes(data)
        entry.update({"used": used, "file": name, "sha256": digest})
        if used == "wayback" and live_bytes is not None:
            entry["live_differs"] = True
        log[url] = entry
        print(f"{used:7} {name} {url}")
    tmp.unlink(missing_ok=True)
    FETCH_LOG.write_text(json.dumps(log, indent=2, sort_keys=True) + "\n")


@cache
def fetch_log() -> dict[str, dict[str, Any]]:
    return json.loads(FETCH_LOG.read_text())


def buildable(version: str, cond: int) -> bool:
    return all(fetch_log()[u]["used"] for u in arm_image_urls(version, cond))


def check_built() -> None:
    for v in VERSIONS:
        derived = tuple(c for c in INTERVENTIONS if buildable(v, c))
        assert derived == BUILT[v], (v, derived)


# ---------------------------------------------------------------------------
# Rendering the arms
# ---------------------------------------------------------------------------

IMAGE_MARKER = "<image>"
ASKED = "You were then asked:"  # ours
FLYER_JOIN = "You were then asked these questions, each on its own page with the flyer above it:"
OUR_WORDS = [ASKED, FLYER_JOIN]

# Sentences saying when the page can be advanced: survey mechanics, dropped.
_ADVANCE = re.compile(
    r"\s*(?:After \d+ seconds )?[Yy]ou will be able to (?:advance the page|proceed)\b[^.]*(?:\.|$)"
)
FILLS = {
    "${q://QID268/ChoiceNumericEntryValue/1}": "{{plurig_estimate}}",
    "${q://QID426/ChoiceGroup/SelectedChoices}": "{{impacts_selected}}",
    "${e://Field/cond}": "{{cond}}",
}

SHORT = {
    2: "worktogether",
    4: "consensus",
    6: "sysjust",
    7: "distance",
    8: "plurignorance",
    10: "dynamicnorm",
    12: "moral",
}


def _clean_line(line: str) -> str:
    line = _ADVANCE.sub("", line).strip()
    for piped, marker in FILLS.items():
        line = line.replace(piped, marker)
    return line


def item_lines(p: dict[str, Any], urls: list[str]) -> list[str]:
    """A display item's lines, `<image>` where a picture sat (its URL appended to `urls`)."""
    out: list[str] = []
    for kind, value in html_parts(p.get("QuestionText")):
        if kind == "img":
            urls.append(value)
            out.append(IMAGE_MARKER)
        else:
            line = _clean_line(value)
            if line:
                out.append(line)
    return out


def _options(p: dict[str, Any]) -> list[str]:
    ch = p.get("Choices") or {}
    order = p.get("ChoiceOrder") or list(ch)
    return [" ".join(t for k, t in html_parts(ch[str(k)]["Display"]) if k == "text") for k in order]


def asked(p: dict[str, Any], urls: list[str]) -> str:
    """An in-arm question, narrated as asked: the stem, then a grid's items or the options."""
    lines = item_lines(p, urls)
    assert lines and IMAGE_MARKER not in lines, p.get("DataExportTag")
    stem = " ".join(lines)
    kind = (p["QuestionType"], p.get("Selector"))
    opts = [o for o in _options(p) if o]
    if kind == ("MC", "MACOL") or (kind[0] == "Slider" and len(opts) > 1):
        stem += " " + "; ".join(opts)
    return f"{ASKED} {stem}"


def render_block(version: str, prefix: str) -> tuple[list[str], list[str]]:
    """(pages, picture URLs) of a block: display items as text, in-arm questions narrated."""
    pages: list[list[str]] = [[]]
    urls: list[str] = []
    for kind, p in block_items(version, prefix):
        if kind == "page":
            pages.append([])
        elif p["QuestionType"] == "DB":
            pages[-1].extend(item_lines(p, urls))
        else:
            pages[-1].append(asked(p, urls))
    return ["\n".join(pg) for pg in pages if pg], urls


def render_worktogether(version: str) -> tuple[list[str], list[str]]:
    """The flyer, then fifteen pages each repeating it above one slider: one join, the
    questions one per line. Asserted: every repeat page holds only the flyer."""
    items = [p for kind, p in block_items(version, INTERVENTIONS[2][2]) if kind == "q"]
    tags = [p["DataExportTag"] for p in items]
    assert tags[:3] == ["identity_intro", "identity_intro2", "identity_flyer"], tags
    urls: list[str] = []
    pages = [
        "\n".join(item_lines(items[0], urls)),
        "\n".join(item_lines(items[1], urls) + item_lines(items[2], urls)),
    ]
    assert urls and len(set(urls)) == 1
    flyer = urls[0]
    rest = items[3:]
    assert len(rest) == 30, len(rest)
    qs: list[str] = []
    for repeat, q in zip(rest[0::2], rest[1::2], strict=True):
        seen: list[str] = []
        assert item_lines(repeat, seen) == [IMAGE_MARKER] and seen == [flyer], repeat
        assert q["QuestionType"] == "Slider", q["DataExportTag"]
        qs.append(" ".join(item_lines(q, [])))
    pages.append(FLYER_JOIN + "\n" + "\n".join(qs))
    return pages, urls


def arm_render(version: str, cond: int) -> tuple[str, list[str]]:
    """The arm's full text and its picture URLs, in order."""
    overview, ov_urls = render_block(version, OVERVIEW_BLOCK)
    assert not ov_urls
    if cond == 1:
        distract, urls = render_block(version, INTERVENTIONS[1][2])
        pages = distract + overview
    else:
        if cond == 2:
            body, urls = render_worktogether(version)
        else:
            body, urls = render_block(version, INTERVENTIONS[cond][2])
        pages = overview + body
    text = "\n\n".join(pages)
    assert "advance" not in text.lower() and "${" not in text, (version, cond)
    assert text.count(IMAGE_MARKER) == len(urls)
    shown = arm_image_urls(version, cond)
    # the work-together flyer is shown on sixteen pages and cited once (render_worktogether)
    assert (urls == shown) if cond != 2 else (urls == shown[:1] == list(set(shown))), cond
    return text, urls


@cache
def image_ids() -> dict[str, str]:
    """URL -> image ID, named by the first built arm (instrument order) that shows it."""
    out: dict[str, str] = {}
    for v in VERSIONS:
        for cond in BUILT[v]:
            for k, u in enumerate(arm_render(v, cond)[1], 1):
                out.setdefault(u, f"{STUDY_ID}_{SHORT[cond]}_{v}_{k}")
    return out


def arms(version: str) -> list[dict[str, Any]]:
    out = []
    for num, cond in enumerate(BUILT[version]):
        text, urls = arm_render(version, cond)
        out.append(
            {
                "raw": cond,
                "condition_num": num,
                "factors": {"intervention": INTERVENTIONS[cond][0]},
                "text": text,
                "images": [image_ids()[u] for u in urls],
            }
        )
    return out


# ---------------------------------------------------------------------------
# Outcomes
# ---------------------------------------------------------------------------

BELIEF = ["1", "2", "4", "5"]
POLICY = ["1", "2", "3", "5", "6", "7", "8", "9", "10"]
SHARE_OPTIONS = {1: 1, 3: 2, 4: 3}  # the .qsf's choice id -> our code (the screen's order)
WEPT_PAGES = 8
LOGO = "(here the screen showed the Eden Reforestation Projects logo)"  # ours
TREES_1 = "(here the screen showed a row of eight tree outlines, the first coloured in)"  # ours
WEPT_ANSWER = "Your answer is how many of the 8 pages you chose to complete."  # ours


def _one(p: dict[str, Any]) -> str:
    lines = item_lines(p, [])
    assert IMAGE_MARKER not in lines
    return " ".join(lines)


def _label(s: str) -> str:
    return " ".join(t for k, t in html_parts(s) if k == "text")


def _slider_labels(p: dict[str, Any]) -> list[str]:
    labels = p["Labels"]
    return [_label(labels[k]["Display"]) for k in sorted((k for k in labels if k != "NA"), key=int)]


def _wept_text(version: str) -> str:
    def with_pictures(p: dict[str, Any], clauses: list[str]) -> str:
        urls: list[str] = []
        lines = item_lines(p, urls)
        assert lines.count(IMAGE_MARKER) == len(clauses), p["DataExportTag"]
        it = iter(clauses)
        return "\n".join(next(it) if ln == IMAGE_MARKER else ln for ln in lines)

    tree = by_tag(version, "WEPTtree Instruction")
    pages = [
        _one(by_tag(version, "Q30")) + "\n" + _one(by_tag(version, "WEPTdemo1")),
        with_pictures(tree, [LOGO]),
        _one(by_tag(version, "WEPT Instructions2")),
        with_pictures(by_tag(version, "WEPT1confirm"), [TREES_1]),
        WEPT_ANSWER,
    ]
    return "\n\n".join(pages)


def _enumerate(options: list[str]) -> str:
    return "; ".join(f'{i} means "{o}"' for i, o in enumerate(options, 1)) + "."


def outcomes(version: str) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    belief = by_tag(version, "Belief in CC")
    stem = _one(belief)
    lo, hi = _slider_labels(belief)
    for k in BELIEF:
        out.append(
            {
                "var": f"belief_{k}",
                "question": f"{stem} {_label(belief['Choices'][k]['Display'])}",
                "scale": {"min": 0, "max": 100, "min_label": lo, "max_label": hi},
                "response_recode": {i: i for i in range(101)},
            }
        )
    policy = by_tag(version, "CC_policy")
    instr = _one(by_tag(version, "Policy_instructions"))
    lo, mid, hi = _slider_labels(policy)
    for k in POLICY:
        out.append(
            {
                "var": f"policy_{k}",
                "question": f"{instr}\n\n{_one(policy)} {_label(policy['Choices'][k]['Display'])}",
                "scale": {"min": 0, "max": 100, "min_label": lo, "mid_label": mid, "max_label": hi},
                "response_recode": {i: i for i in range(101)},
            }
        )
    share = by_tag(version, "Share")
    opts = _options(share)
    assert [int(k) for k in (share.get("ChoiceOrder") or share["Choices"])] == list(SHARE_OPTIONS)
    out.append(
        {
            "var": "share",
            "question": f"{_one(by_tag(version, 'SocMed_txt'))}\n\n{_one(share)} {_enumerate(opts)}",
            "scale": {"min": 1, "max": 3, "nominal": True},
            "response_recode": {1: 1, 2: 2, 3: 3},
        }
    )
    out.append(
        {
            "var": "wept",
            "question": _wept_text(version),
            "scale": {"min": 0, "max": WEPT_PAGES},
            "response_recode": {i: i for i in range(WEPT_PAGES + 1)},
        }
    )
    for i, o in enumerate(out):
        o["task_num"] = i
    return [
        {k: o[k] for k in ("var", "task_num", "question", "scale", "response_recode")} for o in out
    ]


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------

GENDER = {1: "Male", 2: "Female", 4: "Non-binary/third gender/other"}  # 3 Prefer not to say
EDU_NA = {"Prefer not to answer"}
INCOME_NA = {"Prefer not to respond"}


@cache
def cleaned() -> pd.DataFrame:
    """The authors' cleaned file, UK teams only. Latin-1: other countries' free text is not
    UTF-8; every column read here is numeric or ASCII."""
    df = pd.read_csv(CLEAN_CSV, low_memory=False, encoding="latin-1")
    uk = df[df["teams"].astype(str).str.startswith("uk_")].reset_index(drop=True)
    assert (uk["country"] == "uk").all()
    numeric = (
        ["cond", "Age", "Gender", "Income", "Education.2", "Share", "plurIg_Estimate_1"]
        + [f"Belief.in.CC_{k}" for k in BELIEF]
        + [f"CC_policy_{k}" for k in POLICY]
        + [f"WEPT{i}confirm" for i in range(1, WEPT_PAGES + 1)]
    )
    for c in numeric:
        uk[c] = pd.to_numeric(uk[c])  # mixed-type columns in the all-country file
    assert uk["teams"].value_counts().to_dict() == TEAM_N
    assert uk["ResponseId"].is_unique
    return uk


@cache
def raw_uk() -> pd.DataFrame:
    df = pd.read_csv(RAW_CSV, low_memory=False, encoding="latin-1")
    uk = df[df["country"].astype(str).str.startswith("uk_")].copy()
    return uk.set_index("ResponseId")


def check_against_raw() -> None:
    """Every column built equals the merged raw file, apart from the authors' documented
    recodes (Share 3 -> 0, WEPT confirm 2 -> 0, uk_4 Education.2 6 -> 3)."""
    uk = cleaned()
    raw = raw_uk().loc[uk["ResponseId"]].reset_index()
    assert (raw["country"].values == uk["teams"].values).all()
    cols = (
        ["cond", "Age", "Gender", "Income", "plurIg_Estimate_1", "Q8..Geo"]
        + [f"Belief.in.CC_{k}" for k in BELIEF]
        + [f"CC_policy_{k}" for k in POLICY]
    )
    for c in cols:
        if c == "Q8..Geo":
            a, b = uk[c].fillna("").astype(str), raw[c].fillna("").astype(str)
            same = a == b
        else:
            x, y = pd.to_numeric(uk[c]), pd.to_numeric(raw[c])
            same = (x == y) | (x.isna() & y.isna())
        assert same.all(), (c, int((~same).sum()))
    share = raw["Share"].replace({3: 0})
    assert ((share == uk["Share"]) | (share.isna() & uk["Share"].isna())).all()
    for i in range(1, WEPT_PAGES + 1):
        r = raw[f"WEPT{i}confirm"].replace({2: 0})
        c = uk[f"WEPT{i}confirm"]
        assert ((r == c) | (r.isna() & c.isna())).all(), i
    edu = raw["Education.2"].where(~((raw["country"] == "uk_4") & (raw["Education.2"] == 6)), 3)
    assert ((edu == uk["Education.2"]) | (edu.isna() & uk["Education.2"].isna())).all()


def labels_of(version: str, tag: str) -> dict[int, str]:
    """Data code -> the instrument's label (codes are the .qsf's recode values where set)."""
    p = by_tag(version, tag)
    recode = p.get("RecodeValues") or {}
    return {int(recode.get(k, k)): _label(v["Display"]) for k, v in p["Choices"].items()}


def impact_labels() -> dict[int, str]:
    return {
        int(k): v
        for k, v in zip(
            by_tag("uk1", "Q8: Geo")["Choices"], _options(by_tag("uk1", "Q8: Geo")), strict=True
        )
    }


def wept_pages(df: pd.DataFrame) -> pd.Series:
    """Pages agreed to, the authors' WEPTcc; asserted to be a run of yeses then at most one no."""
    conf = df[[f"WEPT{i}confirm" for i in range(1, WEPT_PAGES + 1)]]
    for _, row in conf.iterrows():
        seq = list(row)
        n = 0
        while n < WEPT_PAGES and seq[n] == 1:
            n += 1
        rest = seq[n:]
        assert not rest or (rest[0] == 0 and all(pd.isna(x) for x in rest[1:])), seq
    return conf.fillna(0).sum(axis=1).astype(int)


def derive(version: str) -> pd.DataFrame:
    uk = cleaned()
    teams = VERSIONS[version][1]
    df = uk[uk["teams"].isin(teams) & uk["cond"].isin(BUILT[version])].reset_index(drop=True)
    out = pd.DataFrame({"participant_id": df["ResponseId"], "team": df["teams"]})
    out["cond"] = df["cond"].astype(int)
    for k in BELIEF:
        out[f"belief_{k}"] = df[f"Belief.in.CC_{k}"].astype("Int64")
    for k in POLICY:
        out[f"policy_{k}"] = df[f"CC_policy_{k}"].astype("Int64")
    out["share"] = df["Share"].map({1: 1, 2: 2, 0: 3}).astype("Int64")
    out["wept"] = wept_pages(df)
    est = df["plurIg_Estimate_1"]
    assert est[df["cond"] == 8].notna().all() and est[df["cond"] != 8].isna().all()
    out["plurig_estimate"] = est.astype("Int64")
    if version == "uk1":
        lab = impact_labels()
        sel = df["Q8..Geo"]
        assert sel[df["cond"] == 7].notna().all() and sel[df["cond"] != 7].isna().all()
        out["impacts_selected"] = sel.map(
            lambda s: (
                ", ".join(lab[int(c)] for c in sorted(int(x) for x in str(s).split(",")))
                if pd.notna(s)
                else None
            )
        )
    # persona
    age = df["Age"]
    assert age.dropna().between(18, 100).all()
    # One typed age is "19.6" (uk_4): not a whole number of years, left absent, never rounded.
    whole = age.where(age % 1 == 0)
    out["age"] = whole.astype("Int64")
    assert set(df["Gender"].dropna().astype(int)) <= {1, 2, 3, 4}
    out["gender"] = df["Gender"].map(lambda g: GENDER.get(int(g)) if pd.notna(g) else None)
    edu_codes = df["Education.2"]
    if version == "uk3":
        edu_codes = raw_uk().loc[df["ResponseId"], "Education.2"].reset_index(drop=True)
    edu = labels_of(version, "Education 2")
    out["education"] = edu_codes.map(lambda c: edu[int(c)] if pd.notna(c) else None)
    out.loc[out["education"].isin(EDU_NA), "education"] = None
    inc = labels_of(version, "Income (deciles)" if version == "uk1" else "Income")
    out["income"] = df["Income"].map(lambda c: inc[int(c)] if pd.notna(c) else None)
    out.loc[out["income"].isin(INCOME_NA), "income"] = None
    return out


# ---------------------------------------------------------------------------
# Recipes
# ---------------------------------------------------------------------------

PERSONA_MAP = {"age": "age", "gender": "gender", "education": "education", "income": "income"}

TITLES = {
    "uk1": "Climate intervention tournament, UK (Birmingham instrument): one of nine interventions "
    "or a control passage, then climate beliefs, policy support, sharing a climate message and "
    "a tree-planting effort task (MTurk and social-media samples, 2022)",
    "uk2": "Climate intervention tournament, UK (MSI panel instrument): one of eight interventions "
    "or a control passage, then climate beliefs, policy support, sharing a climate message and "
    "a tree-planting effort task (2022)",
    "uk3": "Climate intervention tournament, UK (Anglia Ruskin instrument): one of eight "
    "interventions or a control passage, then climate beliefs, policy support, sharing a climate "
    "message and a tree-planting effort task (Prolific sample, 2022)",
}

NOT_BUILT_REASON = {
    3: "negative emotions: Qualtrics-library pictures now 404/400 and never archived",
    5: "effective collective action: Qualtrics-library pictures now 404/400 and never archived",
    7: "psychological distance: this instrument's flood photograph (usnews.com / Reuters) fails "
    "to load and was never archived",
    9: "letter to future generations: its Qualtrics-library picture now 404 and never archived",
}


def notes(version: str) -> str:
    qfile, teams = VERSIONS[version]
    built = ", ".join(INTERVENTIONS[c][0] for c in BUILT[version])
    missing = "; ".join(NOT_BUILT_REASON[c] for c in INTERVENTIONS if c not in BUILT[version])
    parts = [
        'Vlasceanu M, Doell KC, ... Van Bavel JJ, "Addressing climate change with behavioral '
        'science: A global intervention tournament in 63 countries", Science Advances 10, '
        "eadj5778 (2024); OSF ytf89, data CC0.",
        "GENERATED by scripts/gen_osf_ytf89.py; every judgement is in its docstring.",
        f"INSTRUMENT {qfile}, fielded to UK team(s) {', '.join(teams)} (matched by the "
        "instruments' content and the collaborators' data-submission survey; the file numbers do "
        "not match the team numbers). Sample: the authors' cleaned file for these teams, "
        "people in the arms built.",
        f"ARMS BUILT: {built}. NOT BUILT (pictures not in hand): {missing}.",
        "CONDITION. The arm's pages word-for-word after typography, pictures as <image>, the "
        "'Climate Change Information Overview for all' page included (after the control "
        "passage, before every intervention, as the survey flow orders them). OUR words: "
        f"'{ASKED}' before each question asked inside an arm (narrated as asked, never "
        f"answered; written answers never shown) and, in the work-together arm, '{FLYER_JOIN}'. "
        "Dropped: every sentence saying when the page can be advanced. Fills: the person's own "
        "estimate in the pluralistic-ignorance feedback (plurIg_Estimate_1)"
        + (
            "; the impacts the person ticked, as the question's labels in its order joined by "
            "', ' (Q8..Geo)"
            if version == "uk1"
            else ""
        )
        + "; the condition number ending the sharing message's hashtag (cond).",
        "OUTCOMES (15, each its own row; earlier outcome blocks are not narrated): four "
        "climate-belief sliders and nine policy sliders (0-100; policy's Not Applicable box "
        "dropped), the sharing decision (three answers as on screen, 'I do not use social media' "
        "kept as an answer), and the tree-planting task: the instructions and the first page's "
        "question word-for-word, the two pictures replaced by OUR '(here the screen showed ...)' clauses, then "
        f"OUR sentence '{WEPT_ANSWER}' (0-8, the authors' WEPTcc).",
        "PERSONA, asked at the end of the survey: age, gender, education (the instrument's "
        "years-of-education labels"
        + ("; read from data_raw.csv before the authors' 6 -> 3 merge" if version == "uk3" else "")
        + "), household income (the instrument's bands). Not mapped: political orientation and "
        "subjective status (attitudes asked after treatment).",
        "REFERENCE: the authors' cleaned file and their outcome definitions (CCBelief_i, "
        "Policy_i, Share, WEPTcc) reproduced per team and condition from the built rows "
        "(tests/test_gen_osf_ytf89.py). The paper reports pooled effects only.",
    ]
    return "\n\n".join(parts)


def value_fills(version: str) -> dict[str, Any]:
    fills: dict[str, Any] = {
        "plurig_estimate": {"var": "plurig_estimate", "kind": "number", "format": "d"},
        "cond": {"var": "cond", "kind": "number", "format": "d"},
    }
    if version == "uk1":
        fills["impacts_selected"] = {"var": "impacts_selected", "kind": "text"}
    return fills


def recipe(version: str) -> dict[str, Any]:
    considered = {
        "Share2": "platforms posted to, asked only of those who said yes",
        "negEmo_introScale, negEmo_endScale, negEmo_cliThresh, negEmo_cliThreshTime": "inside "
        "the negative-emotions arm, not built",
        "identity_scale1-15, X1.5.Threshold, plurIg_Estimate_1, PsychDistanceText, "
        "futureSelf_letter, FutGenParagraph, Q8..Geo": "answers given inside an arm: part of its "
        "treatment, narrated as asked; the estimate and the ticked impacts are filled where the "
        "screen showed them back",
        "Trust_sci1 .. probe_CPoll_1": "the control group's extra items, asked after the outcomes",
        "PerceivedSciConsensu_1, Politics2, MacArthur_SES, Indirect_SES": "asked after treatment, "
        "among the demographics",
        "FL_17_DO": "the order of the three outcome blocks, recorded; each outcome is its own row "
        "and earlier blocks are not narrated",
    }
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": version,
        "title": TITLES[version],
        "data_file": f"{STUDY_ID}_{version}.csv",
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "participant_id",
        "notes": notes(version),
        "condition": {
            "source_var": "cond",
            "factors": ["intervention"],
            "considered_and_rejected": considered,
            "arms": arms(version),
        },
        "outcomes": outcomes(version),
        "response_recode": {i: i for i in range(101)},
        "missing_codes": [],
        "persona_map": PERSONA_MAP,
        "persona_missing": {},
        "value_fills": value_fills(version),
    }


class _Dumper(yaml.SafeDumper):
    pass


def dump(r: dict[str, Any]) -> str:
    return yaml.dump(r, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100)


# ---------------------------------------------------------------------------
# Image catalogue
# ---------------------------------------------------------------------------

# id -> (words printed in the picture, word-for-word, or None; what it shows, in our words)
_CREDIT = "a photographer's credit in tiny letters in one corner is not transcribed"
IMAGE_TEXT: dict[str, tuple[str | None, str]] = {
    "osf_ytf89_worktogether_uk1_1": (
        "Let's Do It Together / WE NEED TO REDUCE OUR CARBON FOOTPRINT. / A majority of "
        "people are taking steps to reduce their carbon footprint. / Here's what you can do to "
        "make a difference: / support policies aimed at reducing greenhouse gasses / share "
        "climate change information on social media / donate to tree planting organizations / "
        "Please reduce your carbon footprint. / Join in!",
        "A round black-and-white flyer. Across the top, black silhouettes of four standing "
        "people alternate with three small globes; below them the headline, two sentences in "
        "bold, the three suggested actions as an italic bulleted list, a closing line and "
        "'Join in!' in large bold type.",
    ),
    "osf_ytf89_consensus_uk1_1": (
        "99%",
        "A pie chart that is almost entirely blue, with a thin grey sliver at the top and "
        "'99%' in white in the middle.",
    ),
    "osf_ytf89_sysjust_uk1_1": (
        None,
        "A wide view across a college quadrangle under a blue sky with white clouds: striped "
        "lawns, gravel paths, a stone fountain house in the middle, and old stone buildings "
        "with towers and a clock; a few people walking.",
    ),
    "osf_ytf89_sysjust_uk1_2": (
        None,
        "A cyclist riding towards the camera on a narrow winding road through a steep green "
        "valley with rocky outcrops; a white van far behind.",
    ),
    "osf_ytf89_sysjust_uk1_3": (
        None,
        "People walking along an old stone city wall towards a large Gothic cathedral with "
        "twin towers; red-brick buildings, a street with buses and traffic below.",
    ),
    "osf_ytf89_sysjust_uk1_4": (
        None,
        "Round hay bales on a green meadow above a lake, with trees, fields and a low wooded "
        "horizon beyond.",
    ),
    "osf_ytf89_sysjust_uk1_5": (
        None,
        "A bicycle leaning against a birch tree at the edge of a meadow, the low sun shining "
        "through the leaves, a dirt path and woodland behind.",
    ),
    "osf_ytf89_sysjust_uk1_6": (
        None,
        "Two surfers in wetsuits carrying surfboards across a wide wet sandy beach towards the "
        "sea, with a rocky outcrop flying a small flag and a blue sky with streaked clouds.",
    ),
    "osf_ytf89_sysjust_uk1_7": (
        None,
        "The Union flag flying from a white flagpole against a blue sky.",
    ),
    "osf_ytf89_sysjust_uk1_8": (
        None,
        "A crowded street party on a terraced residential street hung with Union flags and "
        "red, white and blue bunting; gazebos, adults and children in costume. A car's number "
        "plate and a small shop sign are visible and not transcribed.",
    ),
    "osf_ytf89_sysjust_uk1_9": (
        None,
        "A large white tent-like roof on tall yellow masts, torn open in long strips that hang "
        "down over the building's glass front; picnic tables on a small lawn below.",
    ),
    "osf_ytf89_sysjust_uk1_10": (
        None,
        "An aerial view of a house engulfed in flames, its roof burnt through, with thick "
        "smoke drifting over neighbouring houses.",
    ),
    "osf_ytf89_sysjust_uk1_11": (
        None,
        "A sunlit mountain valley with steep green peaks, golden grass and purple heather in "
        "the foreground, the sun low behind the ridge.",
    ),
    "osf_ytf89_sysjust_uk1_12": (
        None,
        "A family of six, grandparents, parents and two children, walking away from the camera "
        "across dry grassy hills towards a lake and distant hills in evening light.",
    ),
    "osf_ytf89_distance_uk1_1": (
        None,
        "Billowing dark smoke, lit orange, rising from a tall chimney over an industrial plant "
        "against a brownish sky.",
    ),
    "osf_ytf89_distance_uk1_2": (
        None,
        "At night, a pickup truck with its rear lights on, stopped on a road facing a hillside "
        "on fire, with glowing embers and red smoke.",
    ),
    "osf_ytf89_distance_uk1_3": (
        None,
        "Static caravans smashed apart on a holiday park, walls and roofs torn off and debris "
        "strewn across the grass, intact caravans behind.",
    ),
    "osf_ytf89_distance_uk1_4": (
        "TIME IS RUNNING OUT!",
        "A woman seen from behind at an outdoor protest, wearing a hand-drawn placard on her "
        "back showing the Earth with a lit fuse and the words of the placard; a crowd and a "
        "Gothic cathedral in the background.",
    ),
    "osf_ytf89_distance_uk1_5": (
        None,
        "Close-up of dry, deeply cracked earth.",
    ),
    "osf_ytf89_plurignorance_uk1_1": (
        "UK Survey results / 81% / agree",
        "A pie chart, mostly blue with a red slice of about a fifth; the blue part is "
        "labelled '81%' with a line to the word 'agree'; the title at the top left.",
    ),
    "osf_ytf89_dynamicnorm_uk1_1": (
        "90 / 60 / 30 / France / Spain / Mexico / Germany / Kenya / UK / Canada / Australia / "
        "US / South Africa / Poland / Average / 2018 / 2013 / Source: Pew Research Center, "
        "Spring 2018 & 2013 Global Attitudes Surveys",
        "A dot chart with a vertical axis marked 30, 60 and 90: for each of eleven countries "
        "and their average, a blue dot (2013) joined by an upward arrow to a higher orange dot "
        "(2018); the legend at the right, the source in small grey type below.",
    ),
    "osf_ytf89_plurignorance_uk2_1": (
        "81% / Agree",
        "A pie chart, dark navy with a lighter grey-blue slice of about a fifth; '81% Agree' "
        "in white bold type on the navy part.",
    ),
    "osf_ytf89_moral_uk2_1": (
        None,
        "A black silhouette of a person standing on top of a globe (Europe and Africa facing "
        "the viewer), holding up a waving Union flag, on a white background.",
    ),
    "osf_ytf89_sysjust_uk3_1": (
        None,
        "Looking up at a Union flag and a dark banner hanging from poles on an old brick "
        "building, an ornate street lamp and a glass canopy below, a pale sky.",
    ),
    "osf_ytf89_sysjust_uk3_2": (
        None,
        "A walker on a grassy ridge path below a dark rocky crag, with a range of steep rocky "
        "mountains and green valleys beyond under a blue sky; " + _CREDIT + ".",
    ),
    "osf_ytf89_sysjust_uk3_3": (
        None,
        "A view down over a city river at low tide, with steep wooded banks, a road and "
        "buildings along one side and the city spreading behind, in muted colours.",
    ),
    "osf_ytf89_sysjust_uk3_4": (
        None,
        "A harvested field dotted with round hay bales under a wide blue sky with clouds.",
    ),
    "osf_ytf89_sysjust_uk3_6": (
        None,
        "People sitting on a sandy beach, a surfer walking to the waves, the sea and breakers "
        "under a clear sky.",
    ),
    "osf_ytf89_sysjust_uk3_7": (
        None,
        "The Union flag flying from a pole against a pale blue sky with clouds.",
    ),
    "osf_ytf89_sysjust_uk3_8": (
        None,
        "Mounted soldiers in ceremonial uniform, with plumed helmets and one bearskin, riding "
        "towards the camera along a wide avenue hung with Union flags, a palace and a gilded "
        "monument behind; " + _CREDIT + ".",
    ),
    "osf_ytf89_sysjust_uk3_9": (
        None,
        "A riverside street of old brick buildings flooded, the water up to the ground floors, "
        "a bare tree and a bridge in the distance, in low winter sun.",
    ),
    "osf_ytf89_sysjust_uk3_10": (
        None,
        "A large tree split apart, a massive limb torn away to show pale splintered wood, bare "
        "branches and water behind.",
    ),
    "osf_ytf89_sysjust_uk3_11": (
        None,
        "A reservoir in front of green hills with fields, hedges and woodland under a blue sky "
        "with clouds.",
    ),
    "osf_ytf89_sysjust_uk3_12": (
        None,
        "Four young people with arms outstretched hugging the trunk of a very large tree in a "
        "woodland in winter.",
    ),
    "osf_ytf89_plurignorance_uk3_1": (
        "81% / Agree",
        "A pie chart, dark navy with a lighter grey-blue slice of about a fifth; '81% Agree' "
        "in white bold type on the navy part.",
    ),
    "osf_ytf89_moral_uk3_1": (
        None,
        "A Union flag flying from a white flagpole on top of an ornate white building, against "
        "a deep blue sky.",
    ),
}


def catalogue_entries() -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    log = fetch_log()
    for url, iid in image_ids().items():
        e = log[url]
        f = IMG_DIR / e["file"]
        if e["used"] == "wayback":
            how = (
                f"the Wayback Machine's capture of {e.get('wayback_capture')} "
                f"(web.archive.org/web/{e.get('wayback_capture')}id_/{url})"
                + (", which differs from what the URL serves now" if e.get("live_differs") else "")
            )
        else:
            how = "fetched live on 17 Dec 2026"
        users = sorted(
            {VERSIONS[v][0] for v in VERSIONS for c in BUILT[v] if url in arm_render(v, c)[1]}
        )
        text, desc = IMAGE_TEXT[iid]
        entry: dict[str, Any] = {
            "file": str(f.relative_to(REPO / "data")),
            "sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
            "source": f"{url}, embedded in {', '.join(users)} (OSF ytf89, ClimateManylabs_QSF); {how}.",
            "licence": "Third-party picture embedded by URL in the instrument; host: "
            f"{urllib.parse.urlparse(url).netloc}. Not redistributed.",
            "description": desc,
        }
        if text is not None:
            entry["text_in_image"] = text
        out[iid] = entry
    return out


def write_catalogue() -> None:
    current = json.loads(CATALOG.read_text())
    current.update(catalogue_entries())
    CATALOG.write_text(json.dumps(current, indent=2, ensure_ascii=False))


def catalogue_matches() -> bool:
    current = json.loads(CATALOG.read_text())
    return all(current.get(k) == v for k, v in catalogue_entries().items())


# ---------------------------------------------------------------------------


def outputs() -> dict[Path, str]:
    check_built()
    check_against_raw()
    files: dict[Path, str] = {}
    for v in VERSIONS:
        files[RAW / f"{STUDY_ID}_{v}.csv"] = derive(v).to_csv(index=False)
        files[RECIPE_DIR / f"{STUDY_ID}_{v}.yaml"] = dump(recipe(v))
    return files


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="fetch the pictures")
    ap.add_argument("--check", action="store_true", help="exit 1 if any output differs")
    ap.add_argument("--catalogue", action="store_true", help="write images.json entries")
    args = ap.parse_args()
    for v in VERSIONS:
        check_flow(v)
    if args.prep:
        prep()
        return 0
    if args.catalogue:
        write_catalogue()
        print(f"updated {CATALOG.relative_to(REPO)} ({len(image_ids())} {STUDY_ID} entries)")
        return 0
    files = outputs()
    if args.check:
        bad = [p for p, text in files.items() if not p.exists() or p.read_text() != text]
        if not catalogue_matches():
            bad.append(CATALOG)
        for p in bad:
            print(f"DIFFERS: {p.relative_to(REPO)}")
        return 1 if bad else 0
    for p, text in files.items():
        p.write_text(text)
        print(f"wrote {p.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
