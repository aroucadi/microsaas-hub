---
name: microsaas-distribution
description: Go-to-market launch, viral short-form video content creation, programmatic SEO, and monetization.
metadata:
  author: Open Agent Skills Team
  tags:
    - microsaas
    - distribution
    - launch
    - programmatic-seo
    - viral-video
---

# Micro-SaaS Launch, Viral Content & Monetization (`microsaas-distribution`)

Use this skill to systematically drive targeted traffic, build organic acquisition loops, and convert visitors into customers without burning cash on expensive advertising campaigns.

---

## Purpose

`microsaas-distribution` structures customer acquisition. It outlines launch sequences, provides short-form video scripting templates, configures programmatic SEO architectures, and establishes frictionless payment checkouts.

---

## Prerequisites

- **Python Environment:** Python 3.9+ (Standard Library only; zero external pip dependencies).
- **Working Core Workflow:** Functional MVP with completed checkout flow.
- **Reference Assets:** Script templates in `references/short_form_video_script_template.md`.

---

## Available Scripts

| Script | Description | Usage Example |
| :--- | :--- | :--- |
| `scripts/calculate_distribution_roi.py` | Calculates channel economics, pSEO matrix scale, and video hook retention | `run_script("skills/microsaas-distribution/scripts/calculate_distribution_roi.py", ["--channel", "pseo", "--price", "29.0", "--estimated-cpc", "2.0", "--conversion-rate", "0.03"])` |

---

## Instructions

Execute the following sequential workflow when planning distribution and customer acquisition. Use imperative action verbs and optimize for organic customer loops.

### Step 1: Select Channel and Launch Sequence

1. **Pick Primary Launch Channel:**
   - Developer/B2B tools: Product Hunt, Hacker News, technical Twitter/X threads.
   - B2C / Keepsakes: TikTok, Instagram Reels, Pinterest, niche Reddit communities.
2. **Execute 4-Day Launch Sequence:**
   - Day -2: Record 30-second crisp demo video and draft founder narrative.
   - Day 0: Publish on primary channel with transparent origin story.
   - Day +1: Respond to all community feedback within 15 minutes.
   - Day +3: Share milestone metrics and public learnings.

### Step 2: Deploy Short-Form Video Engine

1. **Apply Hook-Retain-Reward Structure:**
   - 0:00-0:03 (Hook): Disrupt scrolling with visual curiosity or controversial statement.
   - 0:04-0:18 (Retention): Demonstrate workflow in action; build narrative tension.
   - 0:19-0:25 (Reward): Present the completed output with direct call to action.
2. **Follow Faceless Production Pipeline:**
   - Record clean screen capture of artifact generation.
   - Add trending audio and concise text captions with high contrast.

### Step 3: Audit Channel Unit Economics

1. **Calculate Margin vs Acquisition Cost:**
   Execute via `run_script`:
   ```bash
   python3 skills/microsaas-distribution/scripts/calculate_distribution_roi.py --channel pseo --price 29.0 --estimated-cpc 2.0 --conversion-rate 0.03
   ```
   - Ensure customer lifetime margin safely exceeds acquisition cost before spending ad capital.

---

## Examples

### Example 1: Verifying Channel Economics Viability
Execute `run_script` with price and conversion benchmarks:
```bash
python3 skills/microsaas-distribution/scripts/calculate_distribution_roi.py --channel pseo --price 39.0 --estimated-cpc 1.5 --conversion-rate 0.04
```

---

## Limitations

- **Organic Focus:** Prioritizes organic video and programmatic SEO; excludes complex multi-touch enterprise sales cycles.
- **Local Calculation:** The ROI script computes unit economics without connecting to live ad network APIs.

---

## Troubleshooting

| Error / Failure Symptom | Cause | Solution |
| :--- | :--- | :--- |
| `Exit code 1: CAC exceeds price` | Paid acquisition cost is higher than product margin | Pivot to organic channels (pSEO, short-form video) or raise prices. |
| `Exit code 2: Parameter error` | Invalid channel selection or missing price | Provide positive numeric values for price and conversion rate. |
