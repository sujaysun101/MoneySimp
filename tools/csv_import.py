"""CSV transaction import parser for MoneySimp (Mint/bank exports).

Pure stdlib. Preview-first: parse returns rows plus errors, commits nothing.
Duplicate key is (date, amount_cents, normalized merchant).
"""
import csv, io, re
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation

@dataclass(frozen=True)
class Row:
    date: str
    merchant: str
    amount_cents: int
    category: str
    @property
    def dedupe_key(self):
        return (self.date, self.amount_cents, re.sub(r"\s+", " ", self.merchant.strip().lower()))

def _cents(raw: str) -> int:
    cleaned = raw.strip().replace("$", "").replace(",", "")
    if cleaned.startswith("(") and cleaned.endswith(")"):
        cleaned = "-" + cleaned[1:-1]
    return int((Decimal(cleaned) * 100).to_integral_value())

def parse_csv(text: str, category_map: dict[str, str] | None = None):
    category_map = {k.lower(): v for k, v in (category_map or {}).items()}
    reader = csv.DictReader(io.StringIO(text))
    fields = {f.lower().strip(): f for f in (reader.fieldnames or [])}
    def col(*names):
        for n in names:
            if n in fields: return fields[n]
        raise ValueError(f"missing column, expected one of {names}")
    d, m, a = col("date"), col("merchant", "description", "name"), col("amount")
    c = fields.get("category")
    rows, errors, seen = [], [], set()
    for i, raw in enumerate(reader, start=2):
        try:
            row = Row(raw[d].strip(), raw[m].strip(), _cents(raw[a]),
                      category_map.get((raw[c] or "").strip().lower(),
                                       (raw[c] or "Uncategorized").strip()) if c else "Uncategorized")
        except (InvalidOperation, AttributeError, ValueError) as e:
            errors.append(f"line {i}: {e}"); continue
        if row.dedupe_key in seen:
            errors.append(f"line {i}: duplicate skipped"); continue
        seen.add(row.dedupe_key); rows.append(row)
    return rows, errors

def apply_rules(rows, rules):
    """rules: [(merchant_substring, category)] user-editable, first match wins."""
    out = []
    for r in rows:
        cat = next((c for sub, c in rules if sub.lower() in r.merchant.lower()), r.category)
        out.append(Row(r.date, r.merchant, r.amount_cents, cat))
    return out
