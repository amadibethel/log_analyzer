from collections import Counter


class LogAnalyzer:
    def __init__(self, entries):
        self.entries = entries

    def total_requests(self):
        return len(self.entries)

    def status_code_distribution(self):
        counter = Counter()

        for entry in self.entries:
            if entry.status_code:
                counter[entry.status_code] += 1

        return counter

    def top_endpoints(self, limit=10):
        counter = Counter()

        for entry in self.entries:
            counter[entry.path] += 1

        return counter.most_common(limit)

    def slowest_requests(self, limit=10):
        valid_entries = [
            entry for entry in self.entries
            if entry.response_time_ms is not None
        ]

        return sorted(
            valid_entries,
            key=lambda x: x.response_time_ms,
            reverse=True
        )[:limit]

    def error_requests(self):
        return [
            entry for entry in self.entries
            if entry.status_code and entry.status_code >= 400
        ]

    def ip_activity(self, limit=10):
        counter = Counter()

        for entry in self.entries:
            counter[entry.ip_address] += 1

        return counter.most_common(limit)
