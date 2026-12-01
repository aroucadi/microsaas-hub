---
name: microsaas-validation
description: Pre-code customer discovery, Riskiest Assumption Testing (RAT), and demand validation for micro-SaaS.
metadata:
  author: Open Agent Skills Team
  tags:
    - microsaas
    - validation
    - rat
    - customer-discovery
    - mom-test
---

# Micro-SaaS Idea Validation & Evidence Ledger (`microsaas-validation`)

Use this skill to convert theoretical hypotheses into observable commercial facts. Never generate application code without tangible proof that target customers experience real pain and are willing to commit time, reputation, or money to solve it.

---

## Purpose

`microsaas-validation` enforces pre-code validation discipline. It guides agents through Mom Test customer discovery interviews, concierge MVP delivery, and experiment evidence verification.

---

## Prerequisites

- **Python Environment:** Python 3.9+ (Standard Library only; zero external pip dependencies).
- **Customer Access:** Direct communication channel to target users (interviews, community outreach, landing page traffic).
- **Research Clearance:** Completed competitive audit from `skills/microsaas-research`.

---

## Available Scripts

| Script | Description | Usage Example |
| :--- | :--- | :--- |
| `scripts/validate_rat_criteria.py` | Evaluates customer experiment data against 4D evidence gates | `run_script("skills/microsaas-validation/scripts/validate_rat_criteria.py", ["--experiment", "mom_test", "--interviews", "5", "--wtp-signals", "3"])` |

---

## Instructions

Execute the following sequential workflow when validating customer demand. Use imperative action verbs and record concrete evidence points.

### Step 1: Isolate the Riskiest Assumption (RAT)

1. **Formulate Falsifiable Hypothesis:**
   - Define the single assumption that would terminate the venture if proven false.
   - Categorize under Problem Severity, Willingness-to-Pay, Distribution Reach, or Technical Feasibility.
2. **Disambiguate Problem vs Solution:**
   - Verify whether prospects experience the problem before asking whether they like the proposed software design.

### Step 2: Select and Deploy the Validation Experiment

Choose the lowest-effort experiment matching the venture archetype:
1. **The Mom Test (5-8 Interviews):** Conduct 20-minute conversations asking about past behavior and manual workarounds.
2. **Concierge MVP (Manual Delivery):** Deliver the service manually for 3 to 5 clients to verify workflow value before automating.
3. **Wizard of Oz MVP:** Present a form interface while manually executing back-end calculations.
4. **Smoke Test Page:** Deploy a landing page with exact pricing and track Stripe checkout click-through rates.

### Step 3: Audit Validation Evidence

1. **Apply the 4D Evidence Filter:**
   - Discard hypothetical compliments ("I would definitely buy that").
   - Record hard commitments: pre-orders, deposit payments, letter of intent, or active workflow access.
2. **Run RAT Criteria Verification Script:**
   Execute via `run_script`:
   ```bash
   python3 skills/microsaas-validation/scripts/validate_rat_criteria.py --experiment mom_test --interviews 6 --wtp-signals 3
   ```
   - If criteria pass: Advance to `skills/microsaas-product`.
   - If criteria fail: Iterate discovery or trigger corrective transition.

---

## Examples

### Example 1: Verifying Mom Test Interview Results
Execute `run_script` with completed interview count and verified payment signals:
```bash
python3 skills/microsaas-validation/scripts/validate_rat_criteria.py --experiment mom_test --interviews 7 --wtp-signals 4
```

---

## Limitations

- **No Self-Deception:** Complimentary verbal feedback is not considered evidence of willingness to pay.
- **Offline Script Execution:** The verification script validates logged metrics locally without external CRM integration.

---

## Troubleshooting

| Error / Failure Symptom | Cause | Solution |
| :--- | :--- | :--- |
| `Exit code 1: Insufficient interviews` | Fewer than 5 independent interviews recorded | Conduct additional customer conversations before drawing conclusions. |
| `Exit code 1: Low WTP signals` | Prospects refuse financial or time commitments | Re-evaluate problem severity or pivot to a higher-budget segment. |
