import sys
from pathlib import Path


def parse_data(data: str):
    rows = []
    for row in data.splitlines():
        first = row.index("]")
        last = row.index("{")
        operator = row[:first]
        buttons = row[first:last]
        voltage = row[last:]
        rows.append((operator, buttons, voltage))

    return rows


def solve_version1(parsed) -> int:
    return 0


def solve_version2(parsed) -> int:
    return 0


def main(data: str, version=1):
    parsed = parse_data(data)

    print(parsed)
    if version == 1:
        return solve_version1(parsed)
    return solve_version2(parsed)


def run():
    version = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    print(main(Path(__file__).with_name("input.txt").read_text(), version=version))


if __name__ == "__main__":
    run()
