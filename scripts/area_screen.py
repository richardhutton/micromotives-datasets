#!/usr/bin/env python3
"""Ask Jev which area (social, pricing, consumer) each UNBUILT candidate belongs to.

rich (10 Dec 2026) wants more pricing and consumer studies, and asked whether the
sources were drained. They were not: the text tracker's unbuilt candidates carry no
area, and most ResearchBox boxes are crawled titles nobody has read. This puts one
Choice to Jev per candidate, with the three areas defined as in
data/catalog/experiment_areas.json, so the reading queue can start with pricing and
consumer. Every candidate is asked, never a keyword-filtered subset (CLAUDE.md:
never filter Jev's answers through the heuristic it exists to beat).

Nothing here decides a build. The verdict orders the queue; reading the materials
and the UK check still come first (CLAUDE.md, "Never auto-accept").

Only titles and public descriptions go on the wire, never data.

    source ~/.bash_profile && uv run python scripts/area_screen.py
    uv run python scripts/area_screen.py --report

Output: data/catalog/area_screen.json (tracked; metadata only).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

REPO = Path(__file__).resolve().parents[1]
CAT = REPO / "data" / "catalog"
OUT = CAT / "area_screen.json"
NEW_BOXES = CAT / "researchbox_sweep.json"

# Worded from experiment_areas.json's own definitions (rich, 24 Nov 2026).
AREAS = {
    "pricing": (
        "what is varied is a price, fee, discount, promotion, payment method or schedule, "
        "or how a price is shown (a conjoint with a price attribute counts)"
    ),
    "consumer": (
        "people as shoppers or customers when price is not varied: product, menu and pack "
        "labels, badges, ratings, recommendations, adverts, shops, delivery, a company's conduct"
    ),
    "social": (
        "everything else: politics, health, moral judgement, work and family, public "
        "campaigns not attached to a product"
    ),
}


# The topics rich wanted more of (10 Dec 2026), asked as a second, independent Choice.
TOPICS = {
    "message_testing": "two or more wordings of the same email, letter, headline or advert compared",
    "charity": "charity, donation or fundraising appeals; what makes people give",
    "money": "personal finance: pensions, savings, insurance, loans, credit, fees, payment methods",
    "work_hiring": "jobs and workplaces: job adverts, hiring, CVs, pay, managers' messages",
    "energy_transport_sustainability": (
        "energy use, transport, electric vehicles, flying, eco-labels, sustainable choices"
    ),
    "ai_tech_trust": "trust in AI, algorithms, chatbots or technology versus humans",
    "news_misinformation": "news headlines, misinformation, fact-checks, sharing news",
}

ZENODO = CAT / "zenodo_sweep.json"
RANDOMISED = {"survey_experiment", "conjoint", "list_experiment"}


def candidates() -> list[dict]:
    out = []
    for r in json.loads((CAT / "experiment_list.json").read_text())["rows"]:
        if r["status"] != "Built" and r["source"] != "ResearchBox":
            out.append(
                {
                    "key": f"text:{r['id']}",
                    "source": r["source"],
                    "title": r["title"],
                    "description": r.get("description") or "",
                }
            )
    listed = {r["box"] for r in json.loads((CAT / "researchbox_list.json").read_text())["rows"]}
    for r in json.loads((CAT / "researchbox_list.json").read_text())["rows"]:
        if r["status"] == "Needs checking":
            out.append(
                {
                    "key": f"RB{r['box']}",
                    "source": "ResearchBox",
                    "title": r["title"],
                    "description": "",
                }
            )
    for box, r in json.loads(NEW_BOXES.read_text()).items():
        if int(box) not in listed:
            out.append(
                {"key": f"RB{box}", "source": "ResearchBox", "title": r["title"], "description": ""}
            )
    for k, r in json.loads(ZENODO.read_text())["records"].items():
        if r.get("screen", {}).get("design", {}).get("value") in RANDOMISED:
            out.append(
                {
                    "key": f"zenodo:{k}",
                    "source": "Zenodo",
                    "title": r["title"],
                    "description": r["description"],
                    "uk_sample": r["screen"]["uk_sample"]["value"],
                }
            )
    return out


def screen() -> None:
    from micromotives_datasets import jev

    done = json.loads(OUT.read_text())["verdicts"] if OUT.exists() else {}
    todo = [
        c
        for c in candidates()
        if done.get(c["key"], {}).get("title") != c["title"] or "topic" not in done[c["key"]]
    ]
    print(f"{len(todo)} to ask")
    cli = jev.client("researchbox+tess+ukds+dataverse+zenodo+del")
    for i, c in enumerate(todo, 1):
        old = done.get(c["key"], {})
        if old.get("title") != c["title"] or "area" not in old:
            v = jev.categorise_experiment(
                cli, c["title"], c["description"][:1500], tuple(AREAS), tuple(AREAS.values())
            )
            old = {
                "source": c["source"],
                "title": c["title"],
                "area": v.value,
                "confidence": round(v.confidence, 3),
                "runner_up": v.runners_up[0][0] if v.runners_up else None,
            }
        tp = jev.categorise_experiment(
            cli, c["title"], c["description"][:1500], tuple(TOPICS), tuple(TOPICS.values())
        )
        old["topic"] = tp.value
        old["topic_confidence"] = round(tp.confidence, 3)
        if "uk_sample" in c:
            old["uk_sample"] = c["uk_sample"]
        done[c["key"]] = old
        if i % 25 == 0 or i == len(todo):
            write(done)
            print(f"  {i}/{len(todo)}", flush=True)
    report(done)


def write(done: dict) -> None:
    OUT.write_text(
        json.dumps(
            {
                "_about": __doc__.strip().splitlines()[0],
                "areas": AREAS,
                "topics": TOPICS,
                "verdicts": done,
            },
            indent=1,
            ensure_ascii=False,
        )
        + "\n"
    )


def report(done: dict) -> None:
    from collections import Counter

    print(Counter((v["source"] == "ResearchBox", v["area"]) for v in done.values()))
    for area in ("pricing", "consumer"):
        rows = sorted(
            (v for v in done.values() if v["area"] == area), key=lambda v: -v["confidence"]
        )
        print(f"\n{area}: {len(rows)}")
        for k, v in sorted(done.items(), key=lambda kv: -kv[1]["confidence"]):
            if v["area"] == area:
                flag = "REVIEW" if v["confidence"] < 0.85 else "ok    "
                print(
                    f"  {flag} {v['confidence']:.2f} {k:>14} {v['source'][:12]:12} {v['title'][:80]}"
                )


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--report", action="store_true")
    if ap.parse_args().report:
        report(json.loads(OUT.read_text())["verdicts"])
    else:
        screen()


if __name__ == "__main__":
    main()
