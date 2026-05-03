# REWAI Wholesale Deal Calculator 🏠💰

**Open-source real estate wholesale calculator** — quickly compute Maximum Allowable Offer (MAO) and determine if a deal is viable.

Built by [REWAI Holdings](https://undercontract.us) — we help homeowners sell fast for cash across Texas, Colorado, Tennessee, Pennsylvania, Georgia, Ohio, Florida, and Arizona.

## What It Does

The wholesale deal calculator uses the industry-standard **70% Rule** to compute your Maximum Allowable Offer:

```
MAO = (ARV × 0.70) − Repairs − Assignment Fee
```

It breaks down:
- ✅ **MAO** — the most you should offer
- ✅ **Viability** — is this deal worth pursuing (≥63% ARV)?
- ✅ **Cash Buyer Spread** — what a flipper could make
- ✅ **Profit Margin** — your fee as percentage of MAO

## Quick Start

```bash
# Clone the repo
git clone https://github.com/REWAI-holdings/deal-calculator.git
cd deal-calculator

# Run it (no dependencies beyond Python 3.8+)
python deal_calculator.py --arv 250000 --repairs 35000 --fee 15000
```

### Example Output

```
==================================================
  REWAI WHOLESALE DEAL CALCULATOR
==================================================
  After Repair Value (ARV):    $250,000.00
  Estimated Repairs:           $35,000.00
  Desired Assignment Fee:      $15,000.00
--------------------------------------------------
  MAX ALLOWABLE OFFER (MAO):   $125,000.00
--------------------------------------------------
  MAO as % of ARV:             50.0%
  Profit Margin:               12.0%
  Cash Buyer Spread:           $90,000.00
  Viable Deal (≥63% ARV)?:     ❌ NO — offer lower or find a better deal
==================================================
```

### JSON Output

```bash
python deal_calculator.py --arv 300000 --repairs 20000 --fee 15000 --json
```

```json
{
  "arv": 300000.0,
  "repairs": 20000.0,
  "assignment_fee": 15000.0,
  "mao": 175000.0,
  "wholesale_pct": 0.5833
}
```

## Installation

### From Source
```bash
git clone https://github.com/REWAI-holdings/deal-calculator.git
cd deal-calculator
python deal_calculator.py --help
```

### One-Liner (No Clone Needed)
```bash
curl -sSL https://raw.githubusercontent.com/REWAI-holdings/deal-calculator/main/deal_calculator.py | python3 - --arv 200000 --repairs 30000 --fee 12000
```

## Use Cases

| Use Case | Command |
|----------|---------|
| Quick MAO check | `--arv 200000 --repairs 30000 --fee 10000` |
| Batch deal screening (JSON) | `--arv 200000 --repairs 30000 --fee 10000 --json` |
| Adjust 70% rule | `--arv 200000 --repairs 30000 --pct 0.65` |
| CI/CD deal pipeline | pipe JSON output to your CRM/analytics |

## Formula Deep Dive

The **70% Rule** is the gold standard in wholesaling:

1. **ARV × 0.70** — leave 30% for the end buyer's profit, holding costs, and closing costs
2. **− Repairs** — subtract estimated rehab costs
3. **− Assignment Fee** — your wholesale profit

If MAO ≥ 63% of ARV, the deal is worth pursuing. Below that, your offer is probably too high or the spread is too thin.

## Cities We Serve

| State | Cities (#) |
|-------|-----------|
| Texas | El Paso, San Antonio, Dallas, Houston, Fort Worth, Austin, Arlington, Corpus Christi, Plano, Lubbock |
| Colorado | Denver, Colorado Springs, Aurora, Lakewood, Fort Collins, Pueblo, Westminster |
| Tennessee | Memphis, Nashville, Knoxville, Chattanooga, Clarksville |
| Pennsylvania | Philadelphia, Pittsburgh, Allentown, Erie, Reading |
| Georgia | Atlanta, Columbus, Augusta, Savannah, Athens |
| Ohio | Columbus, Cleveland, Cincinnati, Toledo, Akron |
| Florida | Jacksonville, Miami, Tampa, Orlando, St. Petersburg |
| Arizona | Phoenix, Tucson, Mesa, Chandler, Glendale |

**41 cities across 8 states — we buy houses in any condition.**

## Contributing

Pull requests welcome! Ideas:
- Add DSCR (Debt Service Coverage Ratio) calculator
- CRM/webhook integration for deal pipelines
- Comp analysis integration
- Mobile-friendly web UI

## License

MIT License — free for personal and commercial use.

---

**[undercontract.us](https://undercontract.us)** — We Buy Houses Fast, As-Is, Cash Offers
