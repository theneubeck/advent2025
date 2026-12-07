import sys
from pathlib import Path

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view


def parse(data: str) -> np.ndarray:
    return np.array([[1 if c == "@" else 0 for c in row] for row in data.splitlines()])


def solve_v1(data: np.ndarray) -> int:
    window = sliding_window_view(np.pad(data, 1), (3, 3))
    winners = window.sum(axis=(2, 3)) - data
    mask = (winners < 4) & (data == 1)
    return mask


def solve_v2(data: np.ndarray) -> int:
    total = 0
    start = 0
    grid = data.copy()
    mask = data == 1

    while start != grid[mask].sum():
        mask = solve_v1(grid)
        start = grid[mask].sum()
        total += start
        grid[mask] = 0
    return total


def main(data: str, version=1):
    parsed = parse(data)
    if version == 1:
        return solve_v1(parsed).sum()
    return solve_v2(parsed)


def run():
    version = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    print(main(Path(__file__).with_name("input.txt").read_text(), version=version))


if __name__ == "__main__":
    run()
