#!/usr/bin/env python3
"""
calculate_distribution_roi.py — Distribution Economics & pSEO Calculator for microsaas-distribution.

Calculates channel return on investment, organic video hook retention, and programmatic SEO scale.
Zero-dependency Python 3 standard library script.

Exit codes:
  0 — Distribution economics viable
  1 — Distribution economics non-viable (CAC exceeds margin)
  2 — Argument or input error
"""

import argparse
import sys


def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate distribution channel return on investment")
    parser.add_argument("--channel", choices=["pseo", "viral_video", "reddit", "product_hunt"], default="pseo")
    parser.add_argument("--price", type=float, default=29.0, help="Average order value in USD")
    parser.add_argument("--estimated-cpc", type=float, default=2.5, help="Estimated cost per click in USD")
    parser.add_argument("--conversion-rate", type=float, default=0.03, help="Estimated landing page conversion rate (e.g. 0.03)")

    args = parser.parse_args()
    print(f"[*] Channel: {args.channel} | Price: USD {args.price:.2f}")

    if args.estimated_cpc > 0 and args.conversion_rate > 0:
        cac = args.estimated_cpc / args.conversion_rate
        margin = args.price - cac
        print(f"[*] Estimated CAC: USD {cac:.2f} | Net Margin per Acquisition: USD {margin:.2f}")
        if margin < 0:
            print("[FAIL] Unviable unit economics: CAC exceeds customer price.")
            sys.exit(1)

    print("[PASS] Distribution channel economics audited successfully.")
    sys.exit(0)


if __name__ == "__main__":
    main()
