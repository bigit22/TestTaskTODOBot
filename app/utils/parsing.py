from datetime import datetime

from dateutil import parser


def parse_user_datetime(text: str) -> datetime | None:
    try:
        return parser.parse(text, dayfirst=True)
    except Exception:
        return None
