import hashlib
import hmac
import json
import logging
from datetime import datetime, timezone
from typing import Any, Optional

import httpx

from app.config.settings import settings

logger = logging.getLogger(__name__)


class WebhookService:
    EVENTS = [
        "infection_detected",
        "sterilization_failure",
        "instrument_recall",
    ]

    def __init__(self):
        self.webhook_urls = settings.WEBHOOK_URLS
        self.secret = settings.WEBHOOK_SECRET

    async def send_event(
        self,
        event_type: str,
        payload: dict[str, Any],
        target_urls: Optional[list[str]] = None,
    ) -> list[dict[str, Any]]:
        if event_type not in self.EVENTS:
            logger.warning(f"Unknown webhook event type: {event_type}")
            return []

        urls = target_urls or self.webhook_urls
        if not urls:
            logger.info(f"No webhook URLs configured for event: {event_type}")
            return []

        event_data = {
            "event": event_type,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "data": payload,
        }

        body = json.dumps(event_data, default=str)
        headers = {
            "Content-Type": "application/json",
            "X-SterileGuard-Event": event_type,
        }

        if self.secret:
            signature = hmac.new(
                self.secret.encode(),
                body.encode(),
                hashlib.sha256,
            ).hexdigest()
            headers["X-SterileGuard-Signature"] = f"sha256={signature}"

        results = []
        async with httpx.AsyncClient(timeout=10.0) as client:
            for url in urls:
                try:
                    response = await client.post(url, content=body, headers=headers)
                    results.append({
                        "url": url,
                        "status": response.status_code,
                        "success": response.is_success,
                    })
                except Exception as e:
                    logger.error(f"Webhook delivery failed to {url}: {str(e)}")
                    results.append({
                        "url": url,
                        "status": None,
                        "success": False,
                        "error": str(e),
                    })

        return results
