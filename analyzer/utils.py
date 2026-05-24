from datetime import datetime
from dateutil import parser


def parse_timestamp(value: str):
    """
    Handles multiple timestamp formats.
    """

    if not value:
        return None

    try:
        if value.isdigit():
            return datetime.fromtimestamp(int(value))

        return parser.parse(value)

    except Exception:
        return None


def normalize_response_time(value: str):
    """
    Converts all response times to milliseconds.
    Supported:
    - 142ms
    - 0.142s
    - 142
    """

    if not value:
        return None

    value = value.strip()

    try:
        if value.endswith("ms"):
            return float(value.replace("ms", ""))

        if value.endswith("s"):
            return float(value.replace("s", "")) * 1000

        return float(value)

    except Exception:
        return None
