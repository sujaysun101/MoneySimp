"""Non-TS Python exact-Decimal double-entry ledger validator for MoneySimp."""

from __future__ import annotations

import os
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Any


@dataclass(frozen=True)
class PostedEntrySummary:
    entry_id: str
    total_debits: str
    total_credits: str
    line_count: int


def validate_double_entry(entry_id: str, lines: list[dict[str, Any]]) -> PostedEntrySummary:
    """Validate that debits exactly equal credits with positive finite Decimal amounts."""
    if not entry_id or not entry_id.strip():
        raise ValueError("entry_id must be non-empty")
    if len(lines) < 2 or len(lines) > 200:
        raise ValueError("journal entry must contain between 2 and 200 lines")

    debits = Decimal("0.00")
    credits = Decimal("0.00")
    for i, line in enumerate(lines):
        account = str(line.get("account_code", "")).strip()
        side = str(line.get("side", "")).strip().lower()
        if not account:
            raise ValueError(f"line[{i}]: account_code is required")
        if side not in ("debit", "credit"):
            raise ValueError(f"line[{i}]: side must be 'debit' or 'credit'")
        try:
            amount = Decimal(str(line.get("amount", "")))
        except (InvalidOperation, ValueError) as exc:
            raise ValueError(f"line[{i}]: invalid amount") from exc
        if not amount.is_finite() or amount <= 0:
            raise ValueError(f"line[{i}]: amount must be finite and positive")
        q = amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        if side == "debit":
            debits += q
        else:
            credits += q

    if debits != credits:
        raise ValueError(f"unbalanced journal entry: debits={debits} != credits={credits}")

    return PostedEntrySummary(
        entry_id=entry_id.strip(),
        total_debits=str(debits),
        total_credits=str(credits),
        line_count=len(lines),
    )


def validate_auth_secret(secret: str | None = None) -> None:
    key = os.environ.get("MONEYSIMP_AUTH_SECRET", "") if secret is None else secret
    if not key or len(key.strip()) < 32:
        raise RuntimeError("MONEYSIMP_AUTH_SECRET must be at least 32 characters")
