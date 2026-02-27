# Central configuration values

# ENDPOINT
BASE_URL = "https://ws.alibaba.ir"
TOKEN_ENDPOINT = "/api/v3/account/token"
FULL_URL = f"{BASE_URL}{TOKEN_ENDPOINT}"

# VALID CREDENTIALS
VALID_PHONE    = ""         # PLEASE ADD YOUR VALID PHONE NUMBER INSIDE THE DOUBLE QOUTES -> Sample: 9911111111
VALID_PASSWORD = ""         # PLEASE ADD YOUR VALID PASSWORD INSIDE THE DOUBLE QOUTES

# NEGATIVE TEST VALUES
WRONG_PASSWORD       = "WrongPassword!999"
UNREGISTERED_EMAIL   = "ghost_nobody@alibaba.ir"

# Phone edge cases
PHONE_8_DIGITS       = "091234567"
PHONE_11_DIGITS      = "091234567890"
PHONE_WRONG_PREFIX   = "08121234567"
PHONE_NO_LEADING_0   = "9121234567"
PHONE_WITH_SPACES    = "0903 763 9702"
PHONE_INTL_FORMAT    = "+989037639702"

# Password edge cases
EMPTY_STRING         = ""
WHITESPACE_ONLY      = "   "
SQL_INJECTION        = "' OR '1'='1"
XSS_PAYLOAD          = "<script>alert(1)</script>"
VERY_LONG_STRING     = "A" * 5000
COMMON_PASSWORD      = "123456"
UNICODE_PASSWORD     = "رمزعبور۱۲۳"

# REQUEST HEADERS
DEFAULT_HEADERS = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.9",
    "Content-Type": "application/json",
    "Referer": "https://www.alibaba.ir/",
    "Origin": "https://www.alibaba.ir",
}

# EXPECTED SCHEMA
EXPECTED_ROOT_FIELDS = {
    "result":               (dict, type(None)),
    "targetUrl":            (str, type(None)),
    "success":              bool,
    "error":                (str, dict, type(None)),
    "unauthorizedRequest":  bool,
    "__wrapped":            bool,
    "__traceId":            (str, type(None)),
}

EXPECTED_RESULT_FIELDS = {
    "access_token":               str,
    "refresh_token":              str,
    "expires_in":                 int,
    "refresh_token_expires_in":   int,
    "token_type":                 str,
}

# THRESHOLDS
MAX_RESPONSE_TIME_MS         = 3000