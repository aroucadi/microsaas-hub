#!/usr/bin/env python3
"""
audit_unit_economics.py — Unit Economics and Cash Accounting Auditor for microsaas-metrics.

Audits true net retained cash after Stripe processing fees, fulfillment COGS, and API infrastructure costs.
Zero-dependency Python 3 standard library script.

Exit codes:
  0 — Net cash margin healthy (>= 40%)
  1 — Net cash margin below economic circuit breaker threshold (< 40%)
  2 — Argument or input error
"""

import argparse
import sys

STRIPE_PERCENT = 0.029
STRIPE_FIXED = 0.30
MIN_MARGIN_THRESHOLD = 0.40


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit micro-SaaS unit economics and net retained cash")
    parser.add_argument("--gross-price", type=float, default=29.0, help="Gross price charged to customer in USD")
    parser.add_argument("--cogs", type=float, default=2.0, help="Third-party API / printing / fulfillment cost in USD")
    parser.add_argument("--server-cost", type=float, default=0.20, help="Allocated compute and database cost per unit in USD")

    args = parser.parse_args()
    stripe_fee = (args.gross_price * STRIPE_PERCENT) + STRIPE_FIXED
    total_cost = stripe_fee + args.cogs + args.server_cost
    net_cash = args.gross_price - total_cost
    margin_pct = (net_cash / args.gross_price) if args.gross_price > 0 else 0.0

    print(f"[*] Gross Price: USD {args.gross_price:.2f}")
    print(f"[*] Stripe Fee: USD {stripe_fee:.2f} | COGS: USD {args.cogs:.2f} | Infra: USD {args.server_cost:.2f}")
    print(f"[*] Net Retained Cash: USD {net_cash:.2f} ({margin_pct * 100:.1f}%)")

    if margin_pct < MIN_MARGIN_THRESHOLD:
        print(f"[FAIL] Net margin {margin_pct * 100:.1f}% below minimum 40.0% circuit breaker threshold.")
        sys.exit(1)

    print("[PASS] Unit economics healthy and sustainable.")
    sys.exit(0)


if __name__ == "__main__":
    main()
