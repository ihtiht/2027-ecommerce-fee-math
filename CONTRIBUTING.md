# Contributing to 2027-ecommerce-fee-math

Contributions that keep the 2027 fee tables, calculator workbook, and MCP server metadata accurate are welcome!

## Submitting 2027 Rate-Card Updates

1. **Cite official sources:** In your pull request description, link to the official marketplace or carrier announcement (e.g., Amazon Seller Central News, TikTok Shop Academy, Etsy Seller Handbook, USPS Notice 123, CBP FY2027 user fee notice) and state the effective date.
2. **CSV formatting rules (`data/*.csv`):**
   - Keep UTF-8 encoding with consistent column counts across every row.
   - Use plain numeric values (no `$` signs, `%` signs, or commas inside numeric columns).
   - Use ISO 8601 dates (`YYYY-MM-DD`) in `effective_date` columns.
   - Leave unconfirmed cells blank rather than guessing or interpolating rates, and note them in the PR description.
3. **Keep artifacts in sync:** When changing a rate in `data/*.csv`, check whether the matching assumptions or worked examples in `2027-ecommerce-fee-calculator.xlsx` and `README.md` also need updating.
4. **MCP metadata (`server.json`):** Keep `version`, `transport.url`, and `tools` aligned with the tool list in `README.md`.

## Running Verification Locally

This repository includes a zero-dependency verification script using only the Python 3 standard library:

```bash
python3 scripts/verify_repo.py
```

The script checks:

- All `data/*.csv` files parse cleanly, have consistent column counts, non-empty required fields, valid non-negative numeric values, and valid ISO dates.
- `server.json` is valid JSON with required fields, `https://` URLs, a valid `transport` object, and unique tool names matching `README.md`.
- `2027-ecommerce-fee-calculator.xlsx` is a valid ZIP/OOXML archive with all expected sheets (`Overview`, `Fee Comparator 2027`, `DIM & Storage Feb 2027`, `Landed Cost & ROAS 2027`) and parseable worksheet XML.
- All internal relative links in `README.md` resolve to existing files.

GitHub Actions runs this check automatically on pushes and pull requests to `main` via [`.github/workflows/verify.yml`](.github/workflows/verify.yml).

## Items Flagged for Human Verification (Jan 1, 2027 Audit)

If you have confirmed Seller Central or MCP Registry documentation for any of these, PRs are especially appreciated:

- `data/amazon-low-inventory-2027.csv`: Row 5 (`Small / Medium Bulky`, `Up to 50 lb`) has a blank `lowest_band_under_14_days_usd_per_unit` value.
- `data/inbound-placement-2027.csv`: Confirm the weight band between `Large Standard (<=12 oz)` and `Large Standard (1-2 lb)` (12–16 oz), and whether `Small Bulky` / `XL Bulky` (Jan 15, 2027 4-tier Bulky structure) have separate placement rates.
- `2027-ecommerce-fee-calculator.xlsx` (`DIM & Storage Feb 2027`, row 13): The worked example uses `360` units on hand at `600 units/mo` (18 days of supply) with the `$0.36/unit` rate (which corresponds to the `21–27 days` band in `data/amazon-low-inventory-2027.csv`); confirm whether the label or rate should be adjusted.
- `server.json`: Uses a custom lightweight schema (`displayName`, `transport`, `auth`, `tools`); evaluate whether to migrate or dual-publish for the official MCP Registry schema (`$schema`, reverse-DNS `name`, `repository` object, `remotes` array).
