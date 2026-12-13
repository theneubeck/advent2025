import sys
from pathlib import Path

import numpy as np


def parse(data: str) -> np.ndarray:
    return np.array([line.split(",") for line in data.splitlines()], dtype=int)


def solve_v1(data: np.ndarray, to_connect: int) -> int:
    return 0


def solve_v2(data: np.ndarray) -> int:
    return 0


def main(data: str, version=1, to_connect=1000):
    if version == 1:
        return solve_v1(parse(data), to_connect)
    return solve_v2(parse(data))


def run():
    version = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    print(main(Path(__file__).with_name("input.txt").read_text(), version=version))


if __name__ == "__main__":
    run()
