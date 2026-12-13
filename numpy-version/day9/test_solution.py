import pytest

from day9.solution import main, parse, print_out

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

EXAMPLE_POINTS = [[7, 1], [11, 1], [11, 7], [9, 7], [9, 5], [2, 5], [2, 3], [7, 3]]

RECTANGLE = "0,0\n5,0\n5,3\n0,3\n"
# x 0..4 for rows 0-2, then x 0..2 for rows 3-5.
L_SHAPE = "0,0\n4,0\n4,2\n2,2\n2,5\n0,5\n"
# Two legs at the top that join into one block further down.
U_SHAPE = "0,0\n2,0\n2,3\n4,3\n4,0\n6,0\n6,5\n0,5\n"


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(EXAMPLE, EXAMPLE_POINTS, id="example"),
        pytest.param(EXAMPLE.rstrip("\n"), EXAMPLE_POINTS, id="no-trailing-newline"),
        pytest.param("3,4", [[3, 4]], id="single-point"),
        pytest.param("0,0\n0,0\n", [[0, 0], [0, 0]], id="duplicates-kept"),
        pytest.param("9,1\n1,9\n", [[9, 1], [1, 9]], id="order-kept"),
        pytest.param("98765,43210\n1,2\n", [[98765, 43210], [1, 2]], id="multi-digit"),
    ],
)
def test_parse(data, expected):
    points = parse(data)
    assert points.shape == (len(expected), 2)
    assert points.tolist() == expected


# Area counts tiles, so both corners are included: (|dx| + 1) * (|dy| + 1).
@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(EXAMPLE, 50, id="example"),
        pytest.param(EXAMPLE.rstrip("\n"), 50, id="no-trailing-newline"),
        pytest.param("1,1\n4,3\n", 12, id="two-points"),
        pytest.param("4,3\n1,1\n", 12, id="two-points-reversed"),
        pytest.param("9,7\n2,1\n", 56, id="anti-diagonal"),
        pytest.param("0,5\n9,5\n", 10, id="same-row"),
        pytest.param("5,0\n5,9\n", 10, id="same-column"),
        pytest.param("0,0\n1,0\n1,1\n0,1\n", 4, id="2x2-square"),
        pytest.param(RECTANGLE, 24, id="rectangle"),
        pytest.param(L_SHAPE, 30, id="l-shape"),
        pytest.param(U_SHAPE, 42, id="u-shape"),
        pytest.param("0,0\n99999,99999\n", 10_000_000_000, id="large-coords"),
    ],
)
def test_main(data, expected):
    assert main(data, version=1) == expected


# The rectangle may only cover tiles inside the loop (edges included).
@pytest.mark.parametrize(
    "data, expected",
    [
        # From the puzzle text: (9,5) - (2,3)
        pytest.param(EXAMPLE, 24, id="example"),
        pytest.param(EXAMPLE.rstrip("\n"), 24, id="no-trailing-newline"),
        pytest.param("0,0\n1,0\n1,1\n0,1\n", 4, id="2x2-square"),
        # The whole rectangle is the answer
        pytest.param(RECTANGLE, 24, id="rectangle"),
        # The tall leg (0,0) - (2,5) beats the wide top (0,0) - (4,2) = 15
        pytest.param(L_SHAPE, 18, id="l-shape"),
        # One leg plus the bottom; spanning both legs crosses the gap
        pytest.param(U_SHAPE, 18, id="u-shape"),
    ],
)
def test_main_v2(data, expected):
    assert main(data, version=2) == expected


# Red tiles are #, everything else is ".". The grid starts at 0,0 and has two
# extra columns to the right and one extra row below, as in the puzzle text.
@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(
            EXAMPLE,
            """\
..............
.......#...#..
..............
..#....#......
..............
..#......#....
..............
.........#.#..
..............
""",
            id="example",
        ),
        pytest.param("1,1", "....\n.#..\n....\n", id="single-point"),
        pytest.param("0,0", "#..\n...\n", id="origin"),
        pytest.param("0,0\n2,1", "#....\n..#..\n.....\n", id="two-points"),
    ],
)
def test_print_out(data, expected, capsys):
    print_out(parse(data))
    assert capsys.readouterr().out.splitlines() == expected.splitlines()
