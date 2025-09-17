import re, os
from langchain_openai import ChatOpenAI
from .state import AgentState
from config import settings
from tools.keywords import load_keywords, pick_first_keyword
from tools.content import generate_article
from tools.wordpress import publish_post, save_preview_html
from tools.logging import append_post_log
from tools.normalize import postprocess
from tools.media import upload_media
from tools.images import pick_random_image

llm = ChatOpenAI(
    model=settings.openai_model,
    api_key=settings.openai_api_key,
    temperature=1,   # settings.openai_temperature
    timeout=settings.openai_timeout,
    max_retries=settings.openai_max_retries
)

def node_pick_keyword(state: AgentState) -> AgentState:
    if not state.keyword:
        kws = load_keywords("data/keywords.csv")
        kw = pick_first_keyword(kws)
        state.keyword = kw
        print(f"[pick_keyword] keyword = {kw}")
    else:
        print(f"[pick_keyword] use provided keyword = {state.keyword}")
    return state

def node_generate(state: AgentState) -> AgentState:
    print("[generate] generating article...")
    draft = generate_article(llm, state.keyword)
    state.draft = draft
    print(f"[generate] title = {draft['title'][:80]}")
    return state

def _slugify(title: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9\s-]", "", title).strip().lower()
    s = re.sub(r"[\s_-]+", "-", s)
    return s[:80].strip("-")

def node_publish(state: AgentState, dry_run: bool=False) -> AgentState:
    if os.getenv('DRY_RUN','0') == '1':
        dry_run = True
    if not state.draft:
        raise ValueError("No draft to publish")

    title = state.draft["title"]
    html  = state.draft["html"]
    focus_kw = state.keyword
    meta_title = state.draft.get("meta_title") or title
    meta_desc  = state.draft.get("meta_desc") or f"{focus_kw} – generated"

    featured_id = None
    image_path = pick_random_image("images")   # 👈 pick from your folder
    if image_path and settings.wp_enabled and not dry_run:
        try:
            featured_id = upload_media(image_path, alt_text=title)
            print(f"[media] uploaded {image_path} → media_id={featured_id}")
        except Exception as e:
            print(f"[warn] media upload failed: {e}")

    if dry_run or (not settings.wp_enabled):
        slug = _slugify(title)
        url = save_preview_html(slug, html)
        post = {"id": None, "slug": slug, "url": url, "status": "preview"}
        print(f"[publish] dry-run or WP disabled -> saved preview: {url}")
    else:
        post = publish_post(
            title=title,
            content_html=html,
            meta_title=meta_title,
            meta_description=meta_desc,
            focus_keyword=focus_kw,
            status="publish" if settings.wp_publish_immediately else settings.default_status,
            featured_media_id=featured_id    # 👈 attach featured image if available
        )
        print(f"[publish] published: {post}")

    state.post = post
    return state

def node_record(state: AgentState) -> AgentState:
    if not (state.draft and state.post):
        raise ValueError("Missing draft or post")
    title = state.draft["title"]
    focus_kw = state.keyword or ""
    post = state.post
    append_post_log({
        "title": title,
        "focus_keyword": focus_kw,
        "post_id": str(post.get("id") or ""),
        "slug": post.get("slug",""),
        "url": post.get("url",""),
        "status": post.get("status","")
    })
    print(f"[record] logged mapping: {focus_kw} -> {post.get('url')}")
    return state

def node_postprocess(state: AgentState) -> AgentState:
    if not state.draft:
        raise ValueError("No draft to postprocess")
    state.draft = postprocess(state.draft, state.keyword or "")
    print(f"[postprocess] title = {state.draft['title'][:80]}")
    return state