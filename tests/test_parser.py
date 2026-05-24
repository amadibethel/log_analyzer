from analyzer.parser import LogParser



def test_standard_log_line():
    parser = LogParser()

    line = "2024-03-15T14:23:01Z 192.168.1.1 GET /api/users 200 142ms"

    result = parser.parse_line(line)

    assert result is not None
    assert result.status_code == 200
    assert result.response_time_ms == 142



def test_json_log_line():
    parser = LogParser()

    line = '{"timestamp":1710512581,"ip":"127.0.0.1","method":"GET","path":"/health","status":200,"response_time":"50ms"}'

    result = parser.parse_line(line)

    assert result is not None
    assert result.format_type == "json"



def test_malformed_line():
    parser = LogParser()

    line = "BROKEN LINE"

    result = parser.parse_line(line)

    assert result is None
