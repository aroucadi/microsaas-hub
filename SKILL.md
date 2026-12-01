---
name: microsaas-hub
description: Master orchestrator, meta-governance engine, and lifecycle router for building micro-SaaS products across discovery, research, validation, product, distribution, and metrics.
metadata:
  author: Open Agent Skills Team
  tags:
    - microsaas
    - venture-architecture
    - meta-governance
    - orchestrator
    - execution-graph
---

# Micro-SaaS Venture Operating System & Meta-Governor (`microsaas-hub`)

The `microsaas-hub` skill oversees all specialized micro-SaaS execution capabilities, enforces multi-dimensional evidence evaluation, detects strategic contradictions, ranks opportunity costs via the Expected Value of Information Heuristic (EIPH), enforces granular 9-tier autonomy boundaries, and logs immutable decision streams.

**Core Operating Axiom:** Evidence before specifications. Specifications before code. Working customer value before feature expansion.

---

## Purpose

`microsaas-hub` coordinates the end-to-end lifecycle of micro-SaaS ventures. It guides agents and founders from raw ideas and problem mining through competitive red-teaming, riskiest assumption testing (RAT), product scoping, distribution loops, and unit economics accounting while preventing premature speculative engineering.

---

## Prerequisites

- **Python Environment:** Python 3.9+ (Standard Library only; zero external pip dependencies).
- **Storage & State Access:** Read and write permissions for local `.microsaas/` directory (`state.json` and `events.jsonl`).
- **Version Control:** Git 2.20+ initialized in the workspace.
- **Harness Compatibility:** Works across Google Antigravity, Claude Code, Gemini CLI, Cursor, Windsurf, and Codex.

---

## Available Scripts

| Script | Description | Usage Example |
| :--- | :--- | :--- |
| `scripts/evaluate_system.py` | Measures AI system auditing performance across 7 quality dimensions | `run_script("scripts/evaluate_system.py", ["--project", "MyProject", "--correctness", "9.0", "--evidence", "9.0", "--decision", "9.0", "--execution", "8.5", "--consistency", "9.0", "--state", "9.5", "--commercial", "8.5"])` |
| `scripts/verify_microsaas_hub.py` | Standalone deterministic validator verifying repository health, companion skill linkage, and state integrity | `run_script("scripts/verify_microsaas_hub.py", ["--verify-all"])` |

---

## Instructions

Execute the following sequential workflow when managing or building a micro-SaaS venture. Use imperative actions, record verified data, and validate gates before proceeding.

### Phase 0: Pre-Flight State Inspection

1. **Inspect Venture State:**
   - Check for `.microsaas/state.json` and `.microsaas/events.jsonl` in the workspace root.
   - If present: Load the active lifecycle phase, current hypothesis, and verified claim count.
   - If absent: Initialize `.microsaas/` using schema specifications in `references/decision_replay_protocol.md`.
2. **Review Progressive Disclosure References:**
   - Read `references/venture_architecture.md` for the Three-Layer Architecture, 9-tier permissions, and 4D evidence scales.
   - Read `references/decision_replay_protocol.md` for event schemas and atomic write requirements.
3. **Run Deterministic Repository Verification:**
   Execute the verification tool via `run_script`:
   ```bash
   python3 scripts/verify_microsaas_hub.py --verify-all
   ```

### Phase 1: Intake Triage & Epistemic Sensor

1. **Classify Venture Intake Route:**
   - **Route A (Raw Idea):** Route to `skills/microsaas-research` for competitive red-teaming.
   - **Route B (Clear Problem):** Route to `skills/microsaas-research` to verify active alternatives.
   - **Route C (Existing Service Traction):** Execute the 6-question productization audit before building software.
   - **Route D (Working Code Baseline):** Verify active paying customer retention; route to validation if unproven.
2. **Audit Service Traction (Route C):**
   - Confirm clients pay for mechanical execution rather than bespoke founder consulting.
   - If 5 or more criteria pass: Advance to `skills/microsaas-product`. Otherwise route to `skills/microsaas-validation`.

### Phase 2: Supervisory Meta-Governance & Decision Logic

1. **Evaluate Claims Across 4 Dimensions:**
   - Score claims on Source Reliability (High/Med/Low), Evidence Strength (Direct/Indirect/Hypothetical), Recency (Fresh/Stale), and Independence (Independent/Echo Chamber).
   - Log calibrated evidence entries into `.microsaas/source-ledger.md`.
