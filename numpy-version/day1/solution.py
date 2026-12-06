from pathlib import Path

import numpy as np


def parse(data: str) -> np.ndarray:
    lines = np.array(data.split())  # ['L68' 'R5' 'L100']
    if not lines.size:
        return np.array([], dtype=int)
    labels = lines.astype("U1")  # ['L' 'R' 'L']
    numbers = np.strings.slice(lines, 1, None).astype(int)
    signed = np.concatenate(([50], np.where(labels == "R", numbers, -numbers)))

    return signed


def solve_v1(numbers):
    positions = np.cumsum(numbers) % 100
    zeros = positions[positions == 0].size
    return zeros


def solve_v2(data, numbers):
    raw = np.cumsum(numbers)[:-1]
    padded = numbers[1:]

    ticks = np.abs(
        np.where(
            padded > 0,
            (raw + padded) // 100 - raw // 100,
            (raw - 1) // 100 - ((raw + padded - 1) // 100),
        )
    )
    return ticks.sum()


def main(data: str, version=2):
    numbers = parse(data)
    if version == 1:
        return solve_v1(numbers)
    return solve_v2(data, numbers)


def run():
    print(main(Path(__file__).with_name("input.txt").read_text()))


if __name__ == "__main__":
    run()
