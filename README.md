# 2027 E-Commerce Fee Math & Profit Calculator Templates

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-ihtiht-2027-ecommerce-fee-math-f265f979/badge.svg)](https://www.tensorblock.co/mcp/servers/github-ihtiht-2027-ecommerce-fee-math-f265f979)

Open-source **2027** reference rate tables (CSV) and a formula-driven **Excel / Google Sheets workbook** (`2027-ecommerce-fee-calculator.xlsx`) for Amazon FBA, TikTok Shop (US/UK), Etsy, Shopify, USPS/UPS/FedEx DIM weight, landed import costs, and break-even ROAS.

Maintained by **[MarginVerge](https://marginverge.com/)** — 100% free, zero-signup interactive calculators updated for published 2027 schedules.

## Quick Start (Google Sheets — No Download Needed)

- **Open & Make a Copy:** [2027 E-Commerce Fee Calculator (Google Sheets)](https://docs.google.com/spreadsheets/d/11ON0J1u-7fH3ZYfsUaa7WukSokDaAglla9BbJg6dBoE/copy)
- **Interactive Web Calculators (Zero Signup):** [marginverge.com](https://marginverge.com/)
- **Live Remote MCP Server (Zero-Auth, Streamable HTTP):** `https://marginverge.com/mcp`

## Connect Your AI Agent (Free Remote MCP Server)

No API key, no signup, no local install required. Point **Claude Desktop**, **Cursor**, **ChatGPT Connectors**, or any MCP client to our public HTTP endpoint:

```json
{
  "mcpServers": {
    "marginverge-2027-fees": {
      "url": "https://marginverge.com/mcp"
    }
  }
}
```

**Discovery card:** [`https://marginverge.com/.well-known/mcp.json`](https://marginverge.com/.well-known/mcp.json)

**5 Exposed Tools:**
1. `compare_2027_marketplace_fees` — Amazon FBA (Jan 15, 2027 + 3.5% US fuel surcharge), TikTok Shop (US 6% / UK 9% + creator %), Etsy (listing + 6.5% txn + processing + 12%/15% Offsite Ads), and Shopify DTC side-by-side.
2. `calculate_2027_dim_weight` — Jan 15, 2027 Amazon US FBA size tiers (Small/Med/Large/XL Bulky + handling flags), UPS/FedEx/DHL (`÷139`), and **USPS 1,728 in³ cutoff** (`÷166` only above 1 ft³).
3. `calculate_2027_fba_storage_and_low_inv` — Feb 1, 2027 unified monthly storage tiers (`0–180d`, `181–270d`, `271–365d`, `366+d`, Q4 add-on, Apparel) + `<28-day` Low-Inventory-Level Fee exposure.
4. `calculate_break_even_roas` — Pre-ad contribution margin, Break-Even ROAS, Break-Even ACoS %, Max CPA, and target-margin ROAS.
5. `calculate_2027_landed_cost` — FOB-to-warehouse landed unit cost with international freight, HS duty/tariffs, customs brokerage, insurance, and UK/EU VAT.

## What's Included

- **`2027-ecommerce-fee-calculator.xlsx`** (Excel & Google Sheets compatible, 4 tabs):
  1. `Overview` — Effective-date index & direct links to free web calculators
  2. `Fee Comparator 2027` — Side-by-side net profit across Amazon FBA, TikTok Shop US, Etsy (standard vs. mandatory 12% Offsite Ads), and Shopify Payments
  3. `DIM & Storage Feb 2027` — Live dimensional weight formulas (`÷139` Amazon/UPS/FedEx/DHL, `÷166` USPS >1,728 in³) + Feb 1, 2027 unified storage vs. `<28-day` low-inventory fee model
  4. `Landed Cost & ROAS 2027` — FOB-to-warehouse landed cost with FY2027 CBP MPF (`0.3464%`, `$34.58–$670.86`) & HMF (`0.125%`) + break-even ROAS/ACoS math
- **`data/` CSV Reference Tables:**
  - [`data/amazon-fba-storage-2027.csv`](data/amazon-fba-storage-2027.csv) — Feb 1, 2027 Unified Monthly Storage Fee schedule
  - [`data/amazon-low-inventory-2027.csv`](data/amazon-low-inventory-2027.csv) — Feb 1, 2027 `<28-day` Low-Inventory-Level Fee bands
  - [`data/marketplace-fees-2027.csv`](data/marketplace-fees-2027.csv) — Core 2027 referral, transaction & payment rates
  - [`data/inbound-placement-2027.csv`](data/inbound-placement-2027.csv) — 2027 Amazon Inbound Placement Service Fee bands

## Free Interactive Web Calculators (No Signup)

| Calculator | Link |
| --- | --- |
| Cross-Platform Marketplace Fee Comparator | https://marginverge.com/fee-comparator |
| 2027 DIM Weight & Box-Shrink Optimizer | https://marginverge.com/dim-weight-calculator |
| Inventory Reorder & Feb 1 Storage Planner (Post-Stocky) | https://marginverge.com/inventory-reorder-calculator |
| Returns Cost & Returnless Refund ("Keep It") Calculator | https://marginverge.com/returns-cost-calculator |
| TikTok Shop Creator Affiliate & Sample ROI Calculator | https://marginverge.com/tiktok-affiliate-calculator |
| Amazon FBA Inbound Placement Split Optimizer | https://marginverge.com/inbound-placement-calculator |
| Landed Cost, Import Duty & Tariff Calculator | https://marginverge.com/landed-cost-calculator |
| Break-Even ROAS, ACoS & Max CPA Calculator | https://marginverge.com/roas-calculator |
| Amazon FBA vs. FBM Profit Calculator | https://marginverge.com/fba-vs-fbm-calculator |
| Bundle & Discount Margin Calculator | https://marginverge.com/bundle-discount-calculator |

Free responsive iframe embeds for blogs & agencies: https://marginverge.com/embed-widgets

## Quick 2027 Key Effective Dates

- **Jan 1, 2027:** TikTok Shop US reverts temporary 2026 high-value & LIVE auction promos to standard 6% / 5% rates.
- **Jan 15, 2027:** Amazon US FBA shifts to 4 Bulky + 6 Oversize tiers (+$0.19 avg/unit; 3.5% fuel surcharge continues) & aligned Returns Processing Fees.
- **Jan 17, 2027:** USPS Ground Advantage rate adjustments take effect (+5.9% base, 11.0% fuel surcharge).
- **Feb 1, 2027:** Amazon US Unified Monthly Storage Fee (`$0.78` → `$2.78` → `$6.68` → `$7.68+/ft³`) & two-sided `<28-day` Low-Inventory-Level Fee test take effect.
- **Jul 1, 2027:** US Section 321 `$800` de minimis statutory repeal date (already suspended since Aug 29, 2025).

## Disclaimer

Rate tables reflect published 2027 marketplace schedules as of December 29, 2026 for planning purposes. Always confirm final per-ASIN charges inside Amazon Seller Central, TikTok Seller Center, Etsy Shop Manager, or your carrier account before placing bulk purchase orders.

## License

MIT — see [`LICENSE`](LICENSE). Contributions and rate-card PRs welcome!
