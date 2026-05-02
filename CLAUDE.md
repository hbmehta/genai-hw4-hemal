# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Purpose

This repository contains a Claude Code skill built as part of a GenAI MBA assignment (HW4). Skills are invoked by Claude Code via the `Skill` tool and consist of a `SKILL.md` instruction file plus optional bundled scripts and assets.

## Skill structure

Each skill lives under `.claude/skills/`:

```
.claude/
└── skills/
    └── <skill-name>/
        ├── SKILL.md          # Instructions + YAML frontmatter (name, description)
        ├── scripts/          # Deterministic helper scripts (Python)
        ├── references/       # Clinical or domain reference docs
        └── assets/           # Templates or static files used in output
```

The `description` field in `SKILL.md` frontmatter is the primary trigger mechanism — it should be specific about when to invoke the skill.

## Current skill: risk-calculator

Calculates the CHA₂DS₂-VASc stroke risk score for atrial fibrillation patients. The Python script in `scripts/calculate.py` handles all deterministic scoring logic — no external dependencies required.

To run the script directly:
```bash
python .claude/skills/risk-calculator/scripts/calculate.py input.json
```
