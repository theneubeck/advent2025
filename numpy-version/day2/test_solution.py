import numpy as np
import pytest

from day2.solution import find_repeaters, main, parse, parse_into_pairs

EXAMPLE = "".join(
    """11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124""".split()
)


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param("1-3", range(1, 4), id="simple"),
        pytest.param("5-5", range(5, 6), id="single-number"),
        pytest.param("11-22", range(11, 23), id="two-digit"),
        pytest.param("1-3,7-9", [*range(1, 4), *range(7, 10)], id="two-ranges"),
        pytest.param(
            "9-11,95-101", [*range(9, 12), *range(95, 102)], id="digit-change"
        ),
        pytest.param(
            "1188511880-1188511890",
            range(1188511880, 1188511891),
            id="large-numbers",
        ),
        pytest.param("1-2, 4-5\n", [1, 2, 4, 5], id="whitespace"),
    ],
)
def test_parse(data, expected):
    ranges = parse(data)
    assert ranges.tolist() == list(expected)


@pytest.mark.parametrize(
    "numbers, expected",
    [
        pytest.param([11], [["1", "1"]], id="two-digits"),
        pytest.param([1234], [["12", "34"]], id="four-digits"),
        pytest.param([1010], [["10", "10"]], id="inner-zero"),
        pytest.param([12, 3456], [["1", "2"], ["34", "56"]], id="mixed-lengths"),
        pytest.param([1188511885], [["11885", "11885"]], id="ten-digits"),
        pytest.param([], [], id="empty"),
    ],
)
def test_parse_into_pairs(numbers, expected):
    pairs = parse_into_pairs(np.array(numbers, dtype=np.int64))
    assert pairs.tolist() == expected


@pytest.mark.parametrize(
    "numbers, expected",
    [
        pytest.param([11], [11], id="two-same-digits"),
        pytest.param([12], [], id="two-different-digits"),
        pytest.param([7], [], id="single-digit"),
        pytest.param([111], [111], id="three-same-digits"),
        pytest.param([1212], [1212], id="pair-twice"),
        pytest.param([121212], [121212], id="pair-three-times"),
        pytest.param([1231], [], id="not-a-repeat"),
        pytest.param([11, 12, 99, 100], [11, 99], id="mixed"),
    ],
)
def test_find_repeaters(numbers, expected):
    assert find_repeaters(np.array(numbers, dtype=np.int64)).tolist() == expected


@pytest.mark.parametrize(
    "id_range, expected",
    [
        ("11-22", [11, 22]),
        ("95-115", [99, 111]),
        ("998-1012", [999, 1010]),
        ("1188511880-1188511890", [1188511885]),
        ("222220-222224", [222222]),
        ("1698522-1698528", []),
        ("446443-446449", [446446]),
        ("38593856-38593862", [38593859]),
        ("565653-565659", [565656]),
        ("824824821-824824827", [824824824]),
        ("2121212118-2121212124", [2121212121]),
        pytest.param("1-9", [], id="single-digits-only"),
        pytest.param("1-11", [11], id="single-to-two-digits"),
        pytest.param("100-111", [111], id="odd-length-repeat"),
        pytest.param("998-1000", [999], id="length-not-divisible"),
        pytest.param("9999-10001", [9999], id="crosses-to-five-digits"),
        pytest.param("12-13,1212-1212", [1212], id="short-number-used-once"),
        pytest.param("12121-12121", [], id="five-digits-no-split"),
        pytest.param("11111-11111", [11111], id="five-same-digits"),
        pytest.param("123123123-123123123", [123123123], id="triple-of-three"),
        ("9-11", [11]),
    ],
)
def test_find_repeaters_example_ranges(id_range, expected):
    assert find_repeaters(parse(id_range)).tolist() == expected


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(EXAMPLE, 1227775554, id="example"),
        pytest.param("1-9", 0, id="single-digits"),
        pytest.param("11-11", 11, id="single-id-range"),
        pytest.param("10-10", 0, id="single-id-valid"),
        pytest.param("9-11", 11, id="crosses-digit-length"),
        pytest.param("1-100", 495, id="all-two-digit-doubles"),
        pytest.param("1000-1100", 1010, id="four-digits"),
        pytest.param("123123-123123", 123123, id="six-digits"),
        pytest.param("11-22,33-33", 66, id="multiple-ranges"),
        pytest.param("11-22\n", 33, id="trailing-newline"),
    ],
)
def test_main(data, expected):
    assert main(data, version=1) == expected


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(EXAMPLE, 4174379265, id="example"),
        pytest.param("1-9", 0, id="single-digits"),
        pytest.param("11-11", 11, id="single-id-range"),
        pytest.param("10-10", 0, id="single-id-valid"),
        pytest.param("100-999", 4995, id="three-digit-repeats"),
        pytest.param("9-11", 11, id="crosses-digit-length"),
        pytest.param("1-100", 495, id="all-two-digit-doubles"),
        pytest.param("1000-1100", 1010, id="four-digits"),
        pytest.param("123123-123123", 123123, id="six-digits"),
        pytest.param("11-22,33-33", 66, id="multiple-ranges"),
        pytest.param("11-22\n", 33, id="trailing-newline"),
    ],
)
def test_main_v2(data, expected):
    assert main(data, version=2) == expected
