import sys
from pathlib import Path


def is_repeated(id):
    for size in range(1, len(id) // 2 + 1):
        if len(id) % size != 0:
            continue
        pattern = id[:size]
        times = len(id) // size
        if pattern * times == id:
            return True
    return False


def find_invalids(line):
    start, end = line.split("-")
    return [n for n in range(int(start), int(end) + 1) if is_repeated(str(n))]


def main(data: str, version=2):
    if version != 2:  # ponytail: only part 2 kept for classic day2
        raise NotImplementedError("only part 2 is implemented")
    lines = data.split(",")
    invalids = []
    for line in lines:
        if invalid := find_invalids(line):
            invalids.extend(invalid)
    return sum(invalids)


def run():
    version = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    print(main(Path(__file__).with_name("input.txt").read_text(), version=version))


if __name__ == "__main__":
    run()
