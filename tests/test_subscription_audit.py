import sys; sys.path.insert(0, "tools")
import pytest
from subscription_audit import Subscription, monthly_cost_cents, annual_cost_cents, total_monthly_cents, unused_subscriptions, potential_monthly_savings_cents
SUBS = [Subscription("Music", 1200, "monthly", 2), Subscription("Cloud", 12000, "yearly", 90), Subscription("News", 500, "weekly", 45)]
def test_normalization():
    assert monthly_cost_cents(SUBS[0]) == 1200
    assert monthly_cost_cents(SUBS[1]) == 1000
    assert monthly_cost_cents(SUBS[2]) == round(500*52/12)
    assert annual_cost_cents(SUBS[1]) == 12000
def test_totals():
    assert total_monthly_cents(SUBS) == 1200 + 1000 + round(500*52/12)
def test_unused_and_savings():
    idle = unused_subscriptions(SUBS, 30)
    assert [s.name for s in idle] == ["News", "Cloud"]
    assert potential_monthly_savings_cents(SUBS, 30) == round(500*52/12) + 1000
    with pytest.raises(ValueError):
        monthly_cost_cents(Subscription("X", 100, "daily"))
