# Bland AI Docs Skill

A Codex/agent skill for building applications with Bland AI using the official documentation corpus.

## Install

```bash
npx skills add RshieRish/bland-ai-docs-skill
```

## What this skill includes

- `SKILL.md`: workflow for docs-driven Bland integration work
- `scripts/sync_bland_docs.py`: sync all docs from `https://docs.bland.ai/llms.txt`
- `references/docs/`: mirrored Bland docs corpus
- `references/workflows.md`: task-to-doc routing map

## Refresh docs

```bash
python3 scripts/sync_bland_docs.py
```

## Source

Official docs: [docs.bland.ai](https://docs.bland.ai/)