2. **Detect Strategic Contradictions:**
   - Cross-check newly discovered facts against discovery claims (e.g. competitor pricing vs assumed willingness to pay).
   - If a contradiction is detected: Trigger strategic reconciliation before proceeding.
3. **Rank Experiments via EIPH Heuristic:**
   - Calculate information gain relative to time and cost using the EIPH formula.
   - Apply the 4-Hour Acid Test: Obtain 80% of required signal using a fast proxy experiment.
4. **Enforce 9-Tier Autonomy Matrix:**
   - Execute Tiers 1-3 autonomously (Read, Edit Local Files, Run Local Tests).
   - Announce Tiers 4-5 via notifications (Dependencies, External Accounts).
   - Enforce Hard Stops for Tiers 6-9 (Real Money, PII, Production Deploy, Resource Deletion).

### Phase 3: Modular Execution Routing

1. **Route to Specialized Modular Capabilities:**
   - **Idea Discovery:** Execute `skills/microsaas-discovery` to mine observable pain and score opportunities.
   - **Market Research:** Execute `skills/microsaas-research` to build adversarial red-team memos.
   - **Demand Validation:** Execute `skills/microsaas-validation` to run Mom Test interviews and concierge MVPs.
   - **Product Architecture:** Execute `skills/microsaas-product` to produce PR/FAQs and anti-slop specifications.
   - **Distribution Engine:** Execute `skills/microsaas-distribution` to deploy programmatic SEO and viral scripts.
   - **Financial Accounting:** Execute `skills/microsaas-metrics` to audit true net retained cash and PMF signals.

### Phase 4: State Persistence & Decision Replay

1. **Persist Atomic State Updates:**
   - Write updated state snapshots to temporary files and atomically replace `.microsaas/state.json`.
2. **Log Decision Event Stream:**
   - Append structured JSON events to `.microsaas/events.jsonl` recording rationale, evidence IDs, and state deltas.

---

## Modular Capabilities

The venture system coordinates 6 modular companion skills located under `skills/`:

- `skills/microsaas-discovery`: Unearths high-probability niches through forum and review mining.
- `skills/microsaas-research`: Conducts adversarial competitive audits and contradiction checks.
- `skills/microsaas-validation`: Executes Riskiest Assumption Testing (RAT) and customer interviews.
- `skills/microsaas-product`: Structures lightweight PR/FAQs, 1-2 week appetite scoping, and anti-slop UI tokens.
- `skills/microsaas-distribution`: Drives multi-channel launches, short-form video hooks, and programmatic SEO.
- `skills/microsaas-metrics`: Tracks unit economics, true net retained margins, and the Sean Ellis PMF test.

---

## Examples

### Example 1: Evaluating AI Auditor Competence
Execute `run_script` with project parameters and competence dimensions:
```bash
python3 scripts/evaluate_system.py --project "SaaS Audit" --correctness 9.0 --evidence 9.0 --decision 9.0 --execution 8.5 --consistency 9.0 --state 9.5 --commercial 8.5
```

### Example 2: Verifying Repository Health and Companion Linkage
Execute `run_script` to audit all modules and state persistence:
```bash
python3 scripts/verify_microsaas_hub.py --verify-all
```

---

## Limitations

- **Zero External Dependencies:** Relies exclusively on Python standard library modules to guarantee environment portability.
- **Offline Safety Boundaries:** Verification scripts operate locally without automated external credit card charges.
- **Hard Stop Enforcement:** Autonomous execution halts and requests human sign-off for real financial expenditures, customer PII access, and production deployments.

---

## Troubleshooting

| Error / Failure Symptom | Cause | Solution |
| :--- | :--- | :--- |
| `Exit code 1: Stagnant loop detected` | Circuit breaker tripped due to repetitive transitions without new 4D evidence | Introduce fresh empirical evidence or prompt founder for directional guidance. |
| `Exit code 1: Missing companion skill` | Required submodule in `skills/` missing or misconfigured | Run `scripts/verify_microsaas_hub.py` to identify and restore missing companion skill files. |
| `Exit code 2: State corruption error` | Malformed JSON in `.microsaas/state.json` | Restore from `.microsaas/state.json.bak` using automated recovery. |
