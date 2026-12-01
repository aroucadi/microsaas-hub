---
name: microsaas-product
description: Product strategy, PR/FAQ, MVP definition, Spec-Driven Development, and anti-slop UI design architecture.
metadata:
  author: Open Agent Skills Team
  tags:
    - microsaas
    - product-strategy
    - spec-driven-development
    - anti-slop
    - ui-ux
---

# Micro-SaaS Product Strategy & Spec-Driven Development (`microsaas-product`)

Use this skill to define the product from customer outcomes backward, eliminate feature bloat, craft distinctive anti-slop interfaces, and produce actionable specifications for engineering implementation.

---

## Purpose

`microsaas-product` translates validated customer demand into disciplined specifications. It structures lightweight PR/FAQs, enforces 1-2 week development appetites, and prevents generic AI boilerplate interfaces.

---

## Prerequisites

- **Python Environment:** Python 3.9+ (Standard Library only; zero external pip dependencies).
- **Validation Proof:** Verified demand evidence from `skills/microsaas-validation`.
- **References Access:** Design guidelines in `references/frontend_aesthetics_anti_slop.md`.

---

## Available Scripts

| Script | Description | Usage Example |
| :--- | :--- | :--- |
| `scripts/audit_anti_slop_specs.py` | Audits typography choices, appetite boundaries, and capability counts | `run_script("skills/microsaas-product/scripts/audit_anti_slop_specs.py", ["--heading-font", "Syne", "--body-font", "Plus Jakarta Sans", "--appetite-weeks", "2", "--must-have-count", "3"])` |

---

## Instructions

Execute the following sequential workflow when shaping micro-SaaS products. Use imperative action verbs and keep scope bounded to proven customer needs.

### Step 1: Author Lightweight PR/FAQ

1. **State the One-Sentence Pitch:**
   - Complete: "For [customer] who struggles with [problem], our product delivers [outcome] without [friction]."
2. **Draft the Customer Press Release:**
   - Use `references/pr_faq_template.md` to draft headline, customer problem, 3-step solution, and 5 critical FAQs.

### Step 2: Scope the MVP via Shape Up Appetite

1. **Establish Fixed Time Appetite:**
   - Cap total solo engineering time at 1 to 2 weeks.
2. **Define the Single Core Value Workflow:**
   - Trace the unbroken path from user input to delivered outcome.
   - Restrict must-have capabilities to at most 3 items.
   - Ban secondary features: no dark mode toggles, complex dashboards, team permissions, or unneeded chatbots.

### Step 3: Enforce Anti-Slop UI/UX Architecture

1. **Select Distinctive Typography Pairings:**
   - Select cohesive font pairings from `references/frontend_aesthetics_anti_slop.md` (e.g. Syne + Plus Jakarta Sans).
   - Ban generic AI defaults (Inter, Roboto, Arial).
2. **Run Anti-Slop Specification Auditor:**
   Execute via `run_script`:
   ```bash
   python3 skills/microsaas-product/scripts/audit_anti_slop_specs.py --heading-font "Syne" --body-font "Plus Jakarta Sans" --appetite-weeks 2 --must-have-count 3
   ```
   - If audit passes: Specifications are approved for implementation.

---

## Examples

### Example 1: Auditing Frontend Design and Scope Parameters
Execute `run_script` with typography selections and scope limits:
```bash
python3 skills/microsaas-product/scripts/audit_anti_slop_specs.py --heading-font "Cabinet Grotesk" --body-font "Plus Jakarta Sans" --appetite-weeks 2 --must-have-count 2
```

---

## Limitations

- **Strict Scope Caps:** Rejects requests for enterprise role-based access or sprawling feature wishlists in V1.
- **Design Tokens:** Focuses on tokens and layout ergonomics rather than full multi-page mockups.

---

## Troubleshooting

| Error / Failure Symptom | Cause | Solution |
| :--- | :--- | :--- |
| `Exit code 1: Banned font detected` | Specification uses generic Inter/Roboto fonts | Update font tokens to distinctive editorial or technical pairings. |
| `Exit code 1: Scope bloat` | Must-have capabilities exceed 3 items | Trim non-essential features and preserve 2-week appetite. |
