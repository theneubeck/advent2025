import sys
from pathlib import Path

import numpy as np


def parse(data: str) -> np.ndarray:
    return np.array([list(row) for row in data.split()]).astype(int)


def get_pairs(digits):
    one = digits[:, :-1].max(axis=1)
    index = digits[:, :-1].argmax(axis=1)

    cols = np.arange(digits.shape[1])
    after = cols > index[:, None]
    two = np.where(after, digits, -1).max(axis=1)

    return np.strings.add(one.astype(str), two.astype(str)).astype(int)


def solve_v1(data: np.ndarray) -> int:
    return get_pairs(data).sum()


def solve_v2(data: np.ndarray) -> int:
    return 0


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
