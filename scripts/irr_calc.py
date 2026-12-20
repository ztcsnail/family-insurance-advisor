#!/usr/bin/env python3
"""Deterministic IRR & marginal IRR calculator for insurance cashflows.

Usage:
  python3 irr_calc.py --cashflows -2470,-2470,49400
  python3 irr_calc.py --annual-premium 2470 --years 16 --horizon 43 --payout 49400 --surrender-now 2230
"""

import argparse
import json
import sys


def npv(rate: float, cashflows: list[float]) -> float:
    return sum(cf / ((1.0 + rate) ** t) for t, cf in enumerate(cashflows))


def compute_irr(cashflows: list[float], low: float = -0.99, high: float = 5.0, tol: float = 1e-10) -> float | None:
    if not any(c < 0 for c in cashflows) or not any(c > 0 for c in cashflows):
        return None
    f_low = npv(low, cashflows)
    f_high = npv(high, cashflows)
    if f_low * f_high > 0:
        return None
    for _ in range(200):
        mid = (low + high) / 2.0
        f_mid = npv(mid, cashflows)
        if abs(f_mid) < tol:
            return mid
        if f_low * f_mid <= 0:
            high, f_high = mid, f_mid
        else:
            low, f_low = mid, f_mid
    return (low + high) / 2.0


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute full-cycle or marginal IRR for insurance policies.")
    parser.add_argument("--cashflows", help="Comma-separated annual cashflows starting at t=0 (outflows negative, inflows positive).")
    parser.add_argument("--annual-premium", type=float, help="Annual premium outflow (positive number).")
    parser.add_argument("--years", type=int, help="Number of remaining annual premium payments starting at t=0 (or t=1 if --surrender-now is set).")
    parser.add_argument("--horizon", type=int, help="Year index t when maturity/surrender payout occurs.")
    parser.add_argument("--payout", type=float, help="Lump-sum payout at horizon (positive number).")
    parser.add_argument("--surrender-now", type=float, default=0.0, help="Opportunity cost at t=0 (current cash value forfeited if continuing).")
    args = parser.parse_args()

    if args.cashflows:
        cfs = [float(x.strip()) for x in args.cashflows.split(",") if x.strip()]
    elif args.annual_premium is not None and args.years is not None and args.horizon is not None and args.payout is not None:
        cfs = [0.0] * (args.horizon + 1)
        if args.surrender_now > 0:
            cfs[0] -= args.surrender_now
            for t in range(1, args.years + 1):
                if t <= args.horizon:
                    cfs[t] -= args.annual_premium
        else:
            for t in range(0, args.years):
                if t <= args.horizon:
                    cfs[t] -= args.annual_premium
        cfs[args.horizon] += args.payout
    else:
        parser.error("Provide either --cashflows or (--annual-premium, --years, --horizon, --payout).")

    irr = compute_irr(cfs)
    out = {
        "periods": len(cfs) - 1,
        "total_outflow": round(-sum(c for c in cfs if c < 0), 2),
        "total_inflow": round(sum(c for c in cfs if c > 0), 2),
        "irr_percent": round(irr * 100.0, 4) if irr is not None else None,
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
