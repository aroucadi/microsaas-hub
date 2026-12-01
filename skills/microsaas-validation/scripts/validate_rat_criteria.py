#!/usr/bin/env python3
"""
validate_rat_criteria.py — Riskiest Assumption Testing (RAT) Validator for microsaas-validation.

Validates customer experiment data against 4D evidence gates.
Zero-dependency Python 3 standard library script.

Exit codes:
  0 — Success / Validated hypothesis with sufficient evidence
  1 — Hypothesis rejected or evidence insufficient
  2 — Argument or input error
"""

import argparse
import sys


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate Riskiest Assumption Testing evidence")
    parser.add_argument("--experiment", choices=["mom_test", "concierge", "smoke_test", "paid_pilot"], default="mom_test")
    parser.add_argument("--interviews", type=int, default=5, help="Number of customer interviews completed")
    parser.add_argument("--wtp-signals", type=int, default=3, help="Number of verified willingness-to-pay signals")

    args = parser.parse_args()
    print(f"[*] Validating Experiment: {args.experiment}")
    print(f"[*] Completed Interviews: {args.interviews} | WTP Signals: {args.wtp_signals}")

    if args.interviews < 5:
        print("[FAIL] Insufficient interview volume. Minimum 5 independent conversations required.")
        sys.exit(1)

    if args.wtp_signals < 2:
        print("[FAIL] Insufficient willingness-to-pay signal. Minimum 2 commitments required.")
        sys.exit(1)

    print("[PASS] Riskiest assumption criteria verified.")
    sys.exit(0)


if __name__ == "__main__":
    main()
