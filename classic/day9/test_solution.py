import pytest

from day9.solution import (
    Point,
    calc_area,
    collect_edges,
    collect_hitbox,
    is_valid_area,
    main,
    overlaps,
    parse_data,
)

EXAMPLE = """\
7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3
"""


@pytest.mark.parametrize(
    "p1, p2, expected",
    [
        # From the puzzle text
        pytest.param(Point(2, 5), Point(9, 7), 24, id="example-24"),
        pytest.param(Point(7, 1), Point(11, 7), 35, id="example-35"),
        pytest.param(Point(7, 3), Point(2, 3), 6, id="example-thin-6"),
        pytest.param(Point(2, 5), Point(11, 1), 50, id="example-largest-50"),
        # More pairs from the example input
        pytest.param(Point(7, 1), Point(2, 5), 30, id="anti-diagonal"),
        pytest.param(Point(11, 1), Point(11, 7), 7, id="vertical-line"),
        pytest.param(Point(9, 7), Point(11, 7), 3, id="horizontal-line"),
        # Edge cases
        pytest.param(Point(7, 1), Point(7, 1), 1, id="same-point"),
        pytest.param(Point(0, 0), Point(0, 0), 1, id="origin"),
        pytest.param(Point(0, 0), Point(1, 1), 4, id="2x2-from-origin"),
        pytest.param(Point(0, 0), Point(1, 0), 2, id="adjacent"),
        pytest.param(
            Point(0, 0), Point(99_999, 99_999), 10_000_000_000, id="large-coords"
        ),
    ],
)
def test_calc_area(p1, p2, expected):
    assert calc_area(p1, p2) == expected
    assert calc_area(p2, p1) == expected


@pytest.mark.parametrize(
    "data, expected",
    [
        (EXAMPLE, 50),
    ],
)
def test_main_v1(data, expected):
    assert main(data, version=1) == expected


Edge = tuple[Point, Point]


def example_edges() -> tuple[list[Edge], list[Edge]]:
    # Consecutive points (wrapping around) form the edges, each as (start, end).
    # Returns (vertical sorted by x, horizontal sorted by y).
    # Horizontal edges come from collect_edges.
    points = parse_data(EXAMPLE)
    edges = list(zip(points, points[1:] + points[:1]))
    vertical = sorted((e for e in edges if e[0].x == e[1].x), key=lambda e: e[0].x)
    horizontal = collect_edges(points)
    return vertical, horizontal


def test_example_edges():
    vertical, horizontal = example_edges()
    assert vertical == [
        (Point(2, 5), Point(2, 3)),
        (Point(7, 3), Point(7, 1)),
        (Point(9, 7), Point(9, 5)),
        (Point(11, 1), Point(11, 7)),
    ]
    assert horizontal == [
        (Point(7, 1), Point(11, 1)),
        (Point(2, 3), Point(7, 3)),
        (Point(2, 5), Point(9, 5)),
        (Point(9, 7), Point(11, 7)),
    ]


def test_collect_edges_example():
    assert collect_edges(parse_data(EXAMPLE)) == [
        (Point(7, 1), Point(11, 1)),
        (Point(2, 3), Point(7, 3)),
        (Point(2, 5), Point(9, 5)),
        (Point(9, 7), Point(11, 7)),
    ]


@pytest.mark.parametrize(
    "points, expected",
    [
        pytest.param([], [], id="empty"),
        pytest.param([Point(1, 1)], [], id="single-point"),
        pytest.param([Point(1, 1), Point(1, 5)], [], id="same-x-ignored"),
        pytest.param([Point(1, 1), Point(5, 4)], [], id="diagonal-ignored"),
        pytest.param(
            [Point(1, 3), Point(8, 3)],
            [(Point(1, 3), Point(8, 3))],
            id="already-ordered",
        ),
        pytest.param(
            [Point(8, 3), Point(1, 3)], [(Point(1, 3), Point(8, 3))], id="lower-x-first"
        ),
        pytest.param(
            [Point(0, 9), Point(2, 9), Point(5, 1), Point(3, 1)],
            [(Point(3, 1), Point(5, 1)), (Point(0, 9), Point(2, 9))],
            id="sorted-by-y",
        ),
    ],
)
def test_collect_edges(points, expected):
    assert collect_edges(points) == expected


