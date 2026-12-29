import numpy as np
import pandas as pd

def summarize_logs(logs: list[dict]) -> dict:
    if not logs:
        return {"count": 0, "total_hours": 0.0, "avg_hours": 0.0, "total_cost": 0.0}
    df = pd.DataFrame(logs)
    hours = df["hours"].to_numpy(dtype=float)
    costs = df["cost"].to_numpy(dtype=float)
    return {
        "count": len(df),
        "total_hours": float(np.sum(hours)),
        "avg_hours": float(np.mean(hours)),
        "total_cost": float(np.sum(costs)),
    }
