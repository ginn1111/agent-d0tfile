#!/usr/bin/env python3
"""Generate the Codex model catalog from the saved gin gateway /models response.

Usage: gen_codex_model_catalog.py [--source PATH] [--output PATH] [--check]
  (none)   write codex/model-catalog.json from pi/models-catalog.json
  --check  write nothing; exit 1 if the output file is missing or stale

Codex reads the result through `model_catalog_json` in ~/.codex/config.toml.
Every entry is a full ModelInfo: Codex rejects a catalog that omits a required key.
Only values the gateway reports (id, context window, vision, reasoning levels)
come from the source; the rest are fixed, conservative defaults (see codex/README.md).
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "pi" / "models-catalog.json"
OUTPUT = ROOT / "codex" / "model-catalog.json"

EFFORT_TEXT = {
    "none": "No reasoning",
    "minimal": "Minimal reasoning",
    "low": "Fast responses with lighter reasoning",
    "medium": "Balances speed and reasoning depth",
    "high": "Greater reasoning depth for complex problems",
    "xhigh": "Extra high reasoning depth for complex problems",
    "max": "Maximum reasoning depth",
    "ultra": "Ultra reasoning depth",
}
DEFAULT_EFFORT_ORDER = ("medium", "high", "low")
BASE_INSTRUCTIONS = (
    "You are a coding agent running in the Codex CLI, a terminal-based coding "
    "assistant. You are expected to be precise, safe, and helpful."
)


def default_effort(levels):
    for effort in DEFAULT_EFFORT_ORDER:
        if effort in levels:
            return effort
    return levels[0] if levels else None


def build_entry(model, priority):
    caps = model["capabilities"]
    levels = list(model.get("thinking_levels") or [])
    # Only OpenAI-format (cx/) models take Responses-style reasoning summaries,
    # parallel tool calls and the freeform apply_patch tool.
    openai_format = caps.get("thinkingFormat") == "openai"
    context = caps["contextWindow"]
    entry = {
        "slug": model["id"],
        "display_name": model["id"],
        "description": "gin gateway model (owned_by " + model["owned_by"] + ")",
    }
    effort = default_effort(levels)
    if effort:
        entry["default_reasoning_level"] = effort
    entry.update(
        {
            "supported_reasoning_levels": [
                {"effort": e, "description": EFFORT_TEXT[e]} for e in levels
            ],
            "shell_type": "unified_exec",
            "visibility": "list",
            "supported_in_api": True,
            "priority": priority,
            "additional_speed_tiers": [],
            "service_tiers": [],
            "available_access_programs": {"cyber": []},
            "availability_nux": None,
            "upgrade": None,
            "base_instructions": BASE_INSTRUCTIONS,
            "include_skills_usage_instructions": False,
            "include_plugin_usage_instructions": False,
            "include_apps_usage_instructions": False,
            "supports_reasoning_summaries": bool(caps.get("reasoning")) and openai_format,
            "default_reasoning_summary": "none",
            "support_verbosity": False,
            "default_verbosity": None,
            "apply_patch_tool_type": "freeform" if openai_format else None,
            "web_search_tool_type": "text",
            "truncation_policy": {"mode": "tokens", "limit": 10000},
            "supports_parallel_tool_calls": openai_format,
            "supports_image_detail_original": False,
            "context_window": context,
            "max_context_window": context,
            "comp_hash": "3000",
            "effective_context_window_percent": 95,
            "experimental_supported_tools": [],
            "input_modalities": ["text", "image"] if caps.get("vision") else ["text"],
            "supports_search_tool": False,
            "supports_experimental_context": False,
            "use_responses_lite": False,
            "supports_reasoning_effort_updates": False,
            "node_repl_auto_review_required": False,
            "node_repl_disabled": False,
            "tool_mode": None,
            "multi_agent_version": None,
        }
    )
    return entry


def build_catalog(source_doc):
    models = source_doc["data"]
    return {"models": [build_entry(m, i) for i, m in enumerate(models)]}


def render(catalog):
    return json.dumps(catalog, indent=2, ensure_ascii=False) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)

    text = render(build_catalog(json.loads(args.source.read_text(encoding="utf-8"))))
    if args.check:
        if not args.output.exists() or args.output.read_text(encoding="utf-8") != text:
            print(f"stale: {args.output}", file=sys.stderr)
            return 1
        print(f"ok: {args.output}")
        return 0
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text, encoding="utf-8")
    print(f"wrote {args.output} ({len(json.loads(text)['models'])} models)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