# def test_render_example():
#     main(EXAMPLE, version=2)
#     assert 1 == 0


@pytest.mark.parametrize(
    "edge1, edge2, expected",
    [
        pytest.param(
            (Point(0, 5), Point(10, 5)), (Point(3, 1), Point(7, 1)), True, id="inside"
        ),
        pytest.param(
            (Point(0, 5), Point(10, 5)), (Point(8, 1), Point(20, 1)), True, id="partial"
        ),
        pytest.param(
            (Point(0, 5), Point(10, 5)),
            (Point(10, 1), Point(20, 1)),
            True,
            id="touch-end",
        ),
        pytest.param(
            (Point(0, 5), Point(10, 5)),
            (Point(11, 1), Point(20, 1)),
            False,
            id="gap-right",
        ),
        pytest.param(
            (Point(5, 5), Point(10, 5)),
            (Point(0, 1), Point(4, 1)),
            False,
            id="gap-left",
        ),
        pytest.param(
            (Point(0, 5), Point(10, 5)),
            (Point(5, 0), Point(5, 9)),
            True,
            id="y-ignored",
        ),
        pytest.param(
            (Point(10, 5), Point(0, 5)), (Point(7, 1), Point(3, 1)), True, id="reversed"
        ),
    ],
)
def test_overlaps(edge1, edge2, expected):
    assert overlaps(edge1, edge2) == expected
    assert overlaps(edge2, edge1) == expected


def horizontal_edges(points: list[Point]) -> list[Edge]:
    # Consecutive points (wrapping around) on the same y, left point first,
    # sorted by y. Unlike collect_edges, this works with more than two
    # points on one row.
    pairs = zip(points, points[1:] + points[:1])
    edges = [tuple(sorted(e)) for e in pairs if e[0].y == e[1].y]
    return sorted(edges, key=lambda e: e[0].y)


def tiles(shapes):
    return [
        (x, y)
        for x1, y1, x2, y2 in shapes
        for x in range(x1, x2 + 1)
        for y in range(y1, y2 + 1)
    ]


RECTANGLE = [Point(0, 0), Point(5, 0), Point(5, 3), Point(0, 3)]
# ####
# ####
# ###.  <- x 0..4 for rows 0-2, then x 0..2 for rows 3-5
L_SHAPE = [Point(0, 0), Point(4, 0), Point(4, 2), Point(2, 2), Point(2, 5), Point(0, 5)]
# Two legs at the top that join into one block further down.
U_SHAPE = [
    Point(0, 0),
    Point(2, 0),
    Point(2, 3),
    Point(4, 3),
    Point(4, 0),
    Point(6, 0),
    Point(6, 5),
    Point(0, 5),
]


@pytest.mark.parametrize(
    "points, expected, area",
    [
        pytest.param(RECTANGLE, [(0, 0, 5, 3)], 24, id="rectangle"),
        pytest.param(
            parse_data(EXAMPLE),
            [(2, 3, 11, 5), (7, 1, 11, 2), (9, 6, 11, 7)],
            46,
            id="example",
        ),
        pytest.param(L_SHAPE, [(0, 0, 4, 2), (0, 3, 2, 5)], 24, id="l-shape"),
        pytest.param(
            U_SHAPE, [(0, 0, 2, 2), (0, 3, 6, 5), (4, 0, 6, 2)], 39, id="u-shape"
        ),
    ],
)
def test_collect_hitbox(points, expected, area):
    shapes = collect_hitbox(horizontal_edges(points))
    assert sorted(shapes) == expected
    covered = tiles(shapes)
    assert len(covered) == len(set(covered)), "shapes overlap"
    assert len(covered) == area


def test_collect_hitbox_from_collect_edges():
    points = parse_data(EXAMPLE)
    assert sorted(collect_hitbox(collect_edges(points))) == [
        (2, 3, 11, 5),
        (7, 1, 11, 2),
        (9, 6, 11, 7),
    ]


