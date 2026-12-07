import sys
from pathlib import Path

import numpy as np


def parse(data: str) -> np.ndarray:
    ranges, ids = data.split("\n\n")
    ranges = [[int(i) for i in row.split("-")] for row in ranges.split()]
    ids = [int(i) for i in ids.split()]
    return np.array(ranges), np.array(ids)


def solve_v1(ranges: np.ndarray, ids: np.ndarray) -> int:
    fresh = (ranges[:, 0] <= ids[:, None]) & (ids[:, None] <= ranges[:, 1])
    return np.count_nonzero(fresh.any(axis=1))


def is_inclusive(pair1, pair2):
    return pair1[0] <= pair2[0] <= pair1[1] or pair2[0] <= pair1[1] <= pair2[1]


def merge_overlaps(input_range):
    ranges = input_range[np.argsort(input_range[:, 0])]
    pre = ranges[0]
    output = []

    for cur in ranges[1:].tolist():
        if cur[0] <= pre[1]:
            pre = (pre[0], max(pre[1], cur[1]))
        else:
            output.append(pre)
            pre = cur
    output.append(pre)

    return np.array(output)


def solve_v2(ranges: np.ndarray) -> int:
    r = merge_overlaps(ranges)
    return (r[:, 1] - r[:, 0] + 1).sum()


def main(data: str, version=1):
    ranges, ids = parse(data)
    if version == 1:
        return solve_v1(ranges, ids)
    return solve_v2(ranges)


def run():
    version = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    print(main(Path(__file__).with_name("input.txt").read_text(), version=version))


if __name__ == "__main__":
    run()
