import pytest

from day4.solution import main, parse, solve_v2

EXAMPLE = """\
..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.
"""


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param("@", [[1]], id="single-roll"),
        pytest.param(".", [[0]], id="single-empty"),
        pytest.param("@.@", [[1, 0, 1]], id="one-row"),
        pytest.param("@\n.\n@", [[1], [0], [1]], id="one-column"),
        pytest.param("@.\n.@", [[1, 0], [0, 1]], id="two-by-two"),
        pytest.param("..\n..", [[0, 0], [0, 0]], id="all-empty"),
        pytest.param("@@\n@@", [[1, 1], [1, 1]], id="all-rolls"),
        pytest.param("@.\n.@\n", [[1, 0], [0, 1]], id="trailing-newline"),
    ],
)
def test_parse(data, expected):
    assert parse(data).tolist() == expected


def test_parse_example_shape():
    assert parse(EXAMPLE).shape == (10, 10)


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(EXAMPLE, 13, id="example"),
        pytest.param(EXAMPLE.rstrip("\n"), 13, id="no-trailing-newline"),
        pytest.param(".", 0, id="single-empty-cell"),
        pytest.param("@", 1, id="single-roll"),
        pytest.param("...\n...\n...", 0, id="no-rolls"),
        pytest.param("@@@", 3, id="single-row"),
        pytest.param("@\n@\n@", 3, id="single-column"),
        pytest.param("@@\n@@", 4, id="2x2-full"),
        pytest.param("@@@\n@@@", 4, id="2x3-only-corners"),
        pytest.param("@@\n@@\n@@", 4, id="3x2-only-corners"),
        pytest.param("@@@\n@@@\n@@@", 4, id="3x3-only-corners"),
        pytest.param("@@@\n@@@\n@@@\n@@@", 4, id="4x3-only-corners"),
        pytest.param("@@@@@\n" * 5, 4, id="5x5-only-corners"),
        pytest.param(".@.\n@@@\n.@.", 4, id="plus-centre-has-exactly-4"),
        pytest.param("@@.\n.@.\n.@.", 4, id="centre-has-exactly-3"),
        pytest.param("@@@\n.@.\n.@.", 4, id="centre-has-exactly-4"),
        pytest.param("@@@\n@.@\n@@@", 4, id="empty-centre-not-counted"),
        pytest.param("@.@\n.@.\n@.@", 4, id="x-shape"),
        pytest.param(".@@.\n@@@@\n.@@.", 2, id="blob"),
        pytest.param("@...\n....\n...@", 2, id="isolated-rolls"),
        pytest.param("@@@@@\n@...@\n@@@@@", 10, id="ring"),
        pytest.param("@.@.@\n.@.@.\n@.@.@", 6, id="checkerboard"),
        pytest.param("..@@.@@@@.", 6, id="example-first-row-alone"),
    ],
)
def test_main(data, expected):
    assert main(data, version=1) == expected


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(EXAMPLE, 43, id="example"),
    ],
)
def test_main_v2(data, expected):
    assert main(data, version=2) == expected


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(EXAMPLE, 43, id="example"),
        pytest.param(EXAMPLE.rstrip("\n"), 43, id="no-trailing-newline"),
        pytest.param(".", 0, id="single-empty-cell"),
        pytest.param("@", 1, id="single-roll"),
        pytest.param("...\n...\n...", 0, id="no-rolls"),
        pytest.param("@@@", 3, id="single-row"),
        pytest.param("@\n@\n@", 3, id="single-column"),
        pytest.param("@" * 10, 10, id="long-single-row"),
        pytest.param("@@\n@@", 4, id="2x2-full"),
        pytest.param("@@@\n@@@", 6, id="2x3-full"),
        pytest.param("@@\n@@\n@@", 6, id="3x2-full"),
        pytest.param("@@@\n@@@\n@@@", 9, id="3x3-corners-then-arms-then-centre"),
        pytest.param("@@@@\n@@@@\n@@@@", 12, id="3x4-full"),
        pytest.param("@@@@\n" * 4, 4, id="4x4-only-corners-then-stable"),
        pytest.param("@@@@@\n" * 5, 4, id="5x5-only-corners-then-stable"),
        pytest.param(".@.\n@@@\n.@.", 5, id="plus-arms-then-centre"),
        pytest.param("@@@\n@.@\n@@@", 8, id="ring-corners-then-edges"),
        pytest.param("@@.\n.@.\n.@.", 4, id="centre-has-exactly-3"),
        pytest.param("@@@\n.@.\n.@.", 5, id="t-shape"),
        pytest.param("@.@\n.@.\n@.@", 5, id="x-shape"),
        pytest.param(".@@.\n@@@@\n.@@.", 8, id="blob"),
        pytest.param("@...\n....\n...@", 2, id="isolated-rolls"),
        pytest.param("@@@@@\n@...@\n@@@@@", 12, id="ring"),
        pytest.param("@.@.@\n.@.@.\n@.@.@", 8, id="checkerboard"),
        pytest.param("..@@.@@@@.", 6, id="example-first-row-alone"),
    ],
)
def test_solve_v2(data, expected):
    assert solve_v2(parse(data)) == expected
