# Micro-SaaS Unit Economics & Metrics Accounting Playbook

This playbook establishes standard financial accounting procedures and metrics tracking for solo micro-SaaS ventures.

---

## 1. Cash Accounting Formula

Solo micro-SaaS businesses operate on retained cash, not GAAP accruals:

$$\text{Net Retained Cash} = \text{Gross Sales} - \text{Stripe Processing} - \text{COGS} - \text{Infrastructure} - \text{Taxes}$$

- **Stripe Processing:** 2.9% + USD 0.30 per transaction.
- **COGS:** Third-party printing, fulfillment, or downstream AI API inference costs.
- **Infrastructure:** Allocated hosting, database, and domain costs per unit.

---

## 2. Economics Benchmarks

| Product Model | Target Gross Price | Stripe Fee | COGS | Allocated Infra | Target Net Margin |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Digital Unlock (PDF/Data)** | USD 9.00 | USD 0.56 | USD 0.05 | USD 0.10 | **USD 8.29 (~92%)** |
| **Physical Keepsake / POD** | USD 49.00 | USD 1.72 | USD 21.50 | USD 0.10 | **USD 25.68 (~52%)** |
| **Micro-SaaS Recurring** | USD 29.00/mo | USD 1.14 | USD 1.50 | USD 0.50 | **USD 25.86 (~89%)** |
| **B2B Dedicated Utility** | USD 99.00/mo | USD 3.17 | USD 4.00 | USD 1.50 | **USD 90.33 (~91%)** |

---

## 3. The 40% Margin Economic Circuit Breaker

If net margin drops below **40.0%** (or per-unit contribution margin turns negative after third-party API spikes), the venture triggers an **Economic Pause**:
1. Suspend new feature development.
2. Re-negotiate COGS or implement token caps / batch caching.
3. Test increased price points or add usage tiers.

---

## 4. Sean Ellis 40% PMF Test Protocol

Survey active users who have completed the core workflow:
> *"How would you feel if you could no longer use this product?"*
> - Very disappointed
> - Somewhat disappointed
> - Not disappointed

**Decision Rules:**
- $\ge 40\%$ "Very disappointed": Strong PMF. Proceed to scale acquisition.
- $< 40\%$ "Very disappointed": Do not spend on paid acquisition. Iterate on core workflow.
