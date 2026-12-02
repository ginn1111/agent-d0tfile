# Codex model catalog

`model-catalog.json` lists the gin gateway models for Codex's `/model` picker
and gives Codex their real context windows, reasoning levels and input types.
Without it Codex warns `Model metadata for <slug> not found` and uses fallback
metadata. The file is generated; do not edit it by hand:

```
python3 scripts/gen_codex_model_catalog.py           # rewrite from pi/models-catalog.json
python3 scripts/gen_codex_model_catalog.py --check   # exit 1 if stale
```

To refresh the model list, replace `pi/models-catalog.json` with a new
authenticated `GET /models` response, then rerun the script.

## Use it

Add one line to `~/.codex/config.toml`, **above the first `[table]`** (below a
table header Codex ignores it):

```toml
model_catalog_json = "/home/thuan-aioz/tools/agent-d0tfile/codex/model-catalog.json"
```

The catalog is read at startup only; restart Codex after changing it. A
`model` / `/model` choice must equal a `slug` exactly, e.g. `cx/gpt-6.1-sol`.

## What comes from where

From the gateway response: slug, context window (`context_window` and
`max_context_window`), vision (`input_modalities`), reasoning levels.

Fixed defaults, chosen conservatively:

- `base_instructions` is a short generic prompt, not Codex's full built-in
  prompt, so non-OpenAI models run with lighter guidance than Codex's own.
- Only `cx/*` models (OpenAI thinking format) get the freeform `apply_patch`
  tool, parallel tool calls and reasoning summaries. Other models use the shell
  to edit files.
- `supports_search_tool` is off, `web_search_tool_type` is `text`,
  `truncation_policy` is 10000 tokens, and `effective_context_window_percent`
  is 95.
- `comp_hash` is copied from Codex's own catalog; its meaning isn't documented.

The default reasoning level is `medium` when offered, otherwise `high`, `low`,
then the first level. Models with no reported levels list none.
