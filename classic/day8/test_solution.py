import math

import pytest

from day8.solution import (
    Point,
    combine_them,
    distance,
    get_distances,
    main,
    parse_data,
)

EXAMPLE = """\
162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689
"""


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param("", [], id="empty"),
        pytest.param("162,817,812", [Point(162, 817, 812)], id="single"),
        pytest.param(
            "1,2,3\n4,5,6\n", [Point(1, 2, 3), Point(4, 5, 6)], id="trailing-newline"
        ),
    ],
)
def test_parse_data(data, expected):
    assert parse_data(data) == expected


def test_parse_data_example():
    points = parse_data(EXAMPLE)
    assert len(points) == 20
    assert points[0] == Point(162, 817, 812)
    assert points[-1] == Point(425, 690, 689)


@pytest.mark.parametrize(
    "p1, p2, expected",
    [
        pytest.param(Point(0, 0, 0), Point(0, 0, 0), 0, id="same"),
        pytest.param(Point(0, 0, 0), Point(3, 0, 0), 3, id="x-only"),
        pytest.param(Point(0, 0, 0), Point(0, 3, 0), 3, id="y-only"),
        pytest.param(Point(0, 0, 0), Point(0, 0, 3), 3, id="z-only"),
        pytest.param(Point(0, 0, 0), Point(3, 4, 12), 13, id="3d"),
        pytest.param(Point(1, 1, 1), Point(-2, -3, -11), 13, id="negative-delta"),
    ],
)
def test_distance(p1, p2, expected):
    assert distance(p1, p2) == pytest.approx(expected)
    assert distance(p2, p1) == pytest.approx(expected)


def test_distance_example_closest_pair():
    d = distance(Point(162, 817, 812), Point(425, 690, 689))
    assert d == pytest.approx(math.dist((162, 817, 812), (425, 690, 689)))


def test_get_distances_pair_count():
    assert len(get_distances(parse_data(EXAMPLE))) == 20 * 19 // 2


def test_get_distances_sorted():
    ds = [d for d, _, _ in get_distances(parse_data(EXAMPLE))]
    assert ds == sorted(ds)


def test_get_distances_closest_pairs():
    pairs = [{a, b} for _, a, b in get_distances(parse_data(EXAMPLE))[:4]]
    assert pairs == [
        {Point(162, 817, 812), Point(425, 690, 689)},
        {Point(162, 817, 812), Point(431, 825, 988)},
        {Point(906, 360, 560), Point(805, 96, 715)},
        {Point(431, 825, 988), Point(425, 690, 689)},
    ]


A = Point(162, 817, 812)
B = Point(425, 690, 689)
C = Point(431, 825, 988)
D = Point(906, 360, 560)
E = Point(805, 96, 715)


def multi_box_circuits(circuits):
    """Circuits with more than one box, as frozensets (singletons ignored)."""
    return {frozenset(c) for c in circuits if len(c) > 1}


def circuit_sizes(circuits):
    return sorted((len(c) for c in circuits if len(c) > 1), reverse=True)


def example_distances():
    # combine_them may pop from the list, so always build a fresh one.
    return get_distances(parse_data(EXAMPLE))


@pytest.mark.parametrize(
    "pairs, expected",
    [
        pytest.param(1, {frozenset({A, B})}, id="first-connection"),
        pytest.param(2, {frozenset({A, B, C})}, id="joins-existing-circuit"),
        pytest.param(
            3, {frozenset({A, B, C}), frozenset({D, E})}, id="new-separate-circuit"
        ),
        pytest.param(
            4,
            {frozenset({A, B, C}), frozenset({D, E})},
            id="already-same-circuit-nothing-happens",
        ),
    ],
)
def test_combine_them_first_steps(pairs, expected):
    circuits = combine_them(example_distances()[:pairs])
    assert multi_box_circuits(circuits) == expected


def test_combine_them_ten_connections():
    circuits = combine_them(example_distances(), to_connect=10)
    # 5, 4, 2, 2 plus seven single-box circuits = 11 circuits in total.
    assert circuit_sizes(circuits) == [5, 4, 2, 2]


def test_combine_them_example():
    circuits = combine_them(example_distances(), to_connect=10)
    # Default connection count; example says 11 circuits: 5, 4, 2, 2 + 7 singles.
    assert circuit_sizes(circuits) == [5, 4, 2, 2]


@pytest.mark.parametrize(
    "data, expected",
    [
        # Example answer is after the ten shortest connections.
        pytest.param(EXAMPLE, 40, id="example"),
    ],
)
def test_main_v1(data, expected):
    assert main(data, version=1, to_connect=10) == expected


@pytest.mark.parametrize(
    "data, expected",
    [
        # Last connection is 216,146,977 <-> 117,168,530: 216 * 117
        pytest.param(EXAMPLE, 25272, id="example"),
        # Only one pair, so it is the last connection: 1 * 7
        pytest.param("1,0,0\n7,0,0", 7, id="two-boxes"),
        # 0-2 first, then 2-10 joins everything: 2 * 10
        pytest.param("0,0,0\n2,0,0\n10,0,0", 20, id="three-in-a-line"),
        # 1-2, 2-3, then 1-3 is already connected, then 3-100: 3 * 100
        pytest.param("1,0,0\n2,0,0\n3,0,0\n100,0,0", 300, id="skips-already-connected"),
        # Two pairs form first, then 8-40 joins the two circuits: 8 * 40
        pytest.param("7,0,0\n8,0,0\n40,0,0\n41,0,0", 320, id="joins-two-circuits"),
    ],
)
def test_main_v2(data, expected):
    assert main(data, version=2) == expected
