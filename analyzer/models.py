from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class LogEntry:
    timestamp: Optional[datetime]
    ip_address: str
    method: str
    path: str
    status_code: Optional[int]
    response_time_ms: Optional[float]
    raw_line: str
    format_type: str = "standard"
