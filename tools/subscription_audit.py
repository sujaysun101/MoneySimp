"""Audit recurring subscriptions: normalize costs and flag waste."""
from dataclasses import dataclass
@dataclass
class Subscription:
    name: str
    amount_cents: int
    period: str
    last_used_days_ago: int = 0
PERIODS_PER_YEAR = {"weekly": 52, "monthly": 12, "quarterly": 4, "yearly": 1}
def monthly_cost_cents(sub):
    if sub.period not in PERIODS_PER_YEAR:
        raise ValueError(f"unknown period: {sub.period}")
    return round(int(sub.amount_cents) * PERIODS_PER_YEAR[sub.period] / 12)
def annual_cost_cents(sub):
    if sub.period not in PERIODS_PER_YEAR:
        raise ValueError(f"unknown period: {sub.period}")
    return int(sub.amount_cents) * PERIODS_PER_YEAR[sub.period]
def total_monthly_cents(subs):
    return sum(monthly_cost_cents(s) for s in subs)
def unused_subscriptions(subs, idle_days=30):
    """Subscriptions not used in at least idle_days, priciest monthly cost first."""
    idle = [s for s in subs if int(s.last_used_days_ago) >= idle_days]
    return sorted(idle, key=lambda s: (-monthly_cost_cents(s), s.name.lower()))
def potential_monthly_savings_cents(subs, idle_days=30):
    return sum(monthly_cost_cents(s) for s in unused_subscriptions(subs, idle_days))
