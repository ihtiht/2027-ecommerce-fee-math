#!/usr/bin/env python3
"""Zero-dependency repository verification script for 2027-ecommerce-fee-math.

Validates:
  1. All CSV files in data/*.csv (structure, column counts, required fields,
     numeric values, ISO effective dates).
  2. server.json (valid JSON, required fields, transport URL, tool list,
     and parity with README.md).
  3. 2027-ecommerce-fee-calculator.xlsx (valid ZIP/OOXML archive, expected
     sheets, parseable worksheet XML).
  4. Internal relative markdown links in README.md resolve to existing files.

Exit codes:
  0 - All checks passed (informational warnings allowed).
  1 - One or more validation errors detected.
"""

from __future__ import annotations

import csv
import datetime as dt
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

# Schema definitions for known CSV files in data/.
# "optional_empty" lists numeric columns where a blank value emits a warning
# (pending official rate-card confirmation) instead of a hard failure.
CSV_SCHEMAS: dict[str, dict[str, set[str]]] = {
    "amazon-fba-storage-2027.csv": {
        "required": {
            "inventory_age",
            "standard_jan_sep_usd_per_cuft",
            "bulky_oversize_jan_sep_usd_per_cuft",
            "q4_addon_standard_usd",
            "q4_addon_bulky_usd",
            "effective_date",
        },
        "numeric": {
            "standard_jan_sep_usd_per_cuft",
            "bulky_oversize_jan_sep_usd_per_cuft",
            "q4_addon_standard_usd",
            "q4_addon_bulky_usd",
        },
        "date": {"effective_date"},
        "optional_empty": set(),
    },
    "amazon-low-inventory-2027.csv": {
        "required": {
            "size_tier_2027",
            "shipping_weight",
            "days_21_to_27_usd_per_unit",
            "effective_date",
        },
        "numeric": {
            "days_21_to_27_usd_per_unit",
            "lowest_band_under_14_days_usd_per_unit",
        },
        "date": {"effective_date"},
        "optional_empty": {"lowest_band_under_14_days_usd_per_unit"},
    },
    "marketplace-fees-2027.csv": {
        "required": {
            "channel",
            "referral_or_transaction_pct",
            "payment_processing_pct",
            "fixed_fee_usd",
            "notable_2027_rule",
        },
        "numeric": {
            "referral_or_transaction_pct",
            "payment_processing_pct",
            "fixed_fee_usd",
        },
        "date": set(),
        "optional_empty": set(),
    },
    "inbound-placement-2027.csv": {
        "required": {
            "size_weight_tier_2027",
            "minimal_split_1_fc_usd",
            "partial_split_2_3_fcs_usd",
            "amazon_optimized_4_5_fcs_usd",
        },
        "numeric": {
            "minimal_split_1_fc_usd",
            "partial_split_2_3_fcs_usd",
            "amazon_optimized_4_5_fcs_usd",
        },
        "date": set(),
        "optional_empty": set(),
    },
}

EXPECTED_XLSX_SHEETS = [
    "Overview",
    "Fee Comparator 2027",
    "DIM & Storage Feb 2027",
    "Landed Cost & ROAS 2027",
]

REQUIRED_SERVER_FIELDS = [
    "name",
    "displayName",
    "version",
    "description",
    "homepage",
    "repository",
    "license",
    "transport",
    "auth",
    "tools",
]


