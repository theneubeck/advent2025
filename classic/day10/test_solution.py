import pytest

from day10.solution import main

EXAMPLE = """\
[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}
"""


@pytest.mark.parametrize(
    "data, expected",
    [
        (EXAMPLE, 7),
    ],
)
def test_main_v1(data, expected):
    assert main(data, version=1) == expected


@pytest.mark.parametrize(
    "data, expected",
    [
        (EXAMPLE, 0),
    ],
)
def test_main_v2(data, expected):
    assert main(data, version=2) == expected
