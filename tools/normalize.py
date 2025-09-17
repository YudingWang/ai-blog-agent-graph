import re

def _title_case(s: str) -> str:
    small = {"a","an","the","and","or","but","for","nor","on","at","to","from","by","of","in"}
    parts = re.split(r"(\s+|-)", s.strip())
    out=[]
    for i, token in enumerate(parts):
        if token in {" ", "\t", "\n", "-"}:
            out.append(token); continue
        if i==0 or i==len(parts)-1 or token.lower() not in small:
            out.append(token[:1].upper()+token[1:])
        else:
            out.append(token.lower())
    return "".join(out)

def strip_h1(html: str) -> str:
    return re.sub(r"(?is)<h1[^>]*>.*?</h1>", "", html)

def sanitize_title(s: str) -> str:
    # 防止模型把 <h1> 包到标题里
    return re.sub(r"(?is)<[^>]+>", "", s).strip()

def minimally_boost_keyword(html: str, kw: str, min_times: int=6) -> str:
    # 轻量插入关键句，避免硬堆；仅当出现次数很少时做增补
    count = len(re.findall(re.escape(kw), html, re.I))
    if count >= min_times:
        return html
    paras = re.split(r"(?i)(</p>)", html)
    inject = min_times - count
    for i in range(0, len(paras), 2):
        if inject <= 0: break
        if re.search(r"(?i)<p>.*?</p>", paras[i]):
            paras[i] = re.sub(r"(?i)</p>$", f" We also cover {kw} in detail.</p>", paras[i])
            inject -= 1
    return "".join(paras)

def capitalize_first_letter_in_first_paragraph(html: str) -> str:
    """
    把正文第一个 <p> ... </p> 中出现的第一个“字母/汉字”等可见字符强制大写一次。
    - 不会动标题；只处理正文的第一个段落
    - 若已是大写或非拉丁字符，不会有副作用
    """
    # 找第一个段落的内容
    m = re.search(r"(?is)<p\b[^>]*>(.*?)</p>", html)
    if not m:
        return html

    start, end = m.span(1)  # 段落内容的起止（不含 <p> 标签本身）
    inner = html[start:end]

    # 在段落内容里找到第一个非标签的可见字符并大写（尽量只改一个字符）
    n = re.search(r"([A-Za-z\u4e00-\u9fff])", inner)  # 兼容中英文；需要可再扩展
    if not n:
        return html

    i = n.start()
    inner_new = inner[:i] + inner[i].upper() + inner[i+1:]

    return html[:start] + inner_new + html[end:]

def postprocess(draft: dict, focus_kw: str) -> dict:
    title = sanitize_title(draft.get("title",""))
    meta_title = sanitize_title(draft.get("meta_title") or title)
    meta_desc  = draft.get("meta_desc","")
    html       = draft.get("html","")

    title = _title_case(title)
    meta_title = _title_case(meta_title)
    html = strip_h1(html)

    html = capitalize_first_letter_in_first_paragraph(html)
    html = minimally_boost_keyword(html, focus_kw, min_times=6)

    draft.update({"title": title, "meta_title": meta_title, "meta_desc": meta_desc, "html": html})
    return draft


