---
name: microsaas-research
description: Market research, competitive intelligence, and opportunity evaluation for micro-SaaS ventures.
metadata:
  author: Open Agent Skills Team
  tags:
    - microsaas
    - market-research
    - competitive-intelligence
    - red-team
---

# Micro-SaaS Market Research & Adversarial Intelligence (`microsaas-research`)

Use this skill to rigorously audit competitors, detect contradictions with early assumptions, and evaluate market saturation. The primary duty is to challenge the venture concept and detect potential flaws early.

---

## Purpose

`microsaas-research` delivers adversarial competitive intelligence. It identifies existing direct alternatives, platform-native free tools, and enterprise incumbents, ensuring ventures target defensible asymmetric wedges.

---

## Prerequisites

- **Python Environment:** Python 3.9+ (Standard Library only; zero external pip dependencies).
- **Verified URLs:** Live web addresses for documented competitors and published pricing plans.
- **Discovery Context:** Completed opportunity brief from `skills/microsaas-discovery`.

---

## Available Scripts

| Script | Description | Usage Example |
| :--- | :--- | :--- |
| `scripts/audit_competitor.py` | Audits competitor pricing, flags free platform alternatives, and tests contradiction logic | `run_script("skills/microsaas-research/scripts/audit_competitor.py", ["--competitor-url", "https://example.com", "--assumed-price", "29.0", "--competitor-price", "49.0"])` |

---

## Instructions

Execute the following sequential workflow when researching market dynamics and competitive density. Use imperative action verbs and record evidence with primary links.

### Step 1: Verify Competitive Reality

1. **Locate Direct Competitors:**
   - Identify 3 to 6 actual commercial alternatives.
   - Record product name, live pricing page URL, and customer review scores.
2. **Audit Free Platform Alternatives:**
   - Verify whether major platforms (Shopify, Google, AWS, Apple) offer equivalent features natively for free.
3. **Calibrate 4D Evidence:**
   - Log fresh (< 6 months) pricing data and independent customer complaints into `.microsaas/source-ledger.md`.

### Step 2: Detect Strategic Contradictions

1. **Compare Assumed vs Observed Pricing:**
   - Check if discovery assumed USD 49.00/mo while market incumbents charge USD 10.00/mo.
2. **Execute Contradiction Audit Script:**
   Execute via `run_script`:
   ```bash
   python3 skills/microsaas-research/scripts/audit_competitor.py --competitor-url "https://example.com" --assumed-price 29.0 --competitor-price 49.0
   ```
   - If fatal contradiction detected: Trigger strategic reconciliation before proceeding.

### Step 3: Author Adversarial Red-Team Memo

Structure the analysis using `references/competitive_audit_template.md`:
1. **Fatal Risks:** Investigate platform dependency risks, private API reliance, and prohibitive CPC advertising costs.
2. **Structural Weaknesses:** Pinpoint incumbent flaws (mandatory annual contracts, slow support, bloated navigation).
3. **Asymmetric Wedge:** Define why the micro-SaaS wins (faster time-to-value, transparent micro-pricing, tailored vertical).
4. **Strategic Recommendation:** Issue a clear decision: Proceed to RAT, Kill Wedge, Kill Solution, or Kill Venture.

---

## Examples

### Example 1: Auditing Competitor Pricing Parity
Execute `run_script` to check pricing feasibility:
```bash
python3 skills/microsaas-research/scripts/audit_competitor.py --competitor-url "https://competitor.com/pricing" --assumed-price 19.0 --competitor-price 39.0
```

---

## Limitations

- **Public Data Only:** Relies on publicly accessible pricing pages and third-party user reviews.
- **Offline Script Scope:** The audit script verifies numeric parameters locally without automated web scraping.

---

## Troubleshooting

| Error / Failure Symptom | Cause | Solution |
| :--- | :--- | :--- |
| `Exit code 1: Free alternative exists` | Platform offers the solution natively for free | Terminate venture or pivot to an unserved niche workflow. |
| `Exit code 1: Price disparity` | Assumed price significantly exceeds established competitor rates | Re-anchor pricing model or establish clear asymmetric value. |
