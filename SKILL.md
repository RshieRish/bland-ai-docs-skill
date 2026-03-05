---
name: bland-ai-docs
description: Use the official Bland AI documentation mirror to build and debug Bland integrations. Trigger when a task involves Bland API endpoints, request/response schemas, outbound/inbound call flows, SMS, pathways, personas, tools, webhooks, knowledge bases, voice cloning, web widgets, enterprise features (SSO/SIP/JWT), or changelog-aware implementation updates.
---

# Bland AI Docs

## Overview

Use this skill to implement production-ready Bland AI features using local copies of the official docs from `https://docs.bland.ai`.
Rely on the mirrored docs in `references/docs/` as primary source, refresh them when needed, and avoid guessing undocumented behavior.

## Workflow

1. Classify the request.
- Map the user task to one of: API endpoint work, tutorials/feature setup, enterprise configuration, or changelog verification.
- Start from `references/workflows.md` for task-to-doc routing.

2. Verify documentation freshness.
- Check `references/manifest.json` and read `synced_at_utc`.
- Refresh docs with `python3 scripts/sync_bland_docs.py` when docs are stale, when user asks for latest behavior, or when a page appears missing.

3. Locate only the necessary pages.
- Open `references/index.md` for category-level navigation.
- Use `rg "<keyword>" references/docs` for precise lookup (endpoint path, parameter names, or feature terms).
- Read minimal files needed for the current task; do not load the full corpus.

4. Extract implementation-critical details.
- Confirm headers and auth requirements.
- Confirm required/optional body fields and defaults.
- Confirm response fields, async behavior, and operational constraints.
- Cross-check relevant tutorial pages when endpoint docs alone are not enough.

5. Implement and communicate with citations.
- Generate code and configuration using the verified docs.
- Include the doc URL(s) used (from `references/manifest.json` entries or `https://docs.bland.ai/...`) in your explanation.
- State explicitly when a needed detail is not documented.

## Commands

- Refresh local docs mirror:
```bash
python3 scripts/sync_bland_docs.py
```

- Find relevant docs by keyword:
```bash
rg "post/calls|pathway|webhook|persona|sms" references/docs
```

- Inspect synced metadata:
```bash
jq '.synced_at_utc, .document_count, .failed_count' references/manifest.json
```

## Guardrails

- Prefer docs-backed answers over memory.
- Avoid inventing endpoint parameters, limits, or behavior.
- Surface uncertainty immediately if docs do not cover a requested behavior.
- Prefer the latest mirrored docs and relevant changelog entries for migration or regression questions.

## Resources

- `scripts/sync_bland_docs.py`: Sync all docs from `https://docs.bland.ai/llms.txt` into local references.
- `references/index.md`: Full catalog of mirrored docs grouped by category.
- `references/workflows.md`: Fast routing guide from common app tasks to exact docs.
- `references/manifest.json`: Sync timestamp, source URLs, and download status.
- `references/docs/`: Mirrored markdown docs corpus (API, tutorials, enterprise docs, changelog).
