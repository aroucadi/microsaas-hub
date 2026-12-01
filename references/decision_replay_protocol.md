# Decision Replay & State Persistence Protocol

This reference document defines the storage schemas and deterministic audit mechanisms for the `.microsaas/` state directory.

---

## 1. Directory Structure

```text
.microsaas/
├── state.json             # Atomic structured snapshot of active venture state
├── state.json.bak         # Automatic backup snapshot for disaster recovery
├── events.jsonl           # Append-only immutable decision event stream
├── source-ledger.md       # Sourced 4D evidence records with primary URLs
└── decision-log.md        # Human-readable strategic audit trail
```

---

## 2. State Snapshot Schema (`state.json`)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "version": "1.0.0",
  "project_name": "example-venture",
  "lifecycle_phase": "triage",
  "active_route": "Route B",
  "current_hypothesis": {
    "type": "problem",
    "statement": "Users spend over 3 hours manually reconciling invoices.",
    "status": "in_validation"
  },
  "evidence_summary": {
    "verified_claims": 4,
    "unverified_assumptions": 2,
    "confidence_level": "medium"
  },
  "autonomy_tier": 2,
  "circuit_breaker": {
    "tripped": false,
    "stagnant_cycles": 0,
    "last_evidence_timestamp": "2026-12-01T12:00:00Z"
  },
  "last_updated": "2026-12-01T12:00:00Z"
}
```

---

## 3. Immutable Decision Stream Schema (`events.jsonl`)

Each line in `events.jsonl` is a self-contained JSON object:

```json
{
  "event_id": "evt_20261201_001",
  "timestamp": "2026-12-01T12:00:00Z",
  "actor": "governor",
  "action": "ROUTE_TRANSITION",
  "from_phase": "triage",
  "to_phase": "research",
  "rationale": "Clear problem identified; competitive alternatives must be verified.",
  "evidence_ids": ["ev_reddit_042", "ev_g2_108"],
  "state_delta": {
    "lifecycle_phase": "research",
    "active_route": "Route B"
  }
}
```

---

## 4. Atomic Write Invariant

State file mutations must follow atomic rename semantics:
1. Write JSON data to temporary file `.microsaas/state.json.tmp`.
2. Verify JSON parse integrity on written temporary file.
3. If `.microsaas/state.json` exists, copy to `.microsaas/state.json.bak`.
4. Atomically replace `.microsaas/state.json` with temporary file.

---

## 5. Decision Replay Verification

To replay and audit decisions:
```bash
python3 scripts/verify_microsaas_hub.py --verify-all
```
The verification script iterates over `events.jsonl`, recalculates expected state transitions, and verifies that the current `state.json` matches the cumulative result of all logged events.
