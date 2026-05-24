import json
    def __init__(self):
        self.malformed_count = 0
        self.json_count = 0
        self.standard_count = 0

    def parse_line(self, line: str):
        line = line.strip()

        if not line:
            self.malformed_count += 1
            return None

        json_result = self._parse_json_line(line)
        if json_result:
            self.json_count += 1
            return json_result

        standard_result = self._parse_standard_line(line)
        if standard_result:
            self.standard_count += 1
            return standard_result

        self.malformed_count += 1
        return None

    def _parse_json_line(self, line: str):
        try:
            data = json.loads(line)

            return LogEntry(
                timestamp=parse_timestamp(str(data.get("timestamp"))),
                ip_address=data.get("ip", "unknown"),
                method=data.get("method", "UNKNOWN"),
                path=data.get("path", "unknown"),
                status_code=self._safe_int(data.get("status")),
                response_time_ms=normalize_response_time(
                    str(data.get("response_time", ""))
                ),
                raw_line=line,
                format_type="json"
            )

        except Exception:
            return None

    def _parse_standard_line(self, line: str):
        match = STANDARD_REGEX.match(line)

        if not match:
            return None

        data = match.groupdict()

        status = data["status"]

        return LogEntry(
            timestamp=parse_timestamp(data["timestamp"]),
            ip_address=data["ip"],
            method=data["method"],
            path=data["path"],
            status_code=None if status == "-" else int(status),
            response_time_ms=normalize_response_time(data["response"]),
            raw_line=line,
            format_type="standard"
        )

    def _safe_int(self, value):
        try:
            return int(value)
        except Exception:
            return None
