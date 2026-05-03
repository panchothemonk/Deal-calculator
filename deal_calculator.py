#!/usr/bin/env python3
"""
REWAI Wholesale Deal Calculator
================================
Open-source real estate wholesale calculator — calculates Maximum Allowable Offer (MAO)
and estimated assignment fee profit for wholesale deals.

Formula: MAO = (ARV × 0.70) − Repairs − Assignment Fee

Usage:
    python deal_calculator.py --arv 250000 --repairs 35000 --fee 15000
    python deal_calculator.py --arv 180000 --repairs 25000 --fee 10000 --json
"""

import argparse
import json
import sys
from dataclasses import dataclass, asdict
from typing import Optional


@dataclass
class DealAnalysis:
    """Results of a wholesale deal analysis."""

    arv: float  # After Repair Value
    repairs: float  # Estimated repair costs
    assignment_fee: float  # Desired assignment fee (profit)
    mao: float  # Maximum Allowable Offer
    wholesale_pct: float  # Percentage of ARV — rule of thumb threshold

    @property
    def profit_margin(self) -> float:
        """Return profit margin as percentage of MAO."""
        return (self.assignment_fee / self.mao * 100) if self.mao > 0 else 0.0

    @property
    def is_viable(self) -> bool:
        """Check if the deal fits the 70% rule (MAO ≥ 65% of ARV is a green flag)."""
        return self.wholesale_pct >= 0.63

    @property
    def cash_buyer_spread(self) -> float:
        """How much a cash buyer could make flipping this (ARV - repairs - mao)."""
        return self.arv - self.repairs - self.mao


def calculate_mao(arv: float, repairs: float, assignment_fee: float, arv_pct: float = 0.70) -> DealAnalysis:
    """
    Calculate Maximum Allowable Offer using the standard wholesaling formula.

    MAO = (ARV × arv_pct) − Repairs − Assignment Fee

    Args:
        arv: After Repair Value
        repairs: Estimated repair costs
        assignment_fee: Desired assignment fee
        arv_pct: ARV percentage (default 0.70 = 70% rule)

    Returns:
        DealAnalysis with full breakdown
    """
    if arv <= 0:
        raise ValueError("ARV must be greater than $0")
    if repairs < 0:
        raise ValueError("Repairs cannot be negative")
    if assignment_fee < 0:
        raise ValueError("Assignment fee cannot be negative")

    mao = round((arv * arv_pct) - repairs - assignment_fee, 2)
    wholesale_pct = round(mao / arv, 4)

    return DealAnalysis(
        arv=arv,
        repairs=repairs,
        assignment_fee=assignment_fee,
        mao=mao,
        wholesale_pct=wholesale_pct,
    )


def format_currency(amount: float) -> str:
    """Format a float as USD currency string."""
    return f"${amount:,.2f}"


def print_analysis(analysis: DealAnalysis) -> None:
    """Pretty-print a deal analysis to the terminal."""
    print("\n" + "=" * 50)
    print("  REWAI WHOLESALE DEAL CALCULATOR")
    print("=" * 50)
    print(f"  After Repair Value (ARV):    {format_currency(analysis.arv)}")
    print(f"  Estimated Repairs:           {format_currency(analysis.repairs)}")
    print(f"  Desired Assignment Fee:      {format_currency(analysis.assignment_fee)}")
    print("-" * 50)
    print(f"  MAX ALLOWABLE OFFER (MAO):   {format_currency(analysis.mao)}")
    print("-" * 50)
    print(f"  MAO as % of ARV:             {analysis.wholesale_pct:.1%}")
    print(f"  Profit Margin:               {analysis.profit_margin:.1f}%")
    print(f"  Cash Buyer Spread:           {format_currency(analysis.cash_buyer_spread)}")
    print(f"  Viable Deal (≥63% ARV)?:     {'✅ YES' if analysis.is_viable else '❌ NO — offer lower or find a better deal'}")
    print("=" * 50)

    if not analysis.is_viable:
        print("\n💡 TIP: Try reducing your assignment fee, negotiating lower repairs,")
        print(f"   or targeting properties where ARV is at least {format_currency(analysis.mao / 0.63)}.")
        print(f"   Current offer would need to be ~{format_currency(analysis.arv * 0.63)} to hit 63% threshold.")

    print()


def main():
    parser = argparse.ArgumentParser(
        description="REWAI Wholesale Deal Calculator — Calculate Maximum Allowable Offer",
        epilog="Learn more at https://undercontract.us",
    )
    parser.add_argument(
        "--arv", type=float, required=True, help="After Repair Value (e.g., 250000)"
    )
    parser.add_argument(
        "--repairs", type=float, required=True, help="Estimated repair costs (e.g., 35000)"
    )
    parser.add_argument(
        "--fee",
        type=float,
        default=10000,
        help="Desired assignment fee / wholesale profit (default: 10000)",
    )
    parser.add_argument(
        "--pct",
        type=float,
        default=0.70,
        help="ARV percentage for MAO calculation (default: 0.70 for 70%% rule)",
    )
    parser.add_argument("--json", action="store_true", help="Output results as JSON")

    args = parser.parse_args()

    try:
        analysis = calculate_mao(args.arv, args.repairs, args.fee, args.pct)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(asdict(analysis), indent=2))
    else:
        print_analysis(analysis)

    # Exit with non-zero if deal isn't viable (useful for scripting)
    if not analysis.is_viable:
        sys.exit(2)


if __name__ == "__main__":
    main()
