
"""Upcoming bills ordering and duplicate charge detection."""
from dataclasses import dataclass
@dataclass
class Bill: name:str; amount:float; due_date:str
def upcoming_bills(bills):
    return sorted(bills, key=lambda b: b.due_date)
def find_duplicates(existing, incoming):
    seen={(c["amount"],c["date"],c["merchant"]) for c in existing}
    return [c for c in incoming if (c["amount"],c["date"],c["merchant"]) in seen]
def import_charges(existing, incoming):
    dupes=find_duplicates(existing,incoming); skipped=len(dupes)
    kept=[c for c in incoming if c not in dupes]
    return existing+kept, skipped
