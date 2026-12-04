![microsaas-hub banner](assets/banner-v2.svg)

# microsaas-hub

> Master orchestrator, meta-governance engine, and 7-tier lifecycle router for building micro-SaaS products. · **7 GOVERNANCE TIERS** · 16 LIFECYCLE STEPS · **0 CODE W/O PROOF** · 7-TIER METAGOVERNANCE · SPEC-DRIVEN DEV.

Built by **[Alaa Eddine Roucadi](https://www.linkedin.com/in/aroucadi/)** — Enterprise Transformation & Agentic Delivery Systems.

<p align="center">
  <a href="https://github.com/aroucadi/microsaas-hub/actions">
    <img src="https://img.shields.io/badge/CI-Passing-8b5cf6?style=flat-square" alt="CI" />
  </a>
  <a href="https://github.com/aroucadi/microsaas-hub/releases">
    <img src="https://img.shields.io/badge/Release-v1.2.0-10b981?style=flat-square" alt="Release" />
  </a>
  <a href="./LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-f6b44b?style=flat-square" alt="License" />
  </a>
  <a href="https://github.com/aroucadi/microsaas-hub">
    <img src="https://img.shields.io/badge/Harnesses-Antigravity%20%7C%20Claude%20%7C%20Codex-brightgreen?style=flat-square" alt="Harnesses" />
  </a>
</p>

---

> [!IMPORTANT]
> **Core Operating Axiom:** Evidence before specifications. Specifications before code. Working customer value before feature expansion.

**`microsaas-hub`** coordinates autonomous coding agents and founders through the complete micro-SaaS lifecycle. It enforces **multi-dimensional evidence evaluation, contradiction detection, 9-tier autonomy boundaries, and atomic decision logging** to prevent premature code generation.

---

## 🎬 Terminal Visual Proof

![microsaas-hub demo](assets/demo.gif)

> [!TIP]
> Reproducible terminal walkthrough generated via Charm VHS from [`assets/demo.tape`](assets/demo.tape).

---

## 🏗️ System Architecture

`microsaas-hub` enforces a three-layer venture architecture separating meta-governance oversight from specialized execution skills and living audit trails:

```mermaid
flowchart TD
    subgraph L1["Layer 1: Supervisory Meta-Governance"]
        A["Founder Input / Venture Need"] --> B["evaluate_system.py (4D Evidence Sensor)"]
        B --> C{"Evidence Gate (EIPH & 4h Acid Test)"}
        C -->|"Contradiction / Stagnant"| D["Circuit Breaker (Kill / Pivot Routing)"]
    end

    subgraph L2["Layer 2: Execution Capability Graph"]
        C -->|"Verified"| E["skills/microsaas-discovery (Opportunity Brief)"]
        E --> F["skills/microsaas-research (Red Team Audit)"]
        F --> G["skills/microsaas-validation (Mom Test & RAT)"]
        G --> H["skills/microsaas-product (PR/FAQ & Anti-Slop UI)"]
        H --> I["skills/microsaas-distribution (pSEO & Viral Hooks)"]
        I --> J["skills/microsaas-metrics (Net Cash & PMF Test)"]
    end

    subgraph L3["Layer 3: Living Memory & State (.microsaas/)"]
        B -.-> K[("events.jsonl (Immutable Event Log)")]
        J -.-> K
        K --> L["verify_microsaas_hub.py (State & Replay Engine)"]
    end
```

---

## ⚡ Capabilities at a Glance

<table><tbody><tr valign="top">
<td width="33%">

### 🏛️ 1. Supervisory Meta-Governance
Enforce the **4D Evidence Model** (Reliability, Strength, Recency, Independence) and detect strategic contradictions:

```bash
python3 scripts/evaluate_system.py \
  --project "SaaSAudit"
```

Evaluates opportunity cost via the Expected Value of Information Heuristic (EIPH) and 4-hour acid test.

</td>
<td width="33%">

### 📦 2. Modular Execution Graph
Coordinate 6 specialized companion skills across the entire venture journey:

- **Discovery:** Mine pain signals & unbundle software.
- **Research:** Adversarial competitive audits.
- **Validation:** Mom Test & Concierge MVPs.
- **Product:** Anti-slop UI & PR/FAQ specs.
- **Distribution:** pSEO & viral video hooks.
- **Metrics:** Net cash accounting & PMF test.

</td>
<td width="33%">

### 🗄️ 3. Living Memory & Replay
Maintain atomic state snapshots and immutable decision event streams:

```bash
python3 scripts/verify_microsaas_hub.py \
  --verify-all
```

Logs event records with evidence IDs, rationales, and state deltas into `.microsaas/events.jsonl`.

</td>
</tr></tbody></table>

---

### ⚡ Harness Compatibility Matrix

🔑 **Zero External Dependencies** · 🤖 **Universal Agent Load Contract**

```text
╭─ Harness Compatibility · microsaas-hub ──────────────────────────────────────────────╮
│  ✓ Google Antigravity  loads     ~/.gemini/config/skills/microsaas-hub               │
│  ✓ Claude Code         loads     ~/.claude/skills/microsaas-hub                      │
│  ✓ Gemini CLI          loads     ~/.gemini/skills/microsaas-hub                      │
│  ✓ Cursor Workspace    loads     .cursor/skills/microsaas-hub                        │
│  ✓ Windsurf Workspace  loads     .windsurf/skills/microsaas-hub                      │
│  ✓ OpenAI Codex        loads     .agents/skills/microsaas-hub                        │
╰─────────────────────────────────────────────────────────── ✓ 6 of 6 harnesses load ─╯
```

---

## 🚀 Quickstart (60-Second Install)

Install `microsaas-hub` into your primary agent harness with a single command (requires only `git` and Python 3.9+; zero external `pip` packages):

### Google Antigravity
```bash
git clone --depth 1 https://github.com/agent-skills/microsaas-hub.git ~/.gemini/config/skills/microsaas-hub
```

### Claude Code
```bash
git clone --depth 1 https://github.com/agent-skills/microsaas-hub.git ~/.claude/skills/microsaas-hub
```

<details>
<summary><strong>Secondary Harnesses (Gemini CLI, Cursor, Windsurf, Codex) & Symlink Recipes</strong></summary>

#### Gemini CLI
```bash
git clone --depth 1 https://github.com/agent-skills/microsaas-hub.git ~/.gemini/skills/microsaas-hub
```

#### Cursor (Workspace)
```bash
git clone --depth 1 https://github.com/agent-skills/microsaas-hub.git .cursor/skills/microsaas-hub
```

#### Windsurf (Workspace)
```bash
git clone --depth 1 https://github.com/agent-skills/microsaas-hub.git .windsurf/skills/microsaas-hub
```

#### OpenAI Codex
```bash
git clone --depth 1 https://github.com/agent-skills/microsaas-hub.git .agents/skills/microsaas-hub
```

#### Multi-Harness Symlink Setup (Single Clone)
If you work across multiple agents on the same workstation, clone once and create symlinks:

```bash
git clone --depth 1 https://github.com/agent-skills/microsaas-hub.git ~/.agent-skills/microsaas-hub
ln -s ~/.agent-skills/microsaas-hub ~/.gemini/config/skills/microsaas-hub
ln -s ~/.agent-skills/microsaas-hub ~/.claude/skills/microsaas-hub
```

</details>

---

## 🧭 Trigger-to-Output Matrix

| User Trigger / Need | Active Route / Skill | Deliverable Output |
| :--- | :--- | :--- |
| "I have a new micro-SaaS idea" | `skills/microsaas-discovery` | Scored `opportunity-brief.md` (7-dimension rubric) |
| "Who are my competitors in this space?" | `skills/microsaas-research` | Adversarial Red Team Decision Memo & URL audit |
| "How do I validate demand before coding?" | `skills/microsaas-validation` | Mom Test interview script & RAT criteria report |
| "I need an MVP spec and clean UI" | `skills/microsaas-product` | PR/FAQ, 2-week appetite scope, anti-slop tokens |
| "How do I get my first 50 customers?" | `skills/microsaas-distribution` | pSEO matrix & short-form video hooks |
| "Are my unit economics sustainable?" | `skills/microsaas-metrics` | True net cash accounting sheet & PMF scorecard |

---

## 🛡️ Validation & Quality Gates

This repository adheres to the **Open Agent Skills Standard** and has passed strict multi-harness verification:

1. **NVIDIA SkillEvaluator Quality Suite:**
   - Quality Score: **100.0 / 100 (Grade A)**
   - Harness Compatibility: **Verified across all major platforms**
   - Security, PII & Secrets Detection: **CLEAN**

2. **Skill-Forge Repository Auditor:**
   - Standard Compliance: **CLEAN (0 findings)**
   - Copywriting Gate: **Zero-Hype Enforcement Verified**
   - Dependencies: **Zero External Pip Packages (Stdlib Only)**

Run the verification suite locally:
```bash
python3 scripts/verify_microsaas_hub.py --verify-all
python3 -m unittest discover -s tests
```

---

## 🤝 Community & Governance

We are committed to maintaining a welcoming, inclusive, and transparent open-source community:

- **[Contributing Guidelines](CONTRIBUTING.md):** The 5 Pillars of the Open Agent Skills Standard, zero-dependency rules, and PR checklist.
- **[Code of Conduct](CODE_OF_CONDUCT.md):** Contributor Covenant 2.1 standards and enforcement responsibilities.
- **[Security Policy](SECURITY.md):** Responsible vulnerability reporting, response SLAs, and threat model.
- **[Support & Help](SUPPORT.md):** Where to get help, report issues, or request new templates.
- **[License](LICENSE):** Permissive MIT License for open community adoption.
