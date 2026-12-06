import sys
from itertools import groupby
from pathlib import Path
from typing import NamedTuple


class Point(NamedTuple):
    x: int
    y: int


def calc_area(p1: Point, p2: Point) -> int:
    return (abs(p1.x - p2.x) + 1) * (abs(p1.y - p2.y) + 1)


def is_valid_area(
    p1: Point,
    p2: Point,
    shapes: list[tuple[int, int, int, int]],
) -> bool:
    # Shapes never overlap, so the rectangle is fully covered exactly when
    # the areas it shares with each shape add up to its own area.
    left, right = min(p1.x, p2.x), max(p1.x, p2.x)
    top, bottom = min(p1.y, p2.y), max(p1.y, p2.y)

    covered = 0
    for x1, y1, x2, y2 in shapes:
        ix1, ix2 = max(left, x1), min(right, x2)
        iy1, iy2 = max(top, y1), min(bottom, y2)
        if ix1 <= ix2 and iy1 <= iy2:
            covered += (ix2 - ix1 + 1) * (iy2 - iy1 + 1)

    return covered == calc_area(p1, p2)


def parse_data(data: str):
    return [Point(*map(int, row.split(","))) for row in data.splitlines()]


def collect_edges(parsed):
    horizontal = []
    for idx, p1 in enumerate(parsed):
        for p2 in parsed[idx + 1 :]:
            if p1.y == p2.y:
                if p1.x < p2.x:
                    horizontal.append((p1, p2))
                else:
                    horizontal.append((p2, p1))

    horizontal.sort(key=lambda x: x[0].y)
    return horizontal


def merge_ranges(ranges):
    merged = []
    for left, right in sorted(ranges):
        if merged and left <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(right, merged[-1][1]))
        else:
            merged.append((left, right))
    return merged


def collect_hitbox(edges):
    # Sweep down the horizontal edges. Each edge flips its x range between
    # inside and outside. A box is closed only when its range changes.
    shapes = []
    open_since = {}  # (left, right) -> top y of the box being built
    bounds = set()  # x positions where inside/outside flips
    spans = []  # inside ranges below the previous edge row
    top = 0  # first row below the previous edge row

    def continue_from(y, ranges):
        for span in [s for s in open_since if s not in ranges]:
            shapes.append((span[0], open_since.pop(span), span[1], y - 1))
        for span in ranges:
            open_since.setdefault(span, y)

    for y, row in groupby(edges, key=lambda e: e[0].y):
        for a, b in row:
            for x in (a.x, b.x):
                if x in bounds:
                    bounds.remove(x)
                else:
                    bounds.add(x)
        xs = sorted(bounds)
        new_spans = list(zip(xs[::2], xs[1::2]))

        if top < y:
            continue_from(top, spans)  # rows between edge rows
        continue_from(y, merge_ranges(spans + new_spans))  # the edge row
        spans, top = new_spans, y + 1

    continue_from(top, [])  # close what's left
    return shapes


def overlaps(edge1: tuple[Point, Point], edge2: tuple[Point, Point]) -> bool:
    (a1, a2), (b1, b2) = edge1, edge2
    return min(a1.x, a2.x) <= max(b1.x, b2.x) and min(b1.x, b2.x) <= max(a1.x, a2.x)


def render(
    vertices: list[Point],
    edges: list[tuple[Point, Point]],
    shapes: list[tuple[int, int, int, int]] | None = None,
) -> str:
    width = max(p.x for p in vertices) + 3
    height = max(p.y for p in vertices) + 2
    grid = [["."] * width for _ in range(height)]
    for a, b in edges:
        for x in range(min(a.x, b.x), max(a.x, b.x) + 1):
            for y in range(min(a.y, b.y), max(a.y, b.y) + 1):
                grid[y][x] = "X"
    for p in vertices:
        grid[p.y][p.x] = "#"
    print("\n".join("".join(row) for row in grid) + "\n")

    if shapes:
        grid = [["."] * width for _ in range(height)]
        for x1, y1, x2, y2 in shapes:
            left, right = min(x1, x2), max(x1, x2)
            top, bottom = min(y1, y2), max(y1, y2)
            for x in range(left, right + 1):
                grid[top][x] = grid[bottom][x] = "O"
            for y in range(top, bottom + 1):
                grid[y][left] = grid[y][right] = "O"
        print("\n".join("".join(row) for row in grid) + "\n")


def solve_version1(parsed) -> int:
    areas = []
    for idx, p1 in enumerate(parsed):
        for p2 in parsed[idx + 1 :]:
            areas.append(calc_area(p1, p2))

    return sorted(areas, reverse=True)[0]


def solve_version2(parsed) -> int:
    areas = []
    horizontal = collect_edges(parsed)
    shapes = collect_hitbox(horizontal)

    for idx, p1 in enumerate(parsed):
        for p2 in parsed[idx + 1 :]:
            if is_valid_area(p1, p2, shapes):
                areas.append(calc_area(p1, p2))

    return sorted(areas, reverse=True)[0]


def main(data: str, version=1):
    parsed = parse_data(data)

    if version == 1:
        return solve_version1(parsed)
    return solve_version2(parsed)


def run():
    version = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    print(main(Path(__file__).with_name("input.txt").read_text(), version=version))


if __name__ == "__main__":
    run()