def check_csv_files(errors: list[str], warnings: list[str]) -> int:
    data_dir = REPO_ROOT / "data"
    if not data_dir.is_dir():
        errors.append("Missing data/ directory.")
        return 0

    csv_files = sorted(data_dir.glob("*.csv"))
    if not csv_files:
        errors.append("No CSV files found in data/.")
        return 0

    for path in csv_files:
        rel = path.relative_to(REPO_ROOT)
        schema = CSV_SCHEMAS.get(path.name)
        try:
            with path.open("r", encoding="utf-8", newline="") as fh:
                reader = csv.reader(fh)
                rows = list(reader)
        except Exception as exc:  # pragma: no cover - defensive
            errors.append(f"{rel}: failed to read/parse CSV ({exc}).")
            continue

        if len(rows) < 2:
            errors.append(f"{rel}: expected header plus at least one data row.")
            continue

        headers = rows[0]
        if any(not h.strip() for h in headers):
            errors.append(f"{rel}: header contains empty column name.")
            continue
        if len(headers) != len(set(headers)):
            errors.append(f"{rel}: header contains duplicate column names.")
            continue

        expected_cols = len(headers)
        for line_idx, row in enumerate(rows[1:], start=2):
            if len(row) != expected_cols:
                errors.append(
                    f"{rel}:{line_idx}: expected {expected_cols} columns, got {len(row)}."
                )
                continue

            record = dict(zip(headers, row))
            for col, raw in record.items():
                val = raw.strip()
                if schema is None:
                    if val == "":
                        warnings.append(f"{rel}:{line_idx}: empty value in '{col}'.")
                    continue

                if col in schema["required"] and val == "":
                    errors.append(f"{rel}:{line_idx}: required field '{col}' is empty.")
                    continue

                if col in schema["optional_empty"] and val == "":
                    warnings.append(
                        f"{rel}:{line_idx}: '{col}' is blank (needs verification)."
                    )
                    continue

                if col in schema["numeric"] and val != "":
                    try:
                        num = float(val)
                        if num < 0:
                            errors.append(
                                f"{rel}:{line_idx}: '{col}' must be non-negative (got {val})."
                            )
                    except ValueError:
                        errors.append(
                            f"{rel}:{line_idx}: '{col}' is not a valid number (got {val!r})."
                        )

                if col in schema["date"] and val != "":
                    try:
                        dt.date.fromisoformat(val)
                    except ValueError:
                        errors.append(
                            f"{rel}:{line_idx}: '{col}' is not a valid ISO date YYYY-MM-DD (got {val!r})."
                        )

        if schema is not None:
            missing_cols = schema["required"] - set(headers)
            if missing_cols:
                errors.append(
                    f"{rel}: missing expected column(s): {sorted(missing_cols)}."
                )

    return len(csv_files)


def check_server_json(errors: list[str], warnings: list[str], readme_text: str) -> None:
    path = REPO_ROOT / "server.json"
    if not path.is_file():
        errors.append("Missing server.json.")
        return

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"server.json: invalid JSON ({exc}).")
        return

    if not isinstance(data, dict):
        errors.append("server.json: top-level value must be a JSON object.")
        return

    for field in REQUIRED_SERVER_FIELDS:
        if field not in data or data[field] in ("", None, [], {}):
            errors.append(f"server.json: missing or empty required field '{field}'.")

    transport = data.get("transport")
    if isinstance(transport, dict):
        if not transport.get("type"):
            errors.append("server.json: transport.type is missing or empty.")
        t_url = transport.get("url", "")
        if not (isinstance(t_url, str) and t_url.startswith("https://")):
            errors.append(
                f"server.json: transport.url must be an https:// URL (got {t_url!r})."
            )
    else:
        errors.append("server.json: 'transport' must be an object.")

    for url_field in ("homepage", "repository"):
        val = data.get(url_field, "")
        if not (isinstance(val, str) and val.startswith("https://")):
            errors.append(
                f"server.json: '{url_field}' must be an https:// URL (got {val!r})."
            )

    tools = data.get("tools")
    if isinstance(tools, list):
        if not all(isinstance(t, str) and t.strip() for t in tools):
            errors.append("server.json: all entries in 'tools' must be non-empty strings.")
        elif len(tools) != len(set(tools)):
            errors.append("server.json: 'tools' contains duplicate entries.")
        for tool in tools:
            if isinstance(tool, str) and readme_text and tool not in readme_text:
                warnings.append(
                    f"server.json: tool '{tool}' is not documented in README.md."
                )
    else:
        errors.append("server.json: 'tools' must be a list of tool names.")


