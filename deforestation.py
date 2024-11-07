import numpy as np
from datetime import datetime
class DeforestationTracker:
    def __init__(s): s.records = []; s.alerts = []
    def add(s, record):
        s.records.append({{**record, "timestamp": datetime.now().isoformat()}})
        s._check_alerts(record)
    def _check_alerts(s, record):
        for metric, threshold in {'traceability_pct': 100, 'geo_verification': 95, 'risk_assessment': 90}.items():
            val = record.get(metric, None)
            if val is not None:
                if metric in {'geo_verification', 'risk_assessment', 'traceability_pct'}:
                    if val < threshold: s.alerts.append({{"metric": metric, "value": val, "threshold": threshold, "severity": "critical" if val < threshold*0.9 else "warning"}})
                else:
                    if val > threshold: s.alerts.append({{"metric": metric, "value": val, "threshold": threshold, "severity": "critical" if val > threshold*1.2 else "warning"}})
    def summary(s):
        if not s.records: return {{"count": 0}}
        vals = {{}}
        for r in s.records:
            for k, v in r.items():
                if isinstance(v, (int, float)): vals.setdefault(k, []).append(v)
        stats = {{k: {{"mean": round(np.mean(v),2), "min": round(min(v),2), "max": round(max(v),2)}} for k,v in vals.items()}}
        return {{"count": len(s.records), "alerts": len(s.alerts), "critical": sum(1 for a in s.alerts if a["severity"]=="critical"), "stats": stats}}
if __name__=="__main__":
    t = DeforestationTracker()
    for i in range(20):
        t.add({"traceability_pct": np.random.normal(92, 5), "geo_verification": np.random.normal(88, 6), "risk_assessment": np.random.normal(85, 8)})
    print(t.summary())
    for a in t.alerts[:3]: print(a)
