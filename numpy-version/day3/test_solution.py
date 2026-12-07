import pytest

from day3.solution import get_pairs, get_range, main, parse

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
        pytest.param("11", [11], id="two-equal-digits"),
        pytest.param("1111", [11], id="all-same"),
        pytest.param("123", [23], id="ascending"),
        pytest.param("321", [32], id="descending"),
        pytest.param("1239", [39], id="max-digit-last-cannot-be-first"),
        pytest.param("9123", [93], id="max-digit-first"),
        pytest.param("1991", [99], id="repeated-max-in-middle"),
        pytest.param("9119", [99], id="repeated-max-at-ends"),
        pytest.param("19181", [98], id="max-then-second-best-later"),
        pytest.param("81119", [89], id="first-not-max-but-best-tens"),
        pytest.param("5432198", [98], id="best-pair-at-end"),
        pytest.param("1239\n9123\n1991", [39, 93, 99], id="mixed-rows"),
    ],
)
def test_get_pairs(data, expected):
    assert get_pairs(parse(data).astype(int)).tolist() == expected


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(EXAMPLE, 357, id="example"),
        pytest.param("987654321111111\n", 98, id="single-bank"),
        pytest.param("987654321111111", 98, id="no-trailing-newline"),
        pytest.param("12\n21\n", 33, id="two-short-banks"),
        pytest.param("11\n11\n11\n", 33, id="all-ones"),
        pytest.param("99\n99\n", 198, id="all-nines"),
        pytest.param("1239\n9123\n1991\n", 39 + 93 + 99, id="mixed-banks"),
        pytest.param("\n12\n\n34\n\n", 46, id="blank-lines-ignored"),
    ],
)
def test_main(data, expected):
    assert main(data, version=1) == expected


@pytest.mark.parametrize(
    "data, d, expected",
    [
        pytest.param(
            EXAMPLE,
            12,
            [987654321111, 811111111119, 434234234278, 888911112111],
            id="example-width-12",
        ),
        pytest.param("1234", 2, [34], id="ascending"),
        pytest.param("4321", 2, [43], id="descending"),
        pytest.param("1234", 4, [1234], id="pick-whole-row"),
        pytest.param("1234", 1, [4], id="pick-one"),
        pytest.param("0012", 2, [12], id="leading-zeros"),
        pytest.param("000", 2, [0], id="all-zeros"),
        pytest.param("5555", 2, [55], id="all-same"),
        pytest.param("2314", 2, [34], id="skip-one-in-middle"),
        pytest.param("1919", 2, [99], id="skip-to-repeat"),
        pytest.param("12945", 2, [95], id="not-adjacent"),
        pytest.param("91234", 3, [934], id="keep-first-skip-middle"),
        pytest.param("1029384756", 5, [98756], id="zeros-inside"),
        pytest.param("9081726354", 3, [987], id="every-other-digit"),
        pytest.param("31415926", 4, [5926], id="pi-digits"),
        pytest.param("9" * 13, 12, [999999999999], id="twelve-of-thirteen"),
        pytest.param("1291\n5123", 2, [91, 53], id="per-row"),
        pytest.param("1234\n4321", 3, [234, 432], id="per-row-width-three"),
        pytest.param("123\n456\n789", 2, [23, 56, 89], id="three-rows"),
        pytest.param("1234\n", 2, [34], id="trailing-newline"),
        pytest.param("\n12\n\n34\n", 1, [2, 4], id="blank-lines"),
    ],
)
def test_get_range(data, d, expected):
    assert get_range(parse(data), d).tolist() == expected


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(EXAMPLE, 3121910778619, id="example"),
        pytest.param("987654321111111", 987654321111, id="example-row-1"),
        pytest.param("811111111111119", 811111111119, id="example-row-2"),
        pytest.param("234234234234278", 434234234278, id="example-row-3"),
        pytest.param("818181911112111", 888911112111, id="example-row-4"),
        pytest.param("123456789012", 123456789012, id="exactly-12-digits"),
        pytest.param("111111111111", 111111111111, id="exactly-12-ones"),
        pytest.param("9" * 13, 999999999999, id="all-nines"),
        pytest.param("1234567890123", 234567890123, id="drop-leading-digit"),
        pytest.param("9876543210123", 987654321123, id="drop-zero-in-middle"),
        pytest.param("1111111111119", 111111111119, id="max-digit-last"),
        pytest.param("9" + "1" * 20, int("9" + "1" * 11), id="long-bank"),
        pytest.param("987654321111111\n", 987654321111, id="single-bank"),
        pytest.param("0" * 12, 0, id="all-zeros"),
        pytest.param("1" + "0" * 12, 100000000000, id="one-then-zeros"),
        pytest.param("0" * 12 + "1", 1, id="zeros-then-one"),
        pytest.param("9" * 12 + "1", 999999999999, id="drop-last-digit"),
        pytest.param("1" + "9" * 12, 999999999999, id="drop-first-digit"),
        pytest.param("5" * 11 + "95", 555555555595, id="max-digit-second-last"),
        pytest.param("12345678901234567890", 901234567890, id="twenty-digits"),
        pytest.param("98765432109876", 987654329876, id="descending-twice"),
        pytest.param("919191919191919191", 999999919191, id="alternating"),
        pytest.param(
            "123456789012\n111111111111\n", 234567900123, id="two-exact-banks"
        ),
        pytest.param(
            "\n123456789012\n\n111111111111\n\n", 234567900123, id="blank-lines"
        ),
        pytest.param(
            "9999999999991\n1999999999999", 1999999999998, id="no-trailing-newline"
        ),
    ],
)
def test_main_v2(data, expected):
    assert main(data, version=2) == expected
