# Three-Layer Venture Architecture & Meta-Governance

This reference document outlines the operational foundations of the Micro-SaaS Venture Operating System.

---

## 1. The Three-Layer Venture Architecture

The operating system coordinates three interacting layers:

```mermaid
flowchart TD
    INPUT["Founder Input / External Event"] --> SENSOR

    subgraph L1["LAYER 1: META-GOVERNOR (Supervisory Intelligence)"]
        SENSOR["Context & Epistemic Sensor"]
        EVAL_4D["4D Evidence Evaluator<br/>(Reliability, Strength, Recency, Independence)"]
        CONTRA{"Contradiction<br/>Detected?"}
        RECON["Strategic Reconciliation<br/>(Kill Solution vs Wedge vs Venture)"]
        EIPH["EIPH Opportunity Cost Ranker<br/>(EVOI-Inspired Heuristic / 4-Hr Proxy)"]
        CIRCUIT["Circuit Breaker & Anti-Jitter<br/>(Differentiate Stagnant Loop vs Pivot)"]
        AUTONOMY["9-Tier Autonomy & Permission Gate<br/>(Explicit Scope & Financial Boundaries)"]
        ROUTER["Dynamic Capability Router"]

        SENSOR --> EVAL_4D --> CONTRA
        CONTRA -->|"Yes (Conflict)"| RECON --> SENSOR
        CONTRA -->|"No (Coherent)"| EIPH --> CIRCUIT --> AUTONOMY --> ROUTER
    end

    subgraph L2["LAYER 2: VENTURE EXECUTION CAPABILITY GRAPH"]
        subgraph C_TRIAGE["Intake & Evidence Audits"]
            T_RAW["Route A: Raw Idea"]
            T_PROB["Route B: Clear Problem"]
            T_TRAC["Route C: Existing Service Traction"]
            T_CODE["Route D: Working Code"]
        end

        subgraph C_RESEARCH["Competitive Red Team"]
            RED_AUDIT["Competitor Reality Audit"]
            RED_MEMO["Red Team Decision Memo"]
        end

        subgraph C_VALID["Riskiest Assumption Testing"]
            EXP_MOM["Mom Test Discovery"]
            EXP_CON["Concierge MVP"]
            EXP_SMK["Smoke Test Page"]
            EXP_SPK["Technical Spike"]
        end

        subgraph C_GATE["Multi-Tier Decision Gate"]
            DEC_EVAL["Evaluate Hypothesis-Specific Failure"]
            KILL_SOL["Kill Solution (Re-anchor Delivery)"]
            KILL_WDG["Kill Wedge (Pivot Target Segment)"]
            KILL_VEN["Kill Venture (Terminal Shutdown)"]
            PIV_CHN["Pivot Channel / Pricing"]
            ADVANCE["Advance to Specification"]
        end

        subgraph C_PROD["Product & UX Architecture"]
            PRFAQ["PR/FAQ & 1-Sentence Pitch"]
            WORKFLOW["One Core Workflow & 1-2 Wk Appetite"]
            ANTISLOP["Anti-Slop UX & Design Tokens"]
            WALK_SPEC["Walking Skeleton Spec"]
        end

        subgraph C_BUILD["Engineering & First Customer"]
            PRE_MORTEM["Pre-Mortem (3 Failure Modes)"]
            WALK_BUILD["Walking Skeleton Build"]
            FIRST_CUST["First Customer Hand-off"]
            ITER_SLICE["Vertical Slice Iteration"]
        end

        subgraph C_SCALE["Growth & Metrics"]
            DISTRIB["Distribution Engine"]
            METRICS["Cash Accounting & Kill Hypotheses"]
        end
    end

    subgraph L3["LAYER 3: EVIDENCE & STATE INFRASTRUCTURE (.microsaas/)"]
        STATE_JSON[("state.json<br/>Atomic Structured State")]
        EVENTS_STREAM[("events.jsonl<br/>Immutable Decision Event Stream")]
        REPLAY_ENG["Decision Replay Engine<br/>(Inspect, Reproduce, Audit)"]
        LEDGER_MD[("source-ledger.md<br/>4D Evidence History")]
        DECISION_MD[("decision-log.md<br/>Audited Decision History")]
    end

    T_RAW --> C_RESEARCH
    T_PROB --> C_RESEARCH
    T_TRAC --> C_PROD
    T_CODE --> C_VALID

    RED_AUDIT --> RED_MEMO
    RED_MEMO --> C_VALID

    EXP_MOM --> DEC_EVAL
    EXP_CON --> DEC_EVAL
    EXP_SMK --> DEC_EVAL
    EXP_SPK --> DEC_EVAL

    DEC_EVAL --> ADVANCE
    DEC_EVAL --> KILL_SOL
    DEC_EVAL --> KILL_WDG
    DEC_EVAL --> PIV_CHN
    DEC_EVAL --> KILL_VEN

    ADVANCE --> PRFAQ --> WORKFLOW --> ANTISLOP --> WALK_SPEC --> PRE_MORTEM --> WALK_BUILD
    WALK_BUILD --> FIRST_CUST
    FIRST_CUST --> DISTRIB
    DISTRIB --> METRICS

    ROUTER -.-> C_TRIAGE
    ROUTER -.-> C_RESEARCH
    ROUTER -.-> C_VALID
    ROUTER -.-> C_PROD
    ROUTER -.-> C_BUILD
    ROUTER -.-> C_SCALE

    L2 <--> L3
    L1 <--> L3
    L3 --- REPLAY_ENG
```

---

