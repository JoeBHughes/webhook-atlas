"""A webhook receiver for Mux and Twitch, using only the Python standard library.

Run it:   MUX_WEBHOOK_SECRET=... TWITCH_WEBHOOK_SECRET=... python receiver.py
Endpoints: POST /webhooks/mux and POST /webhooks/twitch on port 8000.
"""

import json
import os
import queue
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from verify_mux import verify_mux
from verify_twitch import verify_twitch

MUX_SECRET = os.environ.get("MUX_WEBHOOK_SECRET", "")
TWITCH_SECRET = os.environ.get("TWITCH_WEBHOOK_SECRET", "")

# Both platforms can deliver the same message more than once. Keep the IDs you've seen.
# In production, store them somewhere shared and durable, with an expiry.
seen_ids: set[str] = set()

# Respond first, then do the slow work. A worker reads from this queue.
work: "queue.Queue[tuple[str, dict]]" = queue.Queue()


class Receiver(BaseHTTPRequestHandler):
    def reply(self, status, body=b"", content_type="text/plain"):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        raw_body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.path == "/webhooks/mux":
            self.handle_mux(raw_body)
        elif self.path == "/webhooks/twitch":
            self.handle_twitch(raw_body)
        else:
            self.reply(404)

    def handle_mux(self, raw_body):
        if not verify_mux(raw_body, self.headers.get("Mux-Signature", ""), MUX_SECRET):
            return self.reply(403)
        event = json.loads(raw_body)
        if event["id"] not in seen_ids:
            seen_ids.add(event["id"])
            work.put(("mux", event))
        self.reply(200)

    def handle_twitch(self, raw_body):
        if not verify_twitch(dict(self.headers), raw_body, TWITCH_SECRET):
            return self.reply(403)
        kind = self.headers.get("Twitch-Eventsub-Message-Type")
        body = json.loads(raw_body)
        if kind == "webhook_callback_verification":
            # Return the challenge string as is: no JSON, no quotes.
            return self.reply(200, body["challenge"].encode())
        if kind == "revocation":
            work.put(("twitch-revocation", body))
            return self.reply(204)
        message_id = self.headers.get("Twitch-Eventsub-Message-Id")
        if message_id not in seen_ids:
            seen_ids.add(message_id)
            work.put(("twitch", body))
        self.reply(204)

    def log_message(self, *args):
        pass


def make_server(port=8000):
    return ThreadingHTTPServer(("127.0.0.1", port), Receiver)


if __name__ == "__main__":
    print("Listening on http://127.0.0.1:8000")
    make_server().serve_forever()
