import os, base64, mimetypes, requests
from typing import Optional
from config import settings

def _auth_headers_bin():
    token = base64.b64encode(f"{settings.wp_username}:{settings.wp_password}".encode()).decode()
    return {"Authorization": f"Basic {token}"}

def _auth_headers_json():
    token = base64.b64encode(f"{settings.wp_username}:{settings.wp_password}".encode()).decode()
    return {"Authorization": f"Basic {token}", "Content-Type": "application/json; charset=utf-8"}

def upload_media(image_path: str, alt_text: Optional[str]=None) -> int:
    media_url = f"{settings.wp_base_url}/wp-json/wp/v2/media"
    filename = os.path.basename(image_path)
    mime = mimetypes.guess_type(filename)[0] or "image/jpeg"
    with open(image_path, "rb") as f:
        data = f.read()
    headers = _auth_headers_bin()
    headers.update({"Content-Disposition": f'attachment; filename="{filename}"', "Content-Type": mime})
    r = requests.post(media_url, headers=headers, data=data, timeout=120)
    r.raise_for_status()
    media_id = r.json().get("id")
    if alt_text:
        requests.post(f"{media_url}/{media_id}", headers=_auth_headers_json(), json={"alt_text": alt_text}, timeout=60)
    return int(media_id)
