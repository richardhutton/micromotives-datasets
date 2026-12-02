"""The blanding pass for BNC voice rows: a plain-English version of each speaker stretch,
plus its topic, then Jev's meaning check (docs/VOICE_DATASET_SPEC.md, Step 5).

    source ~/.bash_profile && uv run scripts/voice_bland.py --pilot 50

Pilot mode (approved, under $1): a fixed random sample of train rows from
data/processed/voice/bnc_selected.jsonl, one direct call each to Claude Haiku 5.5 with
`PLAIN_INSTRUCTION`, then Jev's two questions on each pair. Writes
data/processed/voice/bland_pilot.jsonl and prints length ratios, Jev scores and cost.
The full pass (Batch API, Sonnet redo for failures) is a separate, later step.
"""

from __future__ import annotations

import argparse
import json
import random
import statistics
from collections import Counter
from pathlib import Path
from typing import Any

import anthropic

from micromotives_datasets import jev
from micromotives_datasets import voice_format as vf

REPO = Path(__file__).resolve().parents[1]
VOICE = REPO / "data" / "processed" / "voice"
SEED = 20261202

# Claude Haiku 5.5, prompts under 100K tokens: $0.10 / $0.50 per million input / output
# tokens (claude-api skill, models.md, 2 Dec 2026). Batch would halve this.
PRICE_IN, PRICE_OUT = 0.10 / 1e6, 0.50 / 1e6
# Jev: $0.042 per million input tokens, output free (docs.typesafe.ai/pricing, 2 Dec 2026).
# Its input is estimated at 1.3 tokens per word, since the SDK does not report usage.
JEV_PRICE_IN = 0.042 / 1e6


def bland_one(client: anthropic.Anthropic, row: dict[str, Any], model: str) -> dict[str, Any]:
    conv = vf.relabel_speakers(row["prior"])
    msg = client.messages.create(  # type: ignore[call-overload]  # plain-dict params
        model=model,
        max_tokens=2000,
        thinking={"type": "disabled"},
        system=f"{vf.PLAIN_INSTRUCTION}\n\n{vf.TOPIC_INSTRUCTION}",
        tools=[vf.PLAIN_TOOL],
        tool_choice={"type": "tool", "name": vf.PLAIN_TOOL["name"]},
        messages=[{"role": "user", "content": vf.plain_request(conv, row["text"])}],
    )
    out = next(b.input for b in msg.content if b.type == "tool_use")
    return {
        "bland": out["bland"],
        "topic": out["topic"],
        "stop_reason": msg.stop_reason,
        "in_tokens": msg.usage.input_tokens,
        "out_tokens": msg.usage.output_tokens,
        "conversation": "\n".join(conv),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pilot", type=int, required=True)
    args = ap.parse_args()

    rows = [json.loads(line) for line in (VOICE / "bnc_selected.jsonl").open(encoding="utf-8")]
    train = [r for r in rows if r["split"] == "train"]
    sample = random.Random(SEED).sample(train, args.pilot)

    client = anthropic.Anthropic()
    cli = jev.client("bnc2014")
    out = []
    for i, row in enumerate(sample, 1):
        b = bland_one(client, row, vf.PLAIN_MODEL)
        kept, added = jev.plain_meaning_check(cli, b["conversation"], row["text"], b["bland"])
        out.append(
            {
                "speaker_id": row["speaker_id"],
                "conversation_id": row["conversation_id"],
                "turns": row["turns"],
                "context": row["context"],
                "text": row["text"],
                **b,
                "all_points_kept": kept,
                "nothing_added": added,
            }
        )
        print(f"{i}/{len(sample)}", end="\r", flush=True)

    with (VOICE / "bland_pilot.jsonl").open("w", encoding="utf-8") as fh:
        for r in out:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")

    ratio = [len(r["bland"].split()) / len(r["text"].split()) for r in out]
    tin, tout = sum(r["in_tokens"] for r in out), sum(r["out_tokens"] for r in out)
    jev_words = sum(len((r["conversation"] + r["text"] + r["bland"]).split()) for r in out)
    cost_h = tin * PRICE_IN + tout * PRICE_OUT
    cost_j = jev_words * 1.3 * JEV_PRICE_IN
    q = statistics.quantiles(ratio, n=10)
    print(f"\n{len(out)} rows; stop reasons {dict(Counter(r['stop_reason'] for r in out))}")
    print(
        f"length ratio bland/text: median {statistics.median(ratio):.2f}, "
        f"10th {q[0]:.2f}, 90th {q[-1]:.2f}, under 0.5: {sum(x < 0.5 for x in ratio)}"
    )
    for k in ("all_points_kept", "nothing_added"):
        v = sorted(r[k] for r in out)
        print(
            f"{k}: min {v[0]:.2f}, 10th {v[len(v) // 10]:.2f}, median {v[len(v) // 2]:.2f}, "
            f"under 0.5: {sum(x < 0.5 for x in v)}, under 0.8: {sum(x < 0.8 for x in v)}"
        )
    print(f"Haiku tokens in {tin:,} out {tout:,}: ${cost_h:.4f}; Jev about ${cost_j:.4f}")
    print(f"per row: Haiku ${cost_h / len(out):.5f} (direct; Batch halves it)")


if __name__ == "__main__":
    main()
