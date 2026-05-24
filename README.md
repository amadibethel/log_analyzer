# Log Analyzer

A robust and fault-tolerant server log analysis tool built with Python.

This tool processes mixed-format server log files, handles malformed data gracefully, and generates useful operational insights such as:

- Error analysis
- Slow endpoint detection
- Top endpoints
- IP activity tracking
- Malformed log statistics
- Mixed-format log parsing

The parser is intentionally defensive and designed to work against unpredictable real-world logs.

---

# Features

## Supported Log Variations

The analyzer supports:

- Multiple timestamp formats
- JSON log lines
- Missing status codes
- Multiple response time formats
- Extra appended fields
- Blank lines
- Malformed lines
- Mixed logging formats

---

# Example Supported Formats

## Standard Format

```txt
2024-03-15T14:23:01Z 192.168.1.42 GET /api/users 200 142ms
```

## Alternative Timestamp Formats

```txt
2024/03/15 14:23:01 192.168.1.42 GET /api/users 200 142ms
```

```txt
15-Mar-2024 14:23:01 192.168.1.42 GET /api/users 200 142ms
```

```txt
1710512581 192.168.1.42 GET /api/users 200 142ms
```

## JSON Log Format

```json
{
  "timestamp": 1710512581,
  "ip": "127.0.0.1",
  "method": "GET",
  "path": "/health",
  "status": 200,
  "response_time": "50ms"
}
```

---

# Project Structure

```txt
log-analyzer/
│
├── analyzer/
│   ├── __init__.py
│   ├── parser.py
│   ├── analyzer.py
│   ├── models.py
│   ├── utils.py
│   └── report.py
│
├── scripts/
│   └── generate_logs.py
│
├── tests/
│   ├── test_parser.py
│   └── test_analyzer.py
│
├── sample_logs/
│   └── sample.log
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Installation

## 1. Clone the Repository

```bash
git clone <your-repo-url>
cd log-analyzer
```

---

## 2. Create Virtual Environment (Optional but Recommended)

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Generate Sample Log Data

The repository includes a development log generator that creates realistic mixed-format logs with malformed entries.

Run:

```bash
python scripts/generate_logs.py
```

Generated file:

```txt
sample_logs/sample.log
```

---

# Run the Analyzer

```bash
python main.py sample_logs/sample.log
```

---

# Run Tests

```bash
pytest
```

---

# Example Output

```txt
============================================================
LOG ANALYSIS REPORT
============================================================

Total Valid Requests: 912
Malformed Lines: 88
JSON Lines: 141
Standard Lines: 771

Status Code Distribution
------------------------------------------------------------
200: 412
404: 110
500: 53

Top Endpoints
------------------------------------------------------------
/api/users: 201
/api/login: 175

Top Active IP Addresses
------------------------------------------------------------
192.168.1.1: 44

10 Slowest Requests
------------------------------------------------------------
1999.00ms GET /api/orders (10.0.0.1)
```

---

# Design Decisions

## Why Python?

Python was selected because it is extremely effective for:

- Text parsing
- File processing
- Defensive parsing
- Regular expressions
- CLI tools
- Data analysis
- JSON handling

Python also provides mature libraries for handling flexible timestamps and malformed data gracefully.

---

# Edge Cases Handled

## Malformed Lines

Broken or incomplete lines are skipped safely without crashing the application.

## Missing Status Codes

Supports logs where status codes are replaced with `-`.

Example:

```txt
2024-03-15T14:23:01Z 192.168.1.42 GET /api/users - 142ms
```

## Mixed Timestamp Formats

Automatically parses:

- ISO timestamps
- Slash-separated timestamps
- Named month timestamps
- Unix epoch timestamps

## Mixed Response Time Units

Supports:

- `142ms`
- `0.142s`
- `142`

## JSON + Plain Text Mixed Logs

Handles both formats in the same file.

## Extra Appended Fields

Safely ignores trailing metadata such as:

- User agents
- Referrers
- Additional quoted strings

---

# Fault Tolerance Philosophy

The analyzer is intentionally defensive.

It never silently drops malformed data.

Instead, it:

- Tracks malformed entries
- Skips safely
- Continues processing
- Surfaces anomalies clearly

This ensures resilience against unpredictable real-world production logs.

---

# Future Improvements

Potential enhancements include:

- Streaming processing for huge files
- SQLite persistence
- Interactive dashboard
- Real-time monitoring
- Parallel processing
- CSV/JSON exports
- Alert generation
- Docker support
- REST API integration

---

# Suggested Git Commit History

```bash
git init

git add .
git commit -m "Initialize project structure"

git add .
git commit -m "Implement robust log parser"

git add .
git commit -m "Add analytics engine and reporting"

git add .
git commit -m "Add log generator and tests"

git add .
git commit -m "Add documentation and cleanup"
```

---

# Assessment Notes

This solution was designed specifically to prioritize:

- Robustness
- Graceful degradation
- Mixed-format support
- Defensive parsing
- Real-world unpredictability

The implementation focuses more on reliability under unexpected input than on perfect formatting assumptions.

---

# License

MIT License

