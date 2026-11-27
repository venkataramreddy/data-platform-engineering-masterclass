"""Synthetic transaction ETL. Run: python examples/python/transaction_etl.py"""
import csv
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def transform(rows):
    seen = set()
    clean, rejected = [], []
    for row in rows:
        key = (row.get("transaction_id") or "").strip()
        try:
            amount = Decimal((row.get("amount") or "").strip())
            if not key or key in seen or amount <= 0 or not amount.is_finite():
                raise ValueError("missing/duplicate ID or invalid amount")
            if row.get("status") not in {"SUCCESS", "FAILED"}:
                raise ValueError("unknown status")
            seen.add(key)
            clean.append({**row, "transaction_id": key, "amount": amount})
        except (InvalidOperation, ValueError) as error:
            rejected.append((row, str(error)))
    return clean, rejected

def summarize(rows):
    totals = defaultdict(lambda: Decimal("0"))
    for row in rows:
        if row["status"] == "SUCCESS":
            totals[row["customer_id"]] += row["amount"]
    return dict(sorted(totals.items()))

def main():
    with (ROOT / "datasets" / "transactions.csv").open(newline="", encoding="utf-8") as handle:
        clean, rejected = transform(csv.DictReader(handle))
    print("valid:", len(clean), "rejected:", len(rejected))
    for customer, total in summarize(clean).items():
        print(customer, total)

if __name__ == "__main__":
    main()
