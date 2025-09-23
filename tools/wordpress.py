import base64, os, re, requests
from typing import Dict, Any, Optional
from config import settings

def _slugify(title: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9\s-]", "", title).strip().lower()
    s = re.sub(r"[\s_-]+", "-", s)
    return s[:80].strip("-")

def _wp_auth_headers(json: bool = False) -> Dict[str, str]:
    headers = {
        "User-Agent": settings.wp_user_agent,
    }
    if json:
        headers["Content-Type"] = "application/json; charset=utf-8"
    if settings.wp_auth_header:
        headers["Authorization"] = settings.wp_auth_header
    elif settings.wp_username and settings.wp_password:
        token = base64.b64encode(f"{settings.wp_username}:{settings.wp_password}".encode()).decode()
        headers["Authorization"] = f"Basic {token}"

    if settings.wp_publish_key:
        headers["X-Publish-Key"] = settings.wp_publish_key
    
    return headers

def publish_post(
    title: str,
    content_html: str,
    meta_title: str,
    meta_description: str,
    focus_keyword: str,
    status: str = "draft",
    featured_media_id: Optional[int] = None,   
) -> Dict[str, Any]:
    if not settings.wp_base_url:
        raise ValueError("WP_BASE_URL not set")
    posts_url = f"{settings.wp_base_url}/wp-json/wp/v2/posts"
    headers = _wp_auth_headers(json=True)
    payload = {"title": title, "content": content_html, "status": status}
    if featured_media_id:                                  
        payload["featured_media"] = int(featured_media_id)

    r = requests.post(posts_url, headers=headers, json=payload, timeout=60)
    if r.status_code not in (200, 201):
        raise RuntimeError(f"WP create failed: {r.status_code} {r.text[:200]}")

    data = r.json()
    post_id = data.get("id")
    slug = data.get("slug") or _slugify(title)
    url  = data.get("link") or f"{settings.wp_base_url}/{slug}/"
    status_resp = data.get("status", status)

    if settings.wp_rankmath_enable:
        meta_url = f"{settings.wp_base_url}/wp-json/rankmath/v1/updateMeta"
        meta_payload = {
            "objectID": post_id,
            "objectType": "post",
            "meta": {
                "rank_math_title": meta_title[:60],
                "rank_math_description": meta_description[:160],
                "rank_math_focus_keyword": focus_keyword,
            },
        }
        r2 = requests.post(meta_url, headers=_wp_auth_headers(json=True), json=meta_payload, timeout=60)
        if r2.status_code not in (200, 201):
            print(f"[warn] RankMath meta update failed: {r2.status_code} {r2.text[:200]}")
    return {"id": post_id, "slug": slug, "url": url, "status": status_resp}

def save_preview_html(slug: str, html: str) -> str:
    base = "data/preview"
    os.makedirs(base, exist_ok=True)
    path = os.path.join(base, f"{slug}.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return f"file://{os.path.abspath(path)}"
