"""Budget rollover engine: unspent category budget rolls forward (capped),
overspend creates debt carried into next month. Pure functions, cents-safe."""
def rollover(budget, spent, cap_ratio=1.0, debt_carry=True):
    if budget<0 or spent<0: raise ValueError("amounts must be non-negative")
    leftover=round(budget-spent,2)
    if leftover>=0: return {"rollover":round(min(leftover,budget*cap_ratio),2),"debt":0.0,"forfeited":round(leftover-min(leftover,budget*cap_ratio),2)}
    return {"rollover":0.0,"debt":round(-leftover,2) if debt_carry else 0.0,"forfeited":0.0}
def next_month_allowance(base_budget, prior):
    return round(max(0.0, base_budget + prior["rollover"] - prior["debt"]),2)
def simulate(base_budget, monthly_spend, cap_ratio=1.0):
    allowance,rows=base_budget,[]
    for spent in monthly_spend:
        r=rollover(allowance,spent,cap_ratio); rows.append({"allowance":allowance,"spent":spent,**r})
        allowance=next_month_allowance(base_budget,r)
    return rows
