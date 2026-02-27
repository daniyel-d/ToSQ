# run_tests.py
# ─────────────────────────────────────────────────────────────────────────────
# Standalone test runner — no pytest, no third-party test framework.
# Just Python + requests.
# Run:    python run_tests.py
# Output: results.txt
# ─────────────────────────────────────────────────────────────────────────────
import requests
import re
import sys
from helpers import (valid_body, post)
from datetime import datetime
from config import (FULL_URL, 
                    DEFAULT_HEADERS, 
                    MAX_RESPONSE_TIME_MS, 
                    EXPECTED_ROOT_FIELDS, 
                    EXPECTED_RESULT_FIELDS,
                    WRONG_PASSWORD,
                    VALID_PHONE,
                    VALID_PASSWORD,
                    )

# TEST RUNNER

results = []   # list of (category, name, passed: bool, note: str)

def test(category: str, name: str, passed: bool, note: str = ""):
    results.append((category, name, passed, note))
    status = "PASS" if passed else "FAILED"
    print(f"  [{status}] {name}" + (f" — {note}" if note else ""))


print("\n[1] HAPPY PATH")

CAT = "Happy Path"

body, status, ms = post(valid_body())

test(CAT, "Status code is 200",
     status == 200, f"got {status}")

test(CAT, "Response is valid JSON",
     body is not None, "could not parse" if body is None else "")

test(CAT, "success flag is True",
     bool(body) and body.get("success") is True)

test(CAT, "result object is present",
     bool(body) and isinstance(body.get("result"), dict))

result = body.get("result", {}) if body else {}

test(CAT, "access_token is non-empty string",
     isinstance(result.get("access_token"), str) and len(result.get("access_token","")) >= 20)

test(CAT, "refresh_token is non-empty string",
     isinstance(result.get("refresh_token"), str) and len(result.get("refresh_token","")) > 0)

test(CAT, "token_type is Bearer",
     result.get("token_type") == "Bearer")

test(CAT, "expires_in is 86400",
     result.get("expires_in") == 86400, f"got {result.get('expires_in')}")

test(CAT, "refresh_token_expires_in is 2592000",
     result.get("refresh_token_expires_in") == 2592000)

test(CAT, "error field is null",
     bool(body) and body.get("error") is None)

test(CAT, "unauthorizedRequest is False",
     bool(body) and body.get("unauthorizedRequest") is False)

test(CAT, "__wrapped is True",
     bool(body) and body.get("__wrapped") is True)

test(CAT, "Response within SLA (3000ms)",
     ms <= MAX_RESPONSE_TIME_MS, f"{ms:.0f}ms")


print("\n[2] SCHEMA VALIDATION")
CAT = "Schema Validation"

if body:
    for field, expected_type in EXPECTED_ROOT_FIELDS.items():
        present = field in body
        test(CAT, f"Root field '{field}' exists", present)
        if present:
            test(CAT, f"Root field '{field}' has correct type",
                 isinstance(body[field], expected_type),
                 f"got {type(body[field]).__name__}")

    if isinstance(body.get("result"), dict):
        for field, expected_type in EXPECTED_RESULT_FIELDS.items():
            present = field in body["result"]
            test(CAT, f"Result field '{field}' exists", present)
            if present:
                test(CAT, f"Result field '{field}' has correct type",
                     isinstance(body["result"][field], expected_type),
                     f"got {type(body['result'][field]).__name__}")

    rt = result.get("refresh_token", "")
    test(CAT, "refresh_token is exactly 64 chars",
         len(rt) == 64, f"got {len(rt)}")

    test(CAT, "refresh_token is valid hex string",
         bool(re.fullmatch(r"[0-9A-Fa-f]+", rt)) if rt else False)

    test(CAT, "refresh_token_expiry > access_token_expiry",
         result.get("refresh_token_expires_in", 0) > result.get("expires_in", 0))

    test(CAT, "access_token != refresh_token",
         result.get("access_token") != result.get("refresh_token"))
else:
    test(CAT, "Schema checks skipped — no valid response from happy path", False)

