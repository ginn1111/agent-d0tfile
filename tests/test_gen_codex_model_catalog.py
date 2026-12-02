import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "gen_codex_model_catalog.py"
_SPEC = importlib.util.spec_from_file_location("gen_codex_model_catalog", SCRIPT)
assert _SPEC is not None and _SPEC.loader is not None
gen = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = gen
_SPEC.loader.exec_module(gen)

# Keys Codex's ModelInfo requires (serde has no default); a missing one stops Codex.
REQUIRED_KEYS = {
    "slug", "display_name", "description", "supported_reasoning_levels", "shell_type",
    "visibility", "supported_in_api", "priority", "availability_nux", "upgrade",
    "base_instructions", "supports_reasoning_summaries", "support_verbosity",
    "default_verbosity", "apply_patch_tool_type", "truncation_policy",
    "supports_parallel_tool_calls", "experimental_supported_tools",
}


def model(**over):
    base = {
        "id": "x/model",
        "owned_by": "x",
        "capabilities": {"vision": True, "reasoning": True, "thinkingFormat": "gemini-level", "contextWindow": 1000},
        "thinking_levels": ["low", "medium", "high"],
    }
    base.update(over)
    return base


class GenCodexModelCatalogTests(unittest.TestCase):
    def test_entry_has_every_required_key(self):
        self.assertFalse(REQUIRED_KEYS - set(gen.build_entry(model(), 0)))

    def test_entry_maps_gateway_values(self):
        e = gen.build_entry(model(), 3)
        self.assertEqual(e["slug"], "x/model")
        self.assertEqual(e["priority"], 3)
        self.assertEqual(e["context_window"], 1000)
        self.assertEqual(e["max_context_window"], 1000)
        self.assertEqual(e["input_modalities"], ["text", "image"])
        self.assertEqual([l["effort"] for l in e["supported_reasoning_levels"]], ["low", "medium", "high"])
        self.assertEqual(e["default_reasoning_level"], "medium")

    def test_text_only_model_and_no_levels(self):
        m = model(thinking_levels=[])
        m["capabilities"] = dict(m["capabilities"], vision=False, reasoning=False)
        e = gen.build_entry(m, 0)
        self.assertEqual(e["input_modalities"], ["text"])
        self.assertEqual(e["supported_reasoning_levels"], [])
        self.assertNotIn("default_reasoning_level", e)
        self.assertFalse(e["supports_reasoning_summaries"])

    def test_openai_format_enables_responses_features(self):
        m = model()
        m["capabilities"] = dict(m["capabilities"], thinkingFormat="openai")
        e = gen.build_entry(m, 0)
        self.assertEqual(e["apply_patch_tool_type"], "freeform")
        self.assertTrue(e["supports_parallel_tool_calls"])
        self.assertTrue(e["supports_reasoning_summaries"])
        other = gen.build_entry(model(), 0)
        self.assertIsNone(other["apply_patch_tool_type"])
        self.assertFalse(other["supports_parallel_tool_calls"])

    def test_default_effort_falls_back(self):
        self.assertEqual(gen.default_effort(["high", "max"]), "high")
        self.assertEqual(gen.default_effort(["max"]), "max")
        self.assertIsNone(gen.default_effort([]))

    def test_committed_catalog_covers_source_and_is_fresh(self):
        source = json.loads(gen.SOURCE.read_text(encoding="utf-8"))
        catalog = json.loads(gen.OUTPUT.read_text(encoding="utf-8"))
        slugs = [m["slug"] for m in catalog["models"]]
        self.assertEqual(slugs, [m["id"] for m in source["data"]])
        self.assertEqual(len(slugs), len(set(slugs)))
        for entry in catalog["models"]:
            self.assertFalse(REQUIRED_KEYS - set(entry), entry["slug"])
        self.assertEqual(gen.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