def test_collect_hitbox_empty():
    assert collect_hitbox([]) == []


# Example shapes: A = (7,1,11,2), B = (2,3,11,5), C = (9,6,11,7)
#
#   ..............
#   .......AAAAA..
#   .......AAAAA..
#   ..BBBBBBBBBB..
#   ..BBBBBBBBBB..
#   ..BBBBBBBBBB..
#   .........CCC..
#   .........CCC..
@pytest.mark.parametrize(
    "p1, p2, expected",
    [
        # From the puzzle text
        pytest.param(Point(7, 3), Point(11, 1), True, id="example-15"),
        pytest.param(Point(9, 7), Point(9, 5), True, id="example-3"),
        pytest.param(Point(9, 5), Point(2, 3), True, id="example-largest-24"),
        pytest.param(Point(7, 3), Point(2, 3), True, id="example-thin-6"),
        pytest.param(Point(2, 5), Point(11, 1), False, id="example-50"),
        # Inside a single shape
        pytest.param(Point(2, 3), Point(7, 5), True, id="inside-B"),
        pytest.param(Point(8, 1), Point(10, 2), True, id="inside-A"),
        # Spread over more than one shape
        pytest.param(Point(7, 1), Point(11, 5), True, id="A+B"),
        pytest.param(Point(9, 3), Point(11, 7), True, id="B+C"),
        pytest.param(Point(11, 1), Point(9, 7), True, id="A+B+C"),
        # Covered by shapes in parts, but with a gap
        pytest.param(Point(7, 1), Point(11, 7), False, id="7,7-outside"),
        pytest.param(Point(7, 1), Point(9, 7), False, id="A+B+C-missing-7,6"),
        pytest.param(Point(2, 2), Point(11, 3), False, id="B-plus-row-above"),
        pytest.param(Point(7, 1), Point(2, 3), False, id="2,1-outside"),
        pytest.param(Point(9, 7), Point(2, 5), False, id="2,7-outside"),
        # Fully outside
        pytest.param(Point(0, 0), Point(1, 1), False, id="outside"),
    ],
)
def test_is_valid_area(p1, p2, expected):
    shapes = collect_hitbox(collect_edges(parse_data(EXAMPLE)))
    assert is_valid_area(p1, p2, shapes) == expected
    assert is_valid_area(p2, p1, shapes) == expected


# U_SHAPE shapes: (0,0,2,2), (4,0,6,2), (0,3,6,5)
@pytest.mark.parametrize(
    "p1, p2, expected",
    [
        pytest.param(Point(0, 0), Point(2, 5), True, id="left-leg-and-bottom"),
        pytest.param(Point(4, 0), Point(6, 5), True, id="right-leg-and-bottom"),
        pytest.param(Point(0, 3), Point(6, 5), True, id="bottom"),
        pytest.param(Point(0, 0), Point(6, 5), False, id="across-the-gap"),
        pytest.param(Point(2, 0), Point(4, 5), False, id="gap-only-on-top"),
        pytest.param(Point(0, 0), Point(6, 2), False, id="both-legs"),
    ],
)
def test_is_valid_area_u_shape(p1, p2, expected):
    shapes = collect_hitbox(horizontal_edges(U_SHAPE))
    assert is_valid_area(p1, p2, shapes) == expected
    assert is_valid_area(p2, p1, shapes) == expected


def to_data(points: list[Point]) -> str:
    return "".join(f"{p.x},{p.y}\n" for p in points)


@pytest.mark.parametrize(
    "data, expected",
    [
        # From the puzzle text: (9,5) - (2,3)
        pytest.param(EXAMPLE, 24, id="example"),
        # The whole rectangle is the answer
        pytest.param(to_data(RECTANGLE), 24, id="rectangle"),
        # The tall leg (0,0) - (2,5) beats the wide top (0,0) - (4,2) = 15
        pytest.param(to_data(L_SHAPE), 18, id="l-shape"),
    ],
)
def test_main_v2(data, expected):
    assert main(data, version=2) == expected
