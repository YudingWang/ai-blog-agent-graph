import csv, os
from typing import List

def load_keywords(path: str) -> List[str]:
    if not os.path.exists(path):
        return []
    kws = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            kw = str(row.get("keyword","")).strip()
            if kw:
                kws.append(kw)
    seen, res = set(), []
    for k in kws:
        if k not in seen:
            res.append(k)
            seen.add(k)
    return res

def pick_first_keyword(kws: List[str]) -> str:
    if not kws:
        raise ValueError("No keywords found in data/keywords.csv")
    return kws[0]