def check_xlsx(errors: list[str]) -> list[str]:
    path = REPO_ROOT / "2027-ecommerce-fee-calculator.xlsx"
    if not path.is_file():
        errors.append("Missing 2027-ecommerce-fee-calculator.xlsx.")
        return []

    if not zipfile.is_zipfile(path):
        errors.append("2027-ecommerce-fee-calculator.xlsx: not a valid ZIP/XLSX archive.")
        return []

    found_sheets: list[str] = []
    with zipfile.ZipFile(path, "r") as zf:
        bad_entry = zf.testzip()
        if bad_entry is not None:
            errors.append(
                f"2027-ecommerce-fee-calculator.xlsx: corrupted archive entry '{bad_entry}'."
            )
            return []

        names = set(zf.namelist())
        for required_member in (
            "[Content_Types].xml",
            "xl/workbook.xml",
            "xl/_rels/workbook.xml.rels",
        ):
            if required_member not in names:
                errors.append(
                    f"2027-ecommerce-fee-calculator.xlsx: missing '{required_member}'."
                )
                return []

        ns = {
            "s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        }
        try:
            wb = ET.fromstring(zf.read("xl/workbook.xml"))
            rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        except ET.ParseError as exc:
            errors.append(
                f"2027-ecommerce-fee-calculator.xlsx: XML parse error in workbook metadata ({exc})."
            )
            return []

        rid_to_target = {
            rel.attrib["Id"]: rel.attrib["Target"]
            for rel in rels
            if "Id" in rel.attrib and "Target" in rel.attrib
        }

        for sh in wb.findall(".//s:sheet", ns):
            name = sh.attrib.get("name", "")
            rid = sh.attrib.get(f"{{{ns['r']}}}id", "")
            found_sheets.append(name)
            target = rid_to_target.get(rid)
            if not target:
                errors.append(
                    f"2027-ecommerce-fee-calculator.xlsx: sheet '{name}' has missing relationship '{rid}'."
                )
                continue
            member = target.lstrip("/")
            if not member.startswith("xl/"):
                member = f"xl/{member}"
            if member not in names:
                errors.append(
                    f"2027-ecommerce-fee-calculator.xlsx: sheet '{name}' target '{member}' missing in archive."
                )
                continue
            try:
                ET.fromstring(zf.read(member))
            except ET.ParseError as exc:
                errors.append(
                    f"2027-ecommerce-fee-calculator.xlsx: XML parse error in '{member}' ({exc})."
                )

    for expected in EXPECTED_XLSX_SHEETS:
        if expected not in found_sheets:
            errors.append(
                f"2027-ecommerce-fee-calculator.xlsx: missing expected sheet '{expected}'."
            )

    return found_sheets


def check_readme_links(errors: list[str], readme_text: str) -> int:
    link_pattern = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    checked = 0
    for match in link_pattern.finditer(readme_text):
        raw_target = match.group(1).strip()
        if not raw_target or raw_target.startswith(
            ("http://", "https://", "mailto:", "#")
        ):
            continue
        target_path_str = raw_target.split("#", 1)[0]
        if not target_path_str:
            continue
        resolved = (REPO_ROOT / target_path_str).resolve()
        checked += 1
        if not resolved.exists():
            errors.append(
                f"README.md: broken relative link '{raw_target}' (does not exist)."
            )
    return checked


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    readme_path = REPO_ROOT / "README.md"
    if not readme_path.is_file():
        errors.append("Missing README.md.")
        readme_text = ""
    else:
        readme_text = readme_path.read_text(encoding="utf-8")

    csv_count = check_csv_files(errors, warnings)
    check_server_json(errors, warnings, readme_text)
    sheets = check_xlsx(errors)
    link_count = check_readme_links(errors, readme_text) if readme_text else 0

    print("2027-ecommerce-fee-math repository verification")
    print("=" * 49)
    print(f"CSV files checked:      {csv_count}")
    print(f"XLSX sheets verified:   {len(sheets)} ({', '.join(sheets) if sheets else 'none'})")
    print(f"README relative links:  {link_count}")
    print("server.json:            checked")

    if warnings:
        print(f"\nWarnings ({len(warnings)}):")
        for w in warnings:
            print(f"  [WARN] {w}")

    if errors:
        print(f"\nErrors ({len(errors)}):")
        for e in errors:
            print(f"  [ERROR] {e}")
        print("\nResult: FAILED")
        return 1

    print("\nResult: PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
