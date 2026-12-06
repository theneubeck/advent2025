import pytest

from day1.solution import main

EXAMPLE = """\
L68
L30
R48
L5
R60
L55
L1
L99
R14
L82
"""


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(EXAMPLE, 3, id="example"),
        pytest.param("", 0, id="empty"),
        pytest.param("R1", 0, id="no-zero"),
        pytest.param("R50", 1, id="right-to-zero"),
        pytest.param("L50", 1, id="left-to-zero"),
        pytest.param("R50\nL50\nR50", 2, id="zero-twice"),
        pytest.param("L50\nR100", 2, id="full-turn-stays-on-zero"),
        pytest.param("L250", 1, id="left-multiple-turns"),
        pytest.param("R1050", 1, id="right-multiple-turns"),
        pytest.param("R50\n\nL10\n", 1, id="blank-lines"),
    ],
)
def test_main(data, expected):
    assert main(data, version=1) == expected


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(EXAMPLE, 6, id="example"),
        pytest.param("", 0, id="empty"),
        pytest.param("R1", 0, id="no-zero"),
        pytest.param("R50", 1, id="right-to-zero"),
        pytest.param("L50", 1, id="left-to-zero"),
        pytest.param("R50\nL50\nR50", 2, id="zero-twice"),
        pytest.param("L50\nR100", 2, id="full-turn-stays-on-zero"),
        pytest.param("L250", 3, id="left-multiple-turns"),
        pytest.param("R1050", 11, id="right-multiple-turns"),
        pytest.param("R50\n\nL10\n", 1, id="blank-lines"),
    ],
)
def test_main_v2(data, expected):
    assert main(data, version=2) == expected
