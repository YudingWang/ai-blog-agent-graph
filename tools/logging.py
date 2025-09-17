import os, csv, datetime
from typing import Dict

def append_post_log(row: Dict, path: str = "data/post_log.csv"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    file_exists = os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        from csv import DictWriter
        writer = DictWriter(f, fieldnames=[
            "timestamp","title","focus_keyword","post_id","slug","url","status"
        ])
        if not file_exists:
            writer.writeheader()
        writer.writerow({"timestamp": datetime.datetime.utcnow().isoformat(), **row})
