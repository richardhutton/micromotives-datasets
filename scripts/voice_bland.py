"""The blanding pass for BNC voice rows: a plain-English version of each speaker stretch,
plus its topic, then Jev's meaning check (docs/VOICE_DATASET_SPEC.md, Step 5).

    source ~/.bash_profile && uv run scripts/voice_bland.py --pilot 50

Pilot mode (approved, under $1): a fixed random sample of train rows from
data/processed/voice/bnc_selected.jsonl, one direct call each to Claude Haiku 5.5 with
`FRONTIER_SYSTEM_PROMPT`, then Jev's two questions on each pair. Writes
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
from typing import Any, cast

import anthropic

from micromotives_datasets import jev
from micromotives_datasets import voice_format as vf

REPO = Path(__file__).resolve().parents[1]
VOICE = REPO / "data" / "processed" / "voice"
SEED = 20261202

# Per million input / output tokens (claude-api skill, models.md, 2 Dec 2026): Haiku 5.5
# $0.10 / $0.50 (prompts under 100K tokens), Sonnet 5.5 $2 / $10. Batch would halve these.
PRICES = {
    vf.FRONTIER_MODEL: (0.10 / 1e6, 0.50 / 1e6),
    vf.FRONTIER_FALLBACK_MODEL: (2 / 1e6, 10 / 1e6),
    # Gemini 3.8 Flash introductory rate to 31 Dec 2026 (doubles after); GPT-5.4 mini, OpenAI
    # docs. Both checked 3 Dec 2026.
    "gemini-3.8-flash": (0.75 / 1e6, 3.75 / 1e6),
    "claude-opus-5-5": (4 / 1e6, 20 / 1e6),
    "gpt-5.4-mini": (0.75 / 1e6, 4.50 / 1e6),
}
# Jev: $0.042 per million input tokens, output free (docs.typesafe.ai/pricing, 2 Dec 2026).
# Its input is estimated at 1.3 tokens per word, since the SDK does not report usage.
JEV_PRICE_IN = 0.042 / 1e6


def request_params(row: dict[str, Any], model: str) -> dict[str, Any]:
    """The Messages API parameters for one row; the same for direct calls and the Batch API."""
    if row.get("source") == "bes":
        # A written BES answer (voice-v6): the written prompt, no topic, the question and
        # their closed answer in place of the earlier conversation.
        system = vf.FRONTIER_WRITTEN_SYSTEM_PROMPT
        tool = vf.FRONTIER_WRITTEN_TOOL
        user = vf.frontier_written_message(
            row["persona"], row["context"], row.get("answer"), row["text"]
        )
    else:
        conv = vf.relabel_speakers(row["prior"])
        system = f"{vf.FRONTIER_SYSTEM_PROMPT}\n\n{vf.FRONTIER_TOPIC_PROMPT}"
        tool = vf.FRONTIER_TOOL
        user = vf.frontier_user_message(row["persona"], conv, row["text"])
    if model == vf.FRONTIER_MODEL:
        # Haiku 5.5: thinking off, the tool forced.
        extra: dict[str, Any] = {
            "thinking": {"type": "disabled"},
            "tool_choice": {"type": "tool", "name": tool["name"]},
        }
    elif model == "claude-opus-5-5":
        # Opus 5.5: thinking cannot be turned off and a forced tool returns a 400 (claude-api
        # skill, models.md); lowest effort, asked to use the tool.
        extra = {"output_config": {"effort": "low"}}
        system += f"\n\nAnswer by calling {tool['name']}."
    else:
        # Sonnet 5.5 rejects a forced tool and thinking "disabled" (claude-api skill,
        # models.md): thinking off via "between_tools" at low effort, and asked to use the tool.
        extra = {"thinking": {"type": "between_tools"}, "output_config": {"effort": "low"}}
        system += f"\n\nAnswer by calling {tool['name']}."
    return {
        "model": model,
        "max_tokens": 4000 if model == "claude-opus-5-5" else 2000,
        "system": system,
        "tools": [tool],
        "messages": [{"role": "user", "content": user}],
        **extra,
    }


def parse(msg: Any) -> dict[str, Any] | None:
    """The tool call's bland and topic, or None when the model did not call the tool."""
    out = next((b.input for b in msg.content if b.type == "tool_use"), None)
    if not out or not out.get("bland"):
        return None
    return {
        "bland": out["bland"],
        "topic": out.get("topic"),
        "stop_reason": msg.stop_reason,
        "in_tokens": msg.usage.input_tokens,
        "out_tokens": msg.usage.output_tokens,
    }


