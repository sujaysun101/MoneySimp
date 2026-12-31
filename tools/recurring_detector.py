"""Detect recurring charges from transactions [{date,description,amount}].
Groups by normalized merchant + amount within tolerance, infers cadence."""
import re
from collections import defaultdict
from datetime import date
from statistics import median
def normalize(desc): return re.sub(r"[^a-z ]","",desc.lower()).strip()
def detect(txns, min_occurrences=3, amount_tol=0.02):
    groups=defaultdict(list)
    for t in txns: groups[normalize(t["description"])].append(t)
    out=[]
    for merchant,items in groups.items():
        if len(items)<min_occurrences: continue
        items=sorted(items,key=lambda x:x["date"]); amounts=[abs(float(i["amount"])) for i in items]
        med=median(amounts)
        if med==0 or max(abs(a-med)/med for a in amounts)>amount_tol: continue
        dates=[date.fromisoformat(i["date"]) for i in items]
        gaps=[(b-a).days for a,b in zip(dates,dates[1:])]; cadence=median(gaps)
        label="weekly" if 5<=cadence<=9 else "monthly" if 25<=cadence<=35 else "yearly" if 350<=cadence<=380 else "irregular"
        if label=="irregular": continue
        out.append({"merchant":merchant,"amount":round(med,2),"cadence":label,"occurrences":len(items),
                    "annual_cost":round(med*{"weekly":52,"monthly":12,"yearly":1}[label],2),"last_seen":items[-1]["date"]})
    return sorted(out,key=lambda x:-x["annual_cost"])
