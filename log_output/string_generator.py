#!/usr/bin/env python3
"""Generate a random string on startup and print it every 5 seconds with a timestamp."""

import secrets
import string
import time
from datetime import datetime, timezone

INTERVAL_SECONDS = 5
STRING_LENGTH = 16


def generate_random_string(length: int = STRING_LENGTH) -> str:
    alphabet = string.ascii_letters + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(length))


def main() -> None:
    # Generated once at startup and kept in memory for the app's lifetime.
    random_string = generate_random_string()

    try:
        while True:
            timestamp = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
            print(f"{timestamp} {random_string}", flush=True)
            time.sleep(INTERVAL_SECONDS)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()