## 2. The Granular 9-Tier Autonomy & Boundary Matrix

The Meta-Governor enforces separated permissions to prevent overreach or financial risk:

| Permission Scope | Actions Covered | Authority Tier | Enforcement Gate |
| :--- | :--- | :---: | :--- |
| **1. Read & Research** | Web search, reading documentation, mining discussions | **Autonomous** | None. Agent executes freely and logs evidence. |
| **2. Edit Local Files** | Modifying markdown notes, templates, specs, local scripts | **Autonomous** | Agent logs all file changes in `.microsaas/`. |
| **3. Run Local Tests** | Unit tests, replay audits, local linting/compilation | **Autonomous** | Must execute in isolated local environment. |
| **4. Install Dependencies** | Running package installs (`pip`, `npm`, `cargo`) | **Notification Gate** | Agent announces packages before installation. |
| **5. Create External Accounts** | Registering on SaaS platforms, GitHub repos, bots | **Notification Gate** | Propose service name; proceed if no objection. |
| **6. Spend Real Money** | Purchasing domains, running paid ads, buying subscriptions | **Hard Stop** | **Founder Explicit Approval Required.** |
| **7. Access Customer PII** | Reading live customer databases, personal contact info | **Hard Stop** | **Founder Explicit Approval Required.** |
| **8. Deploy Production** | Pushing to live production domains (Vercel, Cloudflare) | **Hard Stop** | **Founder Explicit Approval Required.** |
| **9. Delete Resources** | Dropping databases, terminating cloud VMs, killing ventures | **Hard Stop** | **Founder Explicit Approval Required.** |

---

## 3. The 4-Dimensional Evidence Model

Rather than assigning a single arbitrary confidence score, evaluate claims across 4 dimensions:

| Dimension | What It Measures | Evaluation Scale |
| :--- | :--- | :--- |
| **1. Source Reliability** | How trustworthy is the origin? | **High:** Primary payment gateway, official API docs, verified customer interview.<br/>**Med:** Public review sites (G2, Capterra), platform docs.<br/>**Low:** Anonymous forum rants, unverified blogs, LLM output. |
| **2. Evidence Strength** | How directly does it support the specific claim? | **Direct Proof:** Customer paid for this exact workflow.<br/>**Indirect Signal:** Customer pays for adjacent software.<br/>**Hypothetical:** Customer says "I would pay for this." |
| **3. Recency** | Is the evidence still valid today? | **Fresh (< 6 mos):** Current platform APIs, current pricing.<br/>**Stale (> 12 mos):** Past pricing before competitor acquired or updated. |
| **4. Independence** | Are multiple data points genuinely independent? | **Independent:** 3 separate businesses from different regions.<br/>**Echo Chamber:** 3 articles quoting the same original press release. |

---

## 4. Hypothesis-Specific Falsification Mapping

```text
┌───────────────────────────────┬───────────────────────────────┬────────────────────────────────────────────┐
│ Falsified Hypothesis Type     │ Root Cause Diagnosis          │ Precise Corrective Transition              │
├───────────────────────────────┼───────────────────────────────┼────────────────────────────────────────────┤
│ 1. Problem Hypothesis         │ Pain is trivial / Free tools  │ KILL VENTURE (Terminal shutdown)           │
│ 2. Solution Hypothesis        │ Real pain, but tool rejected  │ KILL SOLUTION (Redesign UX / Delivery)     │
│ 3. Wedge / ICP Hypothesis     │ Pain exists, but segment broke│ KILL WEDGE (Reposition ICP to high-budget) │
│ 4. Acquisition Channel Hypo   │ Good product, poor channel fit│ PIVOT CHANNEL (Test organic vs paid vs SEO)│
│ 5. Pricing / Packaging Hypo   │ Love tool, hate subscription  │ PIVOT PRICING (Test LTD / Usage / Annual)  │
│ 6. Retention Hypothesis       │ Day-1 value, no habit trigger │ REVISE CORE LOOP (Re-engineer triggers)    │
└───────────────────────────────┴───────────────────────────────┴────────────────────────────────────────────┘
```

1. **Kill Solution:** The customer has acute pain and pays for workarounds, but rejects your specific SaaS UI. Keep segment and problem; replace software model with Concierge or extension.
2. **Kill Wedge:** The problem is real, but initial segment lacks budget. Reposition ICP to a funded vertical.
3. **Kill Venture:** Multi-angle discovery proves problem is trivial with free workarounds and zero willingness to pay. Complete terminal shutdown and record learnings.

---

## 5. Expected Value of Information Heuristic (EIPH)

Prioritize experiments using the operational formula:

$$\text{EIPH Score} = \frac{I \times [P(\text{success}) \times V_{\text{success}} - (1 - P(\text{success})) \times C_{\text{fail}}] \times R}{T_{\text{evidence}} \times C_{\text{exp}}}$$

- **$I$ (Information Gain):** 1.0 to 5.0 measure of how decisively the experiment eliminates uncertainty.
- **$P(\text{success})$:** Prior probability that the hypothesis is true (0.05 to 0.95).
- **$V_{\text{success}}$ & $C_{\text{fail}}$:** Value if validated vs cost of building blindly if false.
- **$R$ (Reversibility Factor):** 1.0 for two-way doors (interviews, concierge); 0.2-0.5 for one-way doors.
- **$T_{\text{evidence}}$ & $C_{\text{exp}}$:** Wall-clock time to conclusive signal and resource spend.

**The 4-Hour Acid Test:** If an initiative takes $> 48$ hours, identify a proxy experiment delivering 80% of the signal in $\le 4$ hours.
