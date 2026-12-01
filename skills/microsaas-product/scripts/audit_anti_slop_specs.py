#!/usr/bin/env python3
"""
audit_anti_slop_specs.py — Anti-Slop Specification & PR/FAQ Auditor for microsaas-product.

Enforces anti-slop frontend aesthetics, distinctive typography, and Shape Up appetite.
Zero-dependency Python 3 standard library script.

Exit codes:
  0 — Clean specification / Zero generic AI slop detected
  1 — Generic typography or bloated scope detected
  2 — Argument or input error
"""

import argparse
import sys

BANNED_FONTS = ["inter", "roboto", "arial", "system-ui"]


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit product specifications for anti-slop aesthetics")
    parser.add_argument("--heading-font", default="Syne", help="Chosen heading font family")
    parser.add_argument("--body-font", default="Plus Jakarta Sans", help="Chosen body font family")
    parser.add_argument("--appetite-weeks", type=int, default=2, help="Development time budget in weeks")
    parser.add_argument("--must-have-count", type=int, default=3, help="Number of core must-have capabilities")

    args = parser.parse_args()
    print(f"[*] Auditing Typography: {args.heading_font} + {args.body_font}")
    print(f"[*] Scope: {args.must_have_count} capabilities within {args.appetite_weeks}-week appetite")

    if args.heading_font.lower() in BANNED_FONTS or args.body_font.lower() in BANNED_FONTS:
        print(f"[FAIL] Generic AI slop font detected in specification. Banned: {BANNED_FONTS}")
        sys.exit(1)

    if args.appetite_weeks > 2:
        print("[FAIL] Appetite exceeds solo micro-SaaS maximum of 2 weeks.")
        sys.exit(1)

    if args.must_have_count > 3:
        print("[FAIL] V1 scope bloat: must-have capabilities exceed 3.")
        sys.exit(1)

    print("[PASS] Product specification satisfies anti-slop aesthetics and tight appetite bounds.")
    sys.exit(0)


if __name__ == "__main__":
    main()
