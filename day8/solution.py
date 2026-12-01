import math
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


def combine_them(distances, to_connect=1000):
    circuits = {}

    for _, a, b in distances[:to_connect]:
        hits1 = circuits.setdefault(a, {a})
        hits2 = circuits.setdefault(b, {b})
        if hits1 is not hits2:
            hits1.update(hits2)  # add all boxes from hits2 into hits1
            for h in hits2:
                circuits[h] = hits1

    return list({id(s): s for s in circuits.values()}.values())


def solve_version1(distances) -> int:
    circuits = combine_them(distances)
    values = sorted(list({len(c) for c in circuits}), reverse=True)

    return math.prod(values[:3])


def solve_version2(parsed) -> int:
    raise NotImplementedError


def main(data: str, version=1):
    parsed = parse_data(data)
    distances = get_distances(parsed)

    if version == 1:
        return solve_version1(distances)
    return solve_version2(parsed)


def run():
    print(main(Path(__file__).with_name("input.txt").read_text()))


if __name__ == "__main__":
    run()
