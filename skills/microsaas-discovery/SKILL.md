---
name: microsaas-discovery
description: Systematic opportunity hunting and idea discovery for micro-SaaS ventures using pain signal mining.
metadata:
  author: Open Agent Skills Team
  tags:
    - microsaas
    - discovery
    - opportunity-hunting
    - market-signals
---

# Micro-SaaS Idea Discovery & Opportunity Hunting (`microsaas-discovery`)

Use this skill to systematically identify, score, and shortlist high-probability micro-SaaS opportunities before committing research or development hours. Every opportunity must be grounded in observable evidence rather than speculation.

---

## Purpose

`microsaas-discovery` provides structured methods for unearthing validated software opportunities. It guides agents through forum mining, review scraping, solo founder viability filtering, and rubric-based opportunity scoring.

---

## Prerequisites

- **Python Environment:** Python 3.9+ (Standard Library only; zero external pip dependencies).
- **Network Access:** Web search or browser access for mining community complaints and public reviews.
- **File Storage:** Workspace access to record notes and scored opportunities.

---

## Available Scripts

| Script | Description | Usage Example |
| :--- | :--- | :--- |
| `scripts/score_opportunity.py` | Evaluates micro-SaaS opportunities against the 7-dimension scoring rubric | `run_script("skills/microsaas-discovery/scripts/score_opportunity.py", ["--name", "PDFAutomator", "--problem-severity", "5", "--speed-to-value", "4"])` |

---

## Instructions

Execute the following sequential workflow when discovering and evaluating potential micro-SaaS opportunities. Use imperative action verbs and record concrete evidence URLs.

### Step 1: Mine Observable Pain Signals

1. **Conduct Targeted Forum Mining:**
   - Search Reddit, Hacker News, and industry forums for explicit automation requests.
   - Look for recurring search patterns: "how do I automate", "is there an alternative to", "I hate [software] because".
   - Record primary discussion URLs and exact user quotes.
2. **Review Public Software Criticisms:**
   - Inspect 2-star and 3-star reviews on G2, Capterra, or Shopify App Store.
   - Identify complaints concerning bloat, slow support, or complex configurations.
3. **Detect Unstable Spreadsheet Workarounds:**
   - Identify manual processes run entirely in complex Google Sheets or Airtable bases.

### Step 2: Apply the Solo Founder Viability Filter

Reject any idea that fails any of these criteria:
- **Build Time:** Core value loop can be developed within 10 business days.
- **Operational Passivity:** Billing and delivery run fully automated without manual founder consulting.
- **Compliance Boundary:** Avoids high-liability healthcare, legal, or financial certification requirements.
- **Time-to-Value:** Customer experiences the core benefit in under 60 seconds.
- **Accessible Distribution:** Customers can be acquired without direct enterprise sales representatives.

### Step 3: Classify Discovery Archetype

Assign the opportunity to one of 4 archetypes:
1. **The Workflow Automator:** Converts a multi-step manual process into a single-action application.
2. **The Niche Unbundler:** Extracts one specific feature of enterprise software for a neglected vertical.
3. **The Programmatic Keepsake:** Transforms public or personal data into customized digital artifacts.
4. **The API Sentinel:** Monitors critical webhooks or endpoints and triggers automated recovery.

### Step 4: Execute Opportunity Scoring

1. **Calculate Rubric Points:**
   - Score across Problem Severity, Speed to Value, Distribution Clarity, Build Simplicity, Monetization Immediacy, Operational Passivity, and Moat Potential.
2. **Run Scoring Script:**
   Execute via `run_script`:
   ```bash
   python3 skills/microsaas-discovery/scripts/score_opportunity.py --name "Candidate"
   ```
   - **Score >= 28:** Tier 1 Winner -> Advance to `skills/microsaas-research`.
   - **Score 21-27:** Tier 2 Reserve -> Retain in backlog.
   - **Score < 21:** Reject -> Discard candidate.

---

## Examples

### Example 1: Scoring a Niche Workflow Opportunity
Execute `run_script` with individual dimension ratings:
```bash
python3 skills/microsaas-discovery/scripts/score_opportunity.py --name "InvoiceParser" --problem-severity 5 --speed-to-value 5 --distribution-clarity 4 --build-simplicity 4 --monetization-immediacy 4 --operational-passivity 5 --moat-potential 3
```

---

## Limitations

- **Qualitative Input:** Rubric scores reflect founder estimation unless backed by verified market citations.
- **Offline Calculations:** The scoring script evaluates submitted parameters locally without fetching external URLs.

---

## Troubleshooting

| Error / Failure Symptom | Cause | Solution |
| :--- | :--- | :--- |
| `Exit code 1: Score below 21` | Candidate failed the minimum viability threshold | Discard candidate and mine alternative pain signals. |
| `Exit code 2: Argument error` | Missing or invalid dimension flags | Pass integer values 1-5 for each rubric dimension. |
