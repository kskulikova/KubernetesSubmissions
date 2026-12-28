#!/usr/bin/env python3
"""Generate a random string on startup, print it every 5 seconds with a timestamp,
and serve the current timestamp and the string as JSON over HTTP at GET /."""

import json
import os
import secrets
import string
import threading
import time
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

INTERVAL_SECONDS = 5
STRING_LENGTH = 16
DEFAULT_PORT = 8080


def generate_random_string(length: int = STRING_LENGTH) -> str:
    alphabet = string.ascii_letters + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(length))


def current_timestamp() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def make_handler(random_string: str) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            if self.path.split("?", 1)[0] != "/":
                self.send_error(404)
                return
            body = json.dumps(
                {"timestamp": current_timestamp(), "random_string": random_string}
            ).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    return Handler


def main() -> None:
    # Generated once at startup and kept in memory for the app's lifetime.
    random_string = generate_random_string()

    port = int(os.environ.get("PORT", DEFAULT_PORT))
    server = ThreadingHTTPServer(("", port), make_handler(random_string))
    # Serve in the background so the print loop below keeps running.
    threading.Thread(target=server.serve_forever, daemon=True).start()
    print(f"Server started in port {port}", flush=True)

    try:
        while True:
            print(f"{current_timestamp()} {random_string}", flush=True)
            time.sleep(INTERVAL_SECONDS)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()

