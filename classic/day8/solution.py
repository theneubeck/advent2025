import math
import sys
from pathlib import Path
from typing import NamedTuple


class Point(NamedTuple):
    x: int
    y: int
    z: int


def distance(p1: Point, p2: Point):
    x = p2.x - p1.x
    y = p2.y - p1.y
    z = p2.z - p1.z
    return math.sqrt(x**2 + y**2 + z**2)


def get_distances(rows: list[Point]):
    distances = []
    for i, row in enumerate(rows):
        for j in range(i + 1, len(rows)):
            row_2 = rows[j]
            d = distance(row, row_2)
            distances.append((d, row, row_2))

    distances.sort(key=lambda x: x[0])

    return distances


def parse_data(data: str):
    points = []
    rows = data.splitlines()
    for row in rows:
        x, y, z = map(int, row.split(","))
        points.append(Point(x=x, y=y, z=z))
    return points


def combine_them(distances, to_connect=None):
    circuits = {}

    for _, a, b in distances[:to_connect]:
        hits1 = circuits.setdefault(a, {a})
        hits2 = circuits.setdefault(b, {b})
        if hits1 is not hits2:
            hits1.update(hits2)  # add all boxes from hits2 into hits1
            for h in hits2:
                circuits[h] = hits1

    return list({id(s): s for s in circuits.values()}.values())


def combine_all(distances):
    last_one = None
    circuits = {}
    # 1. first combine all of them as in combine_them
    # 2. Keep on going til one circuit
    # 3. Do calculations on last pair
    for _, a, b in distances:
        hits1 = circuits.setdefault(a, {a})
        hits2 = circuits.setdefault(b, {b})
        if hits1 is not hits2:
            last_one = (a, b)
            hits1.update(hits2)  # add all boxes from hits2 into hits1
            for h in hits2:
                circuits[h] = hits1

    return last_one


def solve_version1(distances, to_connect) -> int:
    circuits = combine_them(distances, to_connect)
    values = sorted(list({len(c) for c in circuits}), reverse=True)

    return math.prod(values[:3])


def solve_version2(distances) -> int:
    a, b = combine_all(distances)

    return a.x * b.x


def main(data: str, version=1, to_connect=1000):
    parsed = parse_data(data)
    distances = get_distances(parsed)

    if version == 1:
        return solve_version1(distances, to_connect)
    return solve_version2(distances)


def run():
    version = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    print(main(Path(__file__).with_name("input.txt").read_text(), version=version))


if __name__ == "__main__":
    run()
