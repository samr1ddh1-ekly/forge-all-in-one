#!/usr/bin/env python3
"""
finances-os · Stage 1: SMS parser
Input : SMS Backup & Restore XML export (Android)
Output: transactions.csv — date, amount, type, merchant, bank, raw_body

Usage:
    python sms-parser.py sms-backup.xml
    python sms-parser.py sms-backup.xml --output my-transactions.csv

Privacy: processes locally only. No amounts or personal data leave this machine.
"""
import sys
import re
import csv
import argparse
from pathlib import Path
from datetime import datetime
import defusedxml.ElementTree as ET

OUTPUT_DEFAULT = "transactions.csv"

# Match sender IDs by bank suffix — telecom prefix (AM-, VK-, BP-, etc.) varies
BANK_PATTERNS = {
    "HDFC":    r"HDFCBK|HDFCBN|HDFCCC",
    "SBI":     r"SBIBNK|SBICRD|SBI-",
    "ICICI":   r"ICICIB|ICICIC|ICICI",
    "Axis":    r"AXISBK|AXISBN|AXISCC",
    "Kotak":   r"KOTAKB|KOTAK",
    "PNB":     r"PNBBNK|PNBSMS",
    "BOI":     r"BOISMS|BANKOI",
    "Canara":  r"CANARABNK|CNRBNK",
    "IndusInd":r"INDBNK|INDUSLNK",
    "Yes":     r"YESBNK|YESBKS",
    "Paytm":   r"PAYTMB|PYTMBNK",
    "PhonePe": r"PHONEPE|PHPE",
    "GPay":    r"GPAYBNK",
    "Amazon":  r"AMAZON|AMZPAY",
}

# Amount extraction — handles: INR 1,234.56 / Rs 1234 / Rs. 1,234.56 / INR1234.56
AMOUNT_RE = re.compile(
    r"(?:INR|Rs\.?)\s*([\d,]+(?:\.\d{1,2})?)",
    re.IGNORECASE,
)

# Transaction type keywords
DEBIT_RE  = re.compile(r"\b(debited|debit|spent|withdrawn|transferred|paid|purchase)\b", re.I)
CREDIT_RE = re.compile(r"\b(credited|credit|received|refund|cashback|deposited)\b", re.I)

# Merchant extraction patterns (order matters — first match wins)
MERCHANT_PATTERNS = [
    re.compile(r"at\s+([A-Z][A-Za-z0-9 &'.\-]{2,40?}?)(?:\s+on\s|\s+for\s|\.|\Z)", re.I),
    re.compile(r"(?:to|for)\s+([A-Z][A-Za-z0-9 &'.\-]{2,40?}?)(?:\s+on\s|\.|\Z)", re.I),
    re.compile(r"towards\s+([A-Za-z0-9 &'.\-]{2,40?}?)(?:\s+on\s|\.|\Z)", re.I),
]


def detect_bank(address: str) -> str:
    addr_upper = address.upper()
    for bank, pattern in BANK_PATTERNS.items():
        if re.search(pattern, addr_upper):
            return bank
    return "Unknown"


def extract_amount(body: str) -> str | None:
    m = AMOUNT_RE.search(body)
    if not m:
        return None
    return m.group(1).replace(",", "")


def extract_type(body: str) -> str:
    if DEBIT_RE.search(body):
        return "debit"
    if CREDIT_RE.search(body):
        return "credit"
    return "unknown"


def extract_merchant(body: str) -> str:
    for pattern in MERCHANT_PATTERNS:
        m = pattern.search(body)
        if m:
            candidate = m.group(1).strip().rstrip(".,")
            if 2 < len(candidate) < 50:
                return candidate
    return ""


def parse_xml(xml_path: Path) -> list[dict]:
    try:
        tree = ET.parse(xml_path)
    except ET.ParseError as e:
        print(f"[error] Could not parse XML: {e}", file=sys.stderr)
        sys.exit(1)

    root = tree.getroot()
    transactions = []

    for sms in root.iter("sms"):
        address = sms.get("address", "")
        body    = sms.get("body", "")
        date_ms = sms.get("date", "0")

        bank = detect_bank(address)
        if bank == "Unknown":
            continue  # skip non-bank SMSes

        amount = extract_amount(body)
        if not amount:
            continue  # skip SMSes without a parseable amount

        txn_type = extract_type(body)
        merchant = extract_merchant(body)

        try:
            dt = datetime.fromtimestamp(int(date_ms) / 1000)
            date_str = dt.strftime("%Y-%m-%d")
            time_str = dt.strftime("%H:%M")
        except (ValueError, OSError):
            date_str = ""
            time_str = ""

        transactions.append({
            "date":     date_str,
            "time":     time_str,
            "amount":   amount,
            "type":     txn_type,
            "merchant": merchant,
            "bank":     bank,
            "sender":   address,
        })

    return transactions


def write_csv(transactions: list[dict], out_path: Path) -> None:
    fieldnames = ["date", "time", "amount", "type", "merchant", "bank", "sender"]
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(transactions)


def summarise(transactions: list[dict]) -> None:
    if not transactions:
        print("No bank transactions found.")
        return

    dates  = [t["date"] for t in transactions if t["date"]]
    debits  = [float(t["amount"]) for t in transactions if t["type"] == "debit"]
    credits = [float(t["amount"]) for t in transactions if t["type"] == "credit"]

    print(f"\nParsed {len(transactions)} transactions")
    if dates:
        print(f"Date range : {min(dates)} → {max(dates)}")
    print(f"Debits     : {len(debits)} transactions")
    print(f"Credits    : {len(credits)} transactions")
    print(f"Unknown    : {len(transactions) - len(debits) - len(credits)} transactions")
    banks = {}
    for t in transactions:
        banks[t["bank"]] = banks.get(t["bank"], 0) + 1
    for bank, count in sorted(banks.items(), key=lambda x: -x[1]):
        print(f"  {bank}: {count}")
    print()


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse SMS Backup & Restore XML → transactions.csv")
    parser.add_argument("xml_file", help="Path to SMS Backup & Restore XML export")
    parser.add_argument("--output", default=OUTPUT_DEFAULT, help=f"Output CSV path (default: {OUTPUT_DEFAULT})")
    args = parser.parse_args()

    xml_path = Path(args.xml_file)
    if not xml_path.exists():
        print(f"[error] File not found: {xml_path}", file=sys.stderr)
        sys.exit(1)

    out_path = Path(args.output)

    print(f"Reading {xml_path.name} ...")
    transactions = parse_xml(xml_path)
    transactions.sort(key=lambda t: t["date"])

    write_csv(transactions, out_path)
    print(f"Written  {out_path}")
    summarise(transactions)


if __name__ == "__main__":
    main()
