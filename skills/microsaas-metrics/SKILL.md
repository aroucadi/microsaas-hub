---
name: microsaas-metrics
description: Analytics, unit economics, conversion funnels, and the objective Kill/Pivot/Scale decision framework.
metadata:
  author: Open Agent Skills Team
  tags:
    - microsaas
    - metrics
    - unit-economics
    - pmf
    - cash-accounting
---

# Micro-SaaS Analytics, Unit Economics & Kill Switch (`microsaas-metrics`)

Use this skill to strip emotion away from business performance, track true net cash collected, identify funnel leaks, and enforce the Double Down, Pivot, or Kill protocol based on empirical customer metrics.

---

## Purpose

`microsaas-metrics` enforces commercial realism. It establishes pirate metrics (AARRR), calculates net retained cash after Stripe and API costs, monitors the Sean Ellis PMF test, and trips economic circuit breakers when margins collapse.

---

## Prerequisites

- **Python Environment:** Python 3.9+ (Standard Library only; zero external pip dependencies).
- **Payment & Funnel Data:** Access to transaction receipts, processing fees, and funnel conversion numbers.
- **Reference Playbook:** Financial rubrics in `references/metrics_accounting_playbook.md`.

---

## Available Scripts

| Script | Description | Usage Example |
| :--- | :--- | :--- |
| `scripts/audit_unit_economics.py` | Verifies true net retained cash, COGS margin thresholds, and economic circuit breakers | `run_script("skills/microsaas-metrics/scripts/audit_unit_economics.py", ["--gross-price", "29.0", "--cogs", "2.0", "--server-cost", "0.20"])` |

---

## Instructions

Execute the following sequential workflow when evaluating venture metrics and commercial health. Use imperative action verbs and track cash collected rather than vanity impressions.

### Step 1: Establish North Star Metric

1. **Select Single Value Delivery Metric:**
   - PDF/Document utility: Count of successfully parsed documents.
   - Keepsake: Count of completed and delivered customer prints.
   - Developer tool: Count of successfully routed alerts.
2. **Execute Weekly Review Loop:**
   - Track weekly count, identify primary friction points, and ship one targeted improvement.

### Step 2: Audit True Net Cash Margin

1. **Apply Profit Formula:**
   $$\text{Net Retained Cash} = \text{Gross Revenue} - \text{Stripe Fees} - \text{Fulfillment/API Costs} - \text{Hosting}$$
2. **Execute Economics Audit Script:**
   Execute via `run_script`:
   ```bash
   python3 skills/microsaas-metrics/scripts/audit_unit_economics.py --gross-price 29.0 --cogs 2.0 --server-cost 0.20
   ```
   - If margin >= 40%: Economics healthy -> Proceed to growth.
   - If margin < 40%: Trip economic circuit breaker -> Freeze features until pricing or COGS are resolved.

### Step 3: Run Sean Ellis PMF Test

1. **Survey Core Users:**
   - Ask: "How would you feel if you could no longer use this product?"
2. **Evaluate Results:**
   - >= 40% "Very disappointed": Strong PMF confirmed. Accelerate acquisition.
   - < 40% "Very disappointed": Do not invest in paid ads. Re-interview users on workflow bottlenecks.

---

## Examples

### Example 1: Auditing High-Margin Digital Subscription
Execute `run_script` with pricing and infrastructure inputs:
```bash
python3 skills/microsaas-metrics/scripts/audit_unit_economics.py --gross-price 19.0 --cogs 0.80 --server-cost 0.20
```

---

## Limitations

- **Cash Accounting:** Focuses on actual net cash collected; does not replace certified tax accounting.
- **Offline Calculation:** The audit script operates on passed arguments without direct banking integrations.

---

## Troubleshooting

| Error / Failure Symptom | Cause | Solution |
| :--- | :--- | :--- |
| `Exit code 1: Margin below 40%` | Third-party API costs or processing fees consume profit | Increase unit price, implement request caching, or renegotiate fulfillment. |
| `Exit code 2: Parameter error` | Negative pricing or invalid inputs provided | Pass positive numeric values for price and cost fields. |
