"""Transparent ranking separate from OWL reasoning."""
from difflib import SequenceMatcher
from datetime import date

DEFAULT_WEIGHTS = {"category":25,"color":20,"brand":15,"location":20,"description":10,"date":10}

def _text_ratio(a, b):
    a, b = (a or "").strip().lower(), (b or "").strip().lower()
    return 1.0 if a and a == b else (SequenceMatcher(None, a, b).ratio() if a and b else 0.0)

def score_candidate(lost, found, weights=None):
    """Calculate transparent similarity; this never confirms ownership."""
    w = weights or DEFAULT_WEIGHTS
    factors = {
        "category": 1.0 if (lost.get("category") or "").lower() == (found.get("category") or "").lower() else 0.0,
        "color": _text_ratio(lost.get("color"), found.get("color")),
        "brand": _text_ratio(lost.get("brand"), found.get("brand")),
        "location": _text_ratio(lost.get("location"), found.get("location")),
        "description": _text_ratio(lost.get("description"), found.get("description")),
        "date": 1.0 if lost.get("report_date") and found.get("report_date") and str(lost["report_date"]) == str(found["report_date"]) else 0.35,
    }
    denom = sum(w[k] for k in factors)
    score = round(100 * sum(factors[k] * w[k] for k in factors) / denom) if denom else 0
    matches = [k.title() for k,v in factors.items() if v >= .75]
    differences = [k.title() for k,v in factors.items() if v < .45]
    return {"score":score,"characteristics":matches,"differences":differences,"factors":factors,
            "missing": [k.title() for k in factors if not lost.get(k if k != "date" else "report_date") or not found.get(k if k != "date" else "report_date")]}

def rank_candidates(lost, candidates, weights=None):
    """Attach ranking details and sort highest confidence first."""
    out=[]
    for c in candidates:
        result=score_candidate(lost,c,weights)
        out.append({**c,"match":result})
    return sorted(out,key=lambda x:x["match"]["score"],reverse=True)