# Other providers, through the OpenAI-style /chat/completions endpoint micromotives-service
# already uses (src/micromotives_service/quotes/labs.py): same instruction, JSON reply, low
# reasoning effort (the service's setting for Gemini 3.8 Flash). rich, 3 Dec 2026: bland text
# from several providers, so the voice model copes with plain input from any of them.
OTHER = {
    "gemini-3.8-flash": (
        "https://generativelanguage.googleapis.com/v1beta/openai",
        "GEMINI_API_KEY",
        "max_tokens",
        8000,
    ),
    "gpt-5.4-mini": ("https://api.openai.com/v1", "OPENAI_API_KEY", "max_completion_tokens", 4000),
}
JSON_ASK = (
    'Reply with JSON only: {"bland": "<the plain-English version>", '
    '"topic": "<at most six words>"}.'
)


def bland_other(row: dict[str, Any], model: str) -> dict[str, Any] | None:
    import os

    import httpx

    base, key_env, token_param, max_tokens = OTHER[model]
    conv = vf.relabel_speakers(row["prior"])
    body = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": f"{vf.FRONTIER_SYSTEM_PROMPT}\n\n{vf.FRONTIER_TOPIC_PROMPT}\n\n{JSON_ASK}",
            },
            {
                "role": "user",
                "content": vf.frontier_user_message(row["persona"], conv, row["text"]),
            },
        ],
        "response_format": {"type": "json_object"},
        "reasoning_effort": "low",
        token_param: max_tokens,
    }
    r = httpx.post(
        f"{base}/chat/completions",
        json=body,
        headers={"Authorization": f"Bearer {os.environ[key_env]}"},
        timeout=120,
    )
    r.raise_for_status()
    data = r.json()
    choice = data["choices"][0]
    try:
        out = json.loads(choice["message"].get("content") or "")
    except json.JSONDecodeError:
        return None
    if not isinstance(out, dict) or not out.get("bland"):
        return None
    usage = data.get("usage") or {}
    return {
        "bland": out["bland"],
        "topic": out.get("topic"),
        "stop_reason": choice.get("finish_reason"),
        "in_tokens": int(usage.get("prompt_tokens", 0)),
        "out_tokens": int(usage.get("completion_tokens", 0)),
    }


def bland_one(client: anthropic.Anthropic, row: dict[str, Any], model: str) -> dict[str, Any]:
    if model in OTHER:
        other = bland_other(row, model)
        assert other is not None, "no JSON reply"
        return {**other, "conversation": "\n".join(vf.relabel_speakers(row["prior"]))}
    msg = client.messages.create(**cast(Any, request_params(row, model)))
    out = parse(msg)
    assert out is not None, "no tool call"
    return {**out, "conversation": "\n".join(vf.relabel_speakers(row["prior"]))}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pilot", type=int, required=True)
    ap.add_argument("--model", default=vf.FRONTIER_MODEL)
    ap.add_argument("--out", default="bland_pilot.jsonl")
    args = ap.parse_args()

    rows = [json.loads(line) for line in (VOICE / "bnc_selected.jsonl").open(encoding="utf-8")]
    train = [r for r in rows if r["split"] == "train"]
    sample = random.Random(SEED).sample(train, args.pilot)

    client = anthropic.Anthropic()
    cli = jev.client("bnc2014")
    out = []
    for i, row in enumerate(sample, 1):
        b = bland_one(client, row, args.model)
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

    with (VOICE / args.out).open("w", encoding="utf-8") as fh:
        for r in out:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")

    ratio = [len(r["bland"].split()) / len(r["text"].split()) for r in out]
    tin, tout = sum(r["in_tokens"] for r in out), sum(r["out_tokens"] for r in out)
    jev_words = sum(len((r["conversation"] + r["text"] + r["bland"]).split()) for r in out)
    price_in, price_out = PRICES[args.model]
    cost_h = tin * price_in + tout * price_out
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
    print(f"{args.model} tokens in {tin:,} out {tout:,}: ${cost_h:.4f}; Jev about ${cost_j:.4f}")
    print(f"per row: model ${cost_h / len(out):.5f} (direct; Batch halves it)")


if __name__ == "__main__":
    main()
