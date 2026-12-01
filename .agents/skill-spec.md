# Skill Specification: microsaas-hub

## Overview
- **Name:** microsaas-hub
- **Category:** Venture Architecture & Autonomous Orchestration
- **Standard:** Open Agent Skills Standard v1.0
- **Maintainer:** Open Agent Skills Team

## Bottleneck & Problem Statement
Default coding agents often jump immediately to writing speculative application code, generating bloated multi-tenant databases, authentication systems, and generic AI interfaces before verifying that any customer experiences hair-on-fire pain or is willing to pay. This leads to premature engineering waste and failed micro-SaaS launches.

## Core Capabilities
1. **Supervisory Meta-Governance:** 4D evidence evaluation (Reliability, Strength, Recency, Independence), contradiction detection, and the EIPH opportunity cost heuristic.
2. **Modular Execution Graph:** Coordinates discovery, research, validation, product architecture, distribution, and unit economics accounting.
3. **Persistent State Infrastructure:** Atomic JSON state snapshots and immutable decision event streaming (`events.jsonl`).

## Target Harnesses
- Google Antigravity (`~/.gemini/config/skills/microsaas-hub`)
- Claude Code (`~/.claude/skills/microsaas-hub`)
- Gemini CLI (`~/.gemini/skills/microsaas-hub`)
- Cursor Workspace (`.cursor/skills/microsaas-hub`)
- Windsurf Workspace (`.windsurf/skills/microsaas-hub`)
- OpenAI Codex (`.agents/skills/microsaas-hub`)

## Deterministic Verification Spec
- Script: `scripts/verify_microsaas_hub.py`
- Runner: Python 3.9+ Standard Library (zero external dependencies)
- Exit codes:
  - `0`: All verification checks pass
  - `1`: Validation finding or structural defect detected
  - `2`: Runtime invocation error
