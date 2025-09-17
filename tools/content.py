import json, re
from typing import Dict
from langchain_openai import ChatOpenAI
from pathlib import Path

from pathlib import Path

def _build_prompt(keyword: str) -> str:
    template_path = Path("templates/article_prompt.md")
    text = template_path.read_text(encoding="utf-8")
    return text.replace("{{keyword}}", keyword)

def generate_article(llm: ChatOpenAI, keyword: str) -> Dict[str, str]:
    prompt = _build_prompt(keyword)
    sys = "Return ONLY valid JSON. Keys: title, meta_title, meta_desc, html."
    resp = llm.invoke([{"role":"system","content":sys},
                       {"role":"user","content":prompt}])
    raw = resp.content

    def try_parse(s: str):
        try:
            return json.loads(s)
        except Exception:
            m = re.search(r"\{[\s\S]*\}", s)
            if m:
                return json.loads(m.group(0))
            raise
    data = try_parse(raw)
    for k in ("title","meta_title","meta_desc","html"):
        data.setdefault(k, "")
    if not data["meta_title"]:
        data["meta_title"] = data["title"]
    if not data["meta_desc"]:
        data["meta_desc"] = f"{keyword} – overview and guide"
    return data