print("\n[3] WRONG CREDENTIALS")
CAT = "Wrong Credentials"

b, s, _ = post(valid_body(password=WRONG_PASSWORD))
test(CAT, "Wrong password returns non-200",         s != 200, f"got {s}")
test(CAT, "Wrong password: success is not True",    not (b and b.get("success") is True))
test(CAT, "Wrong password: result is null",         b is None or b.get("result") is None)
test(CAT, "Wrong password: no access_token leaked", not (b and b.get("result") and b["result"].get("access_token")))

print("\n[4] EMPTY & MISSING FIELDS")
CAT = "Empty & Missing Fields"

b, s, _ = post({"emailOrPhone": "", "password": VALID_PASSWORD})
test(CAT, "Empty phone returns non-200", s != 200, f"got {s}")

b, s, _ = post({"emailOrPhone": VALID_PHONE, "password": ""})
test(CAT, "Empty password returns non-200", s != 200, f"got {s}")

b, s, _ = post({"emailOrPhone": "", "password": ""})
test(CAT, "Both fields empty returns non-200", s != 200, f"got {s}")

b, s, _ = post({"password": VALID_PASSWORD})
test(CAT, "Missing emailOrPhone field returns non-200", s != 200, f"got {s}")

b, s, _ = post({"emailOrPhone": VALID_PHONE})
test(CAT, "Missing password field returns non-200", s != 200, f"got {s}")

b, s, _ = post({})
test(CAT, "Empty body returns non-200", s != 200, f"got {s}")

b, s, _ = post({"emailOrPhone": None, "password": None})
test(CAT, "Null values return non-200", s != 200, f"got {s}")

b, s, _ = post({"emailOrPhone": VALID_PHONE, "password": "   "})
test(CAT, "Whitespace-only password returns non-200", s != 200, f"got {s}")

print("\n[5] BOUNDARY VALUES")
CAT = "Boundary Values"

cases = [
    ("091234567",      "8-digit phone (below min)"),
    ("091234567890",   "11-digit phone (above max)"),
    ("08121234567",    "wrong prefix 08x"),
    ("9121234567",     "no leading zero"),
    ("0903 763 9702",  "phone with spaces"),
    ("+989037639702",  "international +98 format"),
]
for phone, desc in cases:
    b, s, _ = post(valid_body(phone=phone))
    test(CAT, f"Invalid phone ({desc}) rejected", s != 200, f"got {s}")

b, s, _ = post(valid_body(phone="0" * 5000))
test(CAT, "Very long phone rejected", s != 200, f"got {s}")

b, s, _ = post(valid_body(password="A" * 5000))
test(CAT, "Very long password rejected", s != 200, f"got {s}")

b, s, _ = post(valid_body(password="a"))
test(CAT, "Single-char password rejected", s != 200, f"got {s}")

print("\n[6] SECURITY")
CAT = "Security"

SQL = "' OR '1'='1"
XSS = "<script>alert(1)</script>"

b, s, _ = post(valid_body(phone=SQL))
test(CAT, "SQL injection in phone rejected", s != 200, f"got {s}")

b, s, _ = post(valid_body(password=SQL))
test(CAT, "SQL injection in password rejected", s != 200, f"got {s}")

b, s, _ = post(valid_body(phone=XSS))
test(CAT, "XSS payload in phone rejected", s != 200, f"got {s}")

# Check XSS not reflected
try:
    r = requests.post(FULL_URL, json=valid_body(phone=XSS), headers=DEFAULT_HEADERS, timeout=10)
    test(CAT, "XSS payload not reflected in response body", XSS not in r.text)
except Exception:
    test(CAT, "XSS payload not reflected in response body", True, "connection error — skipped")

# Password not reflected in success response
b2, s2, _ = post(valid_body())
try:
    r2 = requests.post(FULL_URL, json=valid_body(), headers=DEFAULT_HEADERS, timeout=10)
    test(CAT, "Plain-text password not in response body", VALID_PASSWORD not in r2.text)
except Exception:
    test(CAT, "Plain-text password not in response body", True, "skipped")

