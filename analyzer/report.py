def print_report(analyzer, parser):
    print("=" * 60)
    print("LOG ANALYSIS REPORT")
    print("=" * 60)

    print(f"\nTotal Valid Requests: {analyzer.total_requests()}")
    print(f"Malformed Lines: {parser.malformed_count}")
    print(f"JSON Lines: {parser.json_count}")
    print(f"Standard Lines: {parser.standard_count}")

    print("\nStatus Code Distribution")
    print("-" * 60)

    for status, count in analyzer.status_code_distribution().items():
        print(f"{status}: {count}")

    print("\nTop Endpoints")
    print("-" * 60)

    for path, count in analyzer.top_endpoints():
        print(f"{path}: {count}")

    print("\nTop Active IP Addresses")
    print("-" * 60)

    for ip, count in analyzer.ip_activity():
        print(f"{ip}: {count}")

    print("\n10 Slowest Requests")
    print("-" * 60)

    for entry in analyzer.slowest_requests():
        print(
            f"{entry.response_time_ms:.2f}ms "
            f"{entry.method} {entry.path} "
            f"({entry.ip_address})"
        )

    print("\nError Requests")
    print("-" * 60)

    for entry in analyzer.error_requests()[:10]:
        print(
            f"{entry.status_code} "
            f"{entry.method} {entry.path}"
        )
