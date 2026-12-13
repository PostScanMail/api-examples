#!/usr/bin/env python3
"""Minimal PostScan Mail webhook receiver using only the Python standard library."""

import hashlib
import hmac
import json
import os
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(os.environ.get("PORT", "8000"))
WEBHOOK_SECRET = os.environ.get("PSM_WEBHOOK_SECRET")
MAX_CLOCK_SKEW_SECONDS = 5 * 60

if not WEBHOOK_SECRET:
    raise RuntimeError(
        "Set PSM_WEBHOOK_SECRET to the secret_key returned at webhook registration."
    )


class WebhookHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/webhooks/postscanmail":
            self.send_error(404, "Not found")
            return

        try:
            content_length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self.send_error(400, "Invalid Content-Length")
            return

        raw_body = self.rfile.read(content_length)
        timestamp = self.headers.get("X-PostScanMail-Timestamp")
        signature = self.headers.get("X-PostScanMail-Signature")

        if not self._verify_signature(raw_body, timestamp, signature):
            self.send_error(401, "Invalid webhook signature")
            return

        try:
            event = json.loads(raw_body)
        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_error(400, "Invalid JSON")
            return

        event_id = event.get("event_id") or self.headers.get(
            "X-PostScanMail-Event-Id"
        )
        event_name = event.get("event_name") or self.headers.get(
            "X-PostScanMail-Event"
        )

        # Persist event_id with your application before doing work. Ignore duplicates.
        print(f"Verified PostScan Mail webhook: id={event_id}, name={event_name}")

        # Acknowledge quickly. Process long-running work asynchronously after persisting.
        self.send_response(204)
        self.end_headers()

    @staticmethod
    def _verify_signature(raw_body, timestamp, signature):
        if not timestamp or not signature:
            return False

        try:
            timestamp_seconds = int(timestamp)
        except ValueError:
            return False

        if abs(int(time.time()) - timestamp_seconds) > MAX_CLOCK_SKEW_SECONDS:
            return False

        signed_content = timestamp.encode("utf-8") + b"." + raw_body
        digest = hmac.new(
            WEBHOOK_SECRET.encode("utf-8"), signed_content, hashlib.sha256
        ).hexdigest()
        expected = "sha256=" + digest
        return hmac.compare_digest(expected, signature)

    def log_message(self, format_string, *args):
        # Avoid logging request bodies or signature values.
        super().log_message(format_string, *args)


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", PORT), WebhookHandler)
    print(f"Webhook receiver listening on port {PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping webhook receiver")
    finally:
        server.server_close()
