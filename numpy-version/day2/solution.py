import sys
from pathlib import Path

import numpy as np


def parse(data: str) -> np.ndarray:
    lines = [line.strip().split("-") for line in data.split(",")]
    ranges = []
    for start, end in lines:
        ranges.append(np.arange(int(start), int(end) + 1))
    return np.concat(ranges)


def parse_into_pairs(ranges):
    s = ranges.astype(str)
    half = np.strings.str_len(s) // 2
    first = np.strings.slice(s, 0, half)
    second = np.strings.slice(s, half, None)

    return np.stack((first, second), axis=1)


def find_repeaters(ranges):
    s = ranges.astype(str)
    mask = np.zeros(len(s), dtype=bool)

    lengths = np.strings.str_len(s)
    max_len = lengths.max()
    for k in range(1, max_len // 2 + 1):
        times = lengths // k
        pattern = np.strings.multiply(np.strings.slice(s, 0, k), times)
        mask |= (s == pattern) & (times > 1)

    return ranges[mask]


def solve_v1(ranges: np.ndarray) -> int:
    pairs = parse_into_pairs(ranges)
    matches = ranges[pairs[:, 0] == pairs[:, 1]]
    return matches.sum()


def solve_v2(ranges: np.ndarray) -> int:
    return find_repeaters(ranges).sum()


def main(data: str, version=1):
    ranges = parse(data)
    if version == 1:
        return solve_v1(ranges)
    return solve_v2(ranges)


def run():
    version = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    print(main(Path(__file__).with_name("input.txt").read_text(), version=version))


if __name__ == "__main__":
    run()