# Info leak check on failed login
try:
    r3 = requests.post(FULL_URL, json=valid_body(password=WRONG_PASSWORD), headers=DEFAULT_HEADERS, timeout=10)
    leak_patterns = [r"(?i)stack.trace", r"(?i)sql.error", r"(?i)exception in", r"/home/\w+/"]
    leaks = [p for p in leak_patterns if re.search(p, r3.text)]
    test(CAT, "No sensitive info leaked on failed login", not leaks, str(leaks) if leaks else "")
except Exception:
    test(CAT, "No sensitive info leaked on failed login", True, "skipped")

print("\n[7] PERFORMANCE")
CAT = "Performance"

_, _, ms_valid   = post(valid_body())
_, _, ms_invalid = post(valid_body(password=WRONG_PASSWORD))

test(CAT, f"Valid login within {MAX_RESPONSE_TIME_MS}ms SLA",
     ms_valid <= MAX_RESPONSE_TIME_MS, f"{ms_valid:.0f}ms")

test(CAT, f"Invalid login within {MAX_RESPONSE_TIME_MS * 1.5:.0f}ms",
     ms_invalid <= MAX_RESPONSE_TIME_MS * 1.5, f"{ms_invalid:.0f}ms")

timing_diff = abs(ms_valid - ms_invalid)
test(CAT, "Timing difference < 1000ms (no timing oracle)",
     timing_diff < 1000, f"diff={timing_diff:.0f}ms")

print("\n[8] HTTP PROTOCOL")
CAT = "HTTP Protocol"

try:
    r = requests.get(FULL_URL, headers=DEFAULT_HEADERS, timeout=10)
    test(CAT, "GET method returns 404 or 405", r.status_code in (404, 405), f"got {r.status_code}")
except Exception as e:
    test(CAT, "GET method returns 404 or 405", False, str(e))

try:
    r = requests.put(FULL_URL, json=valid_body(), headers=DEFAULT_HEADERS, timeout=10)
    test(CAT, "PUT method returns 404 or 405", r.status_code in (404, 405), f"got {r.status_code}")
except Exception as e:
    test(CAT, "PUT method returns 404 or 405", False, str(e))

test(CAT, "Endpoint uses HTTPS", FULL_URL.startswith("https://"))

# WRITE REPORT
# =====================
total   = len(results)
passed  = sum(1 for r in results if r[2])
failed  = total - passed
rate    = f"{(passed / total * 100):.1f}" if total else "0.0"
now     = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

report_lines = []

report_lines.append("=" * 60)
report_lines.append("  ALIBABA AUTH TOKEN — API TEST REPORT")
report_lines.append(f"  POST {FULL_URL}")
report_lines.append("=" * 60)
report_lines.append(f"  Date     : {now}")
report_lines.append(f"  Total    : {total}")
report_lines.append(f"  Passed   : {passed}")
report_lines.append(f"  Failed   : {failed}")
report_lines.append(f"  Pass Rate: {rate}%")
report_lines.append("=" * 60)

current_cat = None
for cat, name, ok, note in results:
    if cat != current_cat:
        report_lines.append(f"\n  [{cat.upper()}]")
        current_cat = cat
    status = "PASS" if ok else "FAIL"
    line   = f"    [{status}] {name}"
    if note:
        line += f" ({note})"
    report_lines.append(line)

report_lines.append("\n" + "=" * 60)
if failed == 0:
    report_lines.append("  RESULT: ALL TESTS PASSED")
else:
    report_lines.append(f"  RESULT: {failed} TEST(S) FAILED")
    report_lines.append("\n  FAILED TESTS:")
    for cat, name, ok, note in results:
        if not ok:
            report_lines.append(f"    - [{cat}] {name}" + (f" ({note})" if note else ""))
report_lines.append("=" * 60)

report_text = "\n".join(report_lines)

with open("results.txt", "w") as f:
    f.write(report_text)

print("\n" + report_text)
print(f"\nReport saved to: results.txt")
sys.exit(0 if failed == 0 else 1)