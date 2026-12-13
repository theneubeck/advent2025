import sys
from pathlib import Path

import numpy as np


def parse(data: str) -> np.ndarray:
    return np.array([line.split(",") for line in data.splitlines()], dtype=int)


def print_out(grid: np.ndarray):
    width, height = grid.max(axis=0) + (3, 2)
    canvas = np.full((height, width), ".")
    canvas[grid[:, 1], grid[:, 0]] = "#"
    print("\n".join("".join(row) for row in canvas))


def solve_v1(points: np.ndarray) -> int:
    areas = np.prod(np.abs(points[:, None] - points[None, :]) + 1, axis=-1)
    return areas.max()


def get_edges(points):
    edges = []
    for (x1, y1), (x2, y2) in zip(points, np.roll(points, -1, axis=0)):
        x_range = np.arange(min(x1, x2), max(x1, x2) + 1)
        y_range = np.arange(min(y1, y2), max(y1, y2) + 1)
        X, Y = np.meshgrid(x_range, y_range)
        stack = np.stack([X, Y], axis=-1).reshape(-1, 2)
        edges.extend(stack)
    return np.unique(edges, axis=0)


def solve_v2(points: np.ndarray) -> int:
    edges = get_edges(points)
    return 0


def main(data: str, version=1):
    if version == 1:
        return solve_v1(parse(data))
    return solve_v2(parse(data))


def run():
    version = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    print(main(Path(__file__).with_name("input.txt").read_text(), version=version))


if __name__ == "__main__":
    run()
