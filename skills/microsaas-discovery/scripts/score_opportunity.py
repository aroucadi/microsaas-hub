#!/usr/bin/env python3
"""
score_opportunity.py — Opportunity Scoring Tool for microsaas-discovery.

Evaluates micro-SaaS opportunities against the 7-dimension scoring rubric.
Zero-dependency Python 3 standard library script.

Exit codes:
  0 — Success / Valid opportunity scored
  1 — Rejected opportunity (score below threshold)
  2 — Argument or input parsing error
"""

import argparse
import sys
from typing import Dict

MIN_PASSING_SCORE = 21
MAX_SCORE = 35

DIMENSIONS = [
    "problem_severity",
    "speed_to_value",
    "distribution_clarity",
    "build_simplicity",
    "monetization_immediacy",
    "operational_passivity",
    "moat_potential",
]


def score_opportunity(scores: Dict[str, int]) -> int:
    total = 0
    for dim in DIMENSIONS:
        val = scores.get(dim, 3)
        total += max(1, min(5, val))
    return total


def main() -> None:
    parser = argparse.ArgumentParser(description="Score micro-SaaS opportunity across 7 rubric dimensions")
    parser.add_argument("--name", default="Opportunity Candidate", help="Name of opportunity")
    for dim in DIMENSIONS:
        parser.add_argument(f"--{dim.replace('_', '-')}", type=int, default=4, help=f"Score 1-5 for {dim}")

    args = parser.parse_args()
    scores = {dim: getattr(args, dim.replace('-', '_')) for dim in DIMENSIONS}
    total = score_opportunity(scores)

    status = "TIER 1 WINNER" if total >= 28 else ("TIER 2 RESERVE" if total >= MIN_PASSING_SCORE else "REJECTED")
    print(f"[*] Opportunity: {args.name}")
    print(f"[*] Total Score: {total} / {MAX_SCORE} ({status})")

    if total >= MIN_PASSING_SCORE:
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
