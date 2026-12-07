import sys
from pathlib import Path

import numpy as np


def parse(data: str) -> np.ndarray:
    return np.array([list(row) for row in data.split()])


def get_pairs(digits):
    one = digits[:, :-1].max(axis=1)
    index = digits[:, :-1].argmax(axis=1)

    cols = np.arange(digits.shape[1])
    after = cols > index[:, None]
    two = np.where(after, digits, -1).max(axis=1)

    return np.strings.add(one.astype(str), two.astype(str)).astype(int)


def solve_v1(data: np.ndarray) -> int:
    return get_pairs(data.astype(int)).sum()


def get_range(data, d):
    # get max from the rolling four first (four times)
    # then get max from the rest
    digits = data.astype(int)
    n = digits.shape[1]
    cols = np.arange(n)
    start = np.zeros(len(digits), dtype=int)
    result = np.zeros(len(digits), dtype=np.int64)

    for i in range(d):
        end = n - (d - i) + 1
        window = (cols >= start[:, None]) & (cols < end)
        masked = np.where(window, digits, -1)
        best = masked.max(axis=1)
        result = result * 10 + best  # nice trick to skip the string stuff
        start = masked.argmax(axis=1) + 1

    return result


def solve_v2(data) -> int:
    return get_range(data, 12).sum()


def main(data: str, version=1):
    parsed = parse(data)
    if version == 1:
        return solve_v1(parsed)
    return solve_v2(parsed)


def run():
    version = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    print(main(Path(__file__).with_name("input.txt").read_text(), version=version))


if __name__ == "__main__":
    run()
