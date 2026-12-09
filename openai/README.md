# API.market for ChatGPT and Codex

This folder contains the source for the proposed OpenAI plugin version 1.3.0. The production MCP connection is `https://api.market/api/mcp/openai`. The published 1.2.0 ZIP supplied the plugin identity, MCP configuration, four skills and 1024 × 1024 logo. That ZIP’s SHA-256 is `f97ef514f97f29fd3f98f7f4ff661f4bc2a14bb9ac17a77c096692ace541926f`.

## Build and verify

Run these commands from the repository root with Python 3.8 or newer.

```sh
python3 -B openai/test_package.py
python3 -B openai/build.py /tmp/api-market-1.3.0.zip
```

The tests build twice, compare the archives byte for byte, and check the packaged manifests, skills, logo, review cases and production endpoint. The ZIP contains `plugin.json`, `mcp.json`, `assets/logo.png` and the four `skills/*/SKILL.md` files at their published paths. Agent Plugins publishes versioned schemas for both manifests. [Plugin schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json) · [MCP schema](https://agent-plugins.org/schemas/1.0.0/mcp.schema.json)

## Publisher verification

1. After the catalog changes deploy, check that the OpenAI MCP publisher scan exposes `list_marketplace_api_operations` and the revised `search_marketplace_apis` schema. The latter supports optional `query` and `onlyWithNamedOperations`. Confirm the client has access to each operation featured in a walkthrough. A listing with zero registered operations is a valid outcome.
2. Use the review cases in `plugin.json` with the designated review account. Catalog searches, operation inspection, account usage, model comparison and media quotes cover the documented workflows without creating paid jobs. Verify that a missing tool, inactive subscription or unavailable measurement is reported accurately.
3. Upload the ZIP as a new draft for the existing API.market plugin when authorized. Inspect the rendered listing and skills findings. MCP publication status is separate from metadata and skills publication. [OpenAI submission guide](https://developers.openai.com/plugins/deploy/submission)
