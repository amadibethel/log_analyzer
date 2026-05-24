import sys

from analyzer.parser import LogParser
from analyzer.analyzer import LogAnalyzer
from analyzer.report import print_report



def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <log_file>")
        sys.exit(1)

    log_file = sys.argv[1]

    parser = LogParser()
    entries = []

    try:
        with open(log_file, "r", encoding="utf-8") as file:
            for line in file:
                parsed = parser.parse_line(line)

                if parsed:
                    entries.append(parsed)

    except FileNotFoundError:
        print(f"File not found: {log_file}")
        sys.exit(1)

    analyzer = LogAnalyzer(entries)

    print_report(analyzer, parser)


if __name__ == "__main__":
    main()
