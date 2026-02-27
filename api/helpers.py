# helper functions

import time
import requests
from config import FULL_URL, DEFAULT_HEADERS, VALID_PHONE, VALID_PASSWORD

def post(body: dict, extra_headers: dict = None) -> tuple[dict | None, int | None, float]:
    """Make a POST request. Returns (json_body, status_code, elapsed_ms)."""
    headers = DEFAULT_HEADERS.copy()
    if extra_headers:
        headers.update(extra_headers)
    start = time.monotonic()
    try:
        r = requests.post(FULL_URL, json=body, headers=headers, timeout=10)
        elapsed = (time.monotonic() - start) * 1000
        try:
            return r.json(), r.status_code, elapsed
        except Exception:
            return None, r.status_code, elapsed
    except Exception as e:
        elapsed = (time.monotonic() - start) * 1000
        return None, None, elapsed


def valid_body(phone=VALID_PHONE, password=VALID_PASSWORD) -> dict:
    return {"emailOrPhone": phone, "password": password}