# Changelog

All notable changes to this repository are documented in this file.

## [Unreleased] — 2027-01-01

### Added
- `scripts/verify_repo.py`: Zero-dependency Python 3 verification script validating `data/*.csv`, `server.json`, `2027-ecommerce-fee-calculator.xlsx`, and `README.md` relative links.
- `.github/workflows/verify.yml`: GitHub Actions CI workflow running `python3 scripts/verify_repo.py` on push and pull requests to `main`.
- `CONTRIBUTING.md`: Contribution guide for 2027 rate-card updates, local verification, and open audit items.
- `CHANGELOG.md`: Repository history summary.

### Audited
- Cross-checked numbers, dates, URLs, and tool names across `README.md`, `server.json`, `data/*.csv`, and all 4 sheets of `2027-ecommerce-fee-calculator.xlsx`.
- Flagged four items for human verification (recorded in `CONTRIBUTING.md`) without altering unverified rate figures:
  1. Blank `lowest_band_under_14_days_usd_per_unit` for `Small / Medium Bulky` in `data/amazon-low-inventory-2027.csv`.
  2. Weight-band label gap (12 oz–1 lb) and 4-tier Bulky mapping in `data/inbound-placement-2027.csv`.
  3. Illustrative 18-day supply example using the 21–27 day `$0.36/unit` rate in `2027-ecommerce-fee-calculator.xlsx` (`DIM & Storage Feb 2027`, row 13).
  4. Lightweight custom `server.json` format vs. official MCP Registry schema conventions.

## [v2.9.5] — 2026-12-30

### Added
- Added zero-auth remote HTTP MCP server documentation in `README.md` (`https://marginverge.com/mcp`) and `server.json` metadata (`502ce07`).

## [Initial Release] — 2026-12-29

### Added
- Added 1-click Google Sheets copy link to `README.md` (`e8e494b`).
- Initial release of 2027 e-commerce fee math CSV reference tables (`data/*.csv`), formula-driven `2027-ecommerce-fee-calculator.xlsx` workbook (4 tabs), `README.md`, and MIT `LICENSE` (`74d51ee`).
