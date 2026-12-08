import sys
from pathlib import Path

import numpy as np


def parse(data: str) -> np.ndarray:
    rows = data.splitlines()
    labels = rows.pop().split()
    numbers = [row.split() for row in rows]
    return np.array(labels), np.array(numbers).astype(int).T


def parse_chars(data: str) -> np.ndarray:
    rows = data.splitlines()
    labels = rows.pop().split()
    width = max(len(row) for row in rows)
    numbers = [[-1 if r == " " else int(r) for r in row.ljust(width)] for row in rows]

    return np.array(labels), np.array(numbers).T


def split_matrix(data: np.array):
    indices = np.flatnonzero((data == 0).all(axis=1))
    split_points = np.sort(np.concatenate([indices, indices + 1]))
    splits = np.split(data, split_points)
    matrices = [p for p in splits if p.any()]

    return matrices


def calculate_matrix(labels: np.ndarray, data: np.ndarray):
    sums = data.sum(axis=1)
    prods = data.prod(axis=1)
    return np.where(labels == "*", prods, sums)


def solve_v1(labels: np.ndarray, data: np.ndarray) -> int:
    return calculate_matrix(labels, data).sum()


def pad_zeros(data: np.array) -> int:
    order = np.argsort(data != -1, axis=1, kind="stable")
    shifted = np.take_along_axis(data, order, axis=1)
    return np.where(shifted == -1, 0, shifted)


def solve_v2(labels: np.ndarray, data: np.ndarray) -> int:
    weights = 10 ** np.arange(data.shape[1])[::-1]
    numbers = [p @ weights for p in split_matrix(pad_zeros(data))]
    return sum(n.prod() if op == "*" else n.sum() for n, op in zip(numbers, labels))


def main(data: str, version=1):
    if version == 1:
        return solve_v1(*parse(data))
    return solve_v2(*parse_chars(data))


def run():
    version = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    print(main(Path(__file__).with_name("input.txt").read_text(), version=version))


if __name__ == "__main__":
    run()
