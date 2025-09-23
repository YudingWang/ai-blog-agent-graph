from app.config import settings
from typing import Optional

class Analytics:
    def __init__(self):
        self.enabled = bool(settings.posthog_key)
        self.client = None
        if self.enabled:
            try:
                from posthog import Posthog
                self.client = Posthog(api_key=settings.posthog_key, host=settings.posthog_host)
            except Exception as e:
                print(f"[analytics] posthog init failed: {e}")
                self.enabled = False

    def capture(self, distinct_id: str, event: str, properties: Optional[dict] = None):
        if not self.enabled or not self.client:
            return
        try:
            self.client.capture(distinct_id=distinct_id, event=event, properties=properties or {})
        except Exception as e:
            print(f"[analytics] capture failed: {e}")

analytics = Analytics()
