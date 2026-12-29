import numpy as np
import pandas as pd


def summarize_logs(logs: list[dict]) -> dict:
    if not logs:
        return {
            "count": 0,
            "total_hours": 0.0,
            "avg_hours": 0.0,
            "total_cost": 0.0,
            "unique_topics": (),
        }

    df = pd.DataFrame(logs)
    hours = df["hours"].to_numpy(dtype=float)
    costs = df["cost"].to_numpy(dtype=float)
    unique_topics = tuple(sorted({str(t).strip() for t in df["topic"] if str(t).strip()}))

    return {
        "count": int(len(df)),
        "total_hours": round(float(np.sum(hours)), 2),
        "avg_hours": round(float(np.mean(hours)), 2),
        "total_cost": round(float(np.sum(costs)), 2),
        "unique_topics": unique_topics,
    }
