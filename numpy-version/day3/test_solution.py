import pytest

from day3.solution import get_pairs, main, parse

EXAMPLE = """\
987654321111111
811111111111119
234234234234278
818181911112111
"""


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param("987654321111111", [98], id="example-row-1"),
        pytest.param("811111111111119", [89], id="example-row-2"),
        pytest.param("234234234234278", [78], id="example-row-3"),
        pytest.param("818181911112111", [92], id="example-row-4"),
        pytest.param(EXAMPLE, [98, 89, 78, 92], id="example"),
        pytest.param("12", [12], id="two-digits"),
        pytest.param("21", [21], id="two-digits-descending"),
        pytest.param("99", [99], id="same-digits"),
        pytest.param("19\n91", [19, 91], id="multiple-rows"),
    ],
)
def test_get_pairs(data, expected):
    assert get_pairs(parse(data)).tolist() == expected


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(EXAMPLE, 357, id="example"),
    ],
)
def test_main(data, expected):
    assert main(data, version=1) == expected
