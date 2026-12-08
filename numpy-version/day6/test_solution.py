import numpy as np
import pytest

from day6.solution import calculate_matrix, main, parse, parse_chars, split_matrix

EXAMPLE = "123 328  51 64 \n 45 64  387 23 \n  6 98  215 314\n*   +   *   +  \n"
# Every line padded to the same width, as in the real input.
EXAMPLE_PADDED = "123 328  51 64 \n 45 64  387 23 \n  6 98  215 314\n*   +   *   +  \n"
# The same lines without trailing spaces, so they have different lengths.
EXAMPLE_RAGGED = "123 328  51 64\n 45 64  387 23\n  6 98  215 314\n*   +   *   +\n"


@pytest.mark.parametrize(
    "data, expected_labels, expected_numbers",
    [
        pytest.param(
            EXAMPLE,
            ["*", "+", "*", "+"],
            [[123, 45, 6], [328, 64, 98], [51, 387, 215], [64, 23, 314]],
            id="example",
        ),
        pytest.param(
            EXAMPLE.rstrip("\n"),
            ["*", "+", "*", "+"],
            [[123, 45, 6], [328, 64, 98], [51, 387, 215], [64, 23, 314]],
            id="no-trailing-newline",
        ),
        pytest.param("1\n2\n+\n", ["+"], [[1, 2]], id="single-column"),
        pytest.param("5 5\n+ *\n", ["+", "*"], [[5], [5]], id="single-row"),
        pytest.param(
            " 1  2\n10 20\n +  *\n", ["+", "*"], [[1, 10], [2, 20]], id="right-aligned"
        ),
        pytest.param(
            "1  10\n22 3\n+  *\n", ["+", "*"], [[1, 22], [10, 3]], id="left-aligned"
        ),
        pytest.param(
            "   3   4   \n   5   6   \n   *   +   \n",
            ["*", "+"],
            [[3, 5], [4, 6]],
            id="extra-surrounding-spaces",
        ),
    ],
)
def test_parse(data, expected_labels, expected_numbers):
    labels, numbers = parse(data)
    assert list(labels) == expected_labels
    assert numbers.astype(int).tolist() == expected_numbers


@pytest.mark.parametrize(
    "labels, data, expected",
    [
        pytest.param(
            ["*", "+", "*", "+"],
            [[123, 45, 6], [328, 64, 98], [51, 387, 215], [64, 23, 314]],
            [33210, 490, 4243455, 401],
            id="example",
        ),
        pytest.param(["+"], [[1, 2]], [3], id="single-sum"),
        pytest.param(["*"], [[2, 3, 4]], [24], id="single-product"),
        pytest.param(["+"], [[7]], [7], id="one-number-sum"),
        pytest.param(["*"], [[7]], [7], id="one-number-product"),
        pytest.param(["*"], [[5, 0, 9]], [0], id="zero-in-product"),
        pytest.param(["+"], [[0, 0]], [0], id="all-zeros-sum"),
        pytest.param(["*", "+"], [[2, 3], [2, 3]], [6, 5], id="same-numbers-both-ops"),
        pytest.param(["+", "*"], [[5], [5]], [5, 5], id="one-number-per-problem"),
        pytest.param(
            ["+", "*", "+", "*", "+"], [[1, 1]] * 5, [2, 1, 2, 1, 2], id="alternating"
        ),
        pytest.param(["*"], [[999999, 999999, 999999]], [999999**3], id="big-product"),
    ],
)
def test_calculate_matrix(labels, data, expected):
    result = calculate_matrix(np.array(labels), np.array(data))
    assert result.tolist() == expected


EXAMPLE_PADDED_NUMBERS = [
    [1, -1, -1],
    [2, 4, -1],
    [3, 5, 6],
    [-1, -1, -1],
    [3, 6, 9],
    [2, 4, 8],
    [8, -1, -1],
    [-1, -1, -1],
    [-1, 3, 2],
    [5, 8, 1],
    [1, 7, 5],
    [-1, -1, -1],
    [6, 2, 3],
    [4, 3, 1],
    [-1, -1, 4],
]


# One row per character column: digits top to bottom, a space read as -1.
# One label per problem, left to right.
@pytest.mark.parametrize(
    "data, expected_labels, expected_numbers",
    [
        pytest.param(
            EXAMPLE_PADDED,
            ["*", "+", "*", "+"],
            EXAMPLE_PADDED_NUMBERS,
            id="example-padded",
        ),
        pytest.param(
            EXAMPLE_PADDED.rstrip("\n"),
            ["*", "+", "*", "+"],
            EXAMPLE_PADDED_NUMBERS,
            id="no-trailing-newline",
        ),
        pytest.param("1\n2\n+\n", ["+"], [[1, 2]], id="single-digit-column"),
        pytest.param("12\n34\n* \n", ["*"], [[1, 3], [2, 4]], id="two-digit-columns"),
        pytest.param(
            "1 2\n3 4\n+ *\n",
            ["+", "*"],
            [[1, 3], [-1, -1], [2, 4]],
            id="two-problems",
        ),
        pytest.param(" 7\n89\n+ \n", ["+"], [[-1, 8], [7, 9]], id="blank-at-top"),
        pytest.param("78\n9 \n* \n", ["*"], [[7, 9], [8, -1]], id="blank-at-bottom"),
        pytest.param(
            "12 3\n4  5\n*  +\n",
            ["*", "+"],
            [[1, 4], [2, -1], [-1, -1], [3, 5]],
            id="operator-carried-over-blanks",
        ),
        pytest.param("5\n0\n*\n", ["*"], [[5, 0]], id="real-zero-digit"),
        pytest.param(
            EXAMPLE_RAGGED,
            ["*", "+", "*", "+"],
            EXAMPLE_PADDED_NUMBERS,
            id="ragged-example",
        ),
        pytest.param(
            "1 2\n3 4 \n+ *\n",
            ["+", "*"],
            [[1, 3], [-1, -1], [2, 4], [-1, -1]],
            id="one-line-longer",
        ),
        pytest.param(
            "12\n34\n*\n", ["*"], [[1, 3], [2, 4]], id="operator-line-shorter"
        ),
    ],
)
def test_parse_chars(data, expected_labels, expected_numbers):
    labels, numbers = parse_chars(data)
    assert labels.tolist() == expected_labels
    assert numbers.tolist() == expected_numbers


# Rows that are all zeros (blank columns) separate the parts.
# They are not part of the output.
@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param([[1, 3], [0, 0], [2, 4]], [[[1, 3]], [[2, 4]]], id="one-split"),
        pytest.param([[1, 2]], [[[1, 2]]], id="no-split"),
        pytest.param(
            [[1, 4], [2, 0], [0, 0], [3, 5], [4, 0]],
            [[[1, 4], [2, 0]], [[3, 5], [4, 0]]],
            id="zero-inside-part-kept",
        ),
        pytest.param(
            [[1], [0], [2], [0], [3]], [[[1]], [[2]], [[3]]], id="several-splits"
        ),
    ],
)
def test_split_matrix(data, expected):
    parts = split_matrix(np.array(data))
    assert [part.tolist() for part in parts] == expected


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(EXAMPLE, 4277556, id="example"),
        pytest.param(EXAMPLE.rstrip("\n"), 4277556, id="no-trailing-newline"),
        pytest.param("1\n2\n+\n", 3, id="single-column-sum"),
        pytest.param("2\n3\n4\n*\n", 24, id="single-column-product"),
        pytest.param("5 5\n+ *\n", 10, id="one-number-per-column"),
        pytest.param(" 1  2\n10 20\n +  *\n", 51, id="right-aligned-numbers"),
        pytest.param("1  10\n22 3\n+  *\n", 53, id="left-aligned-numbers"),
        pytest.param(
            "   3   4   \n   5   6   \n   *   +   \n", 25, id="extra-surrounding-spaces"
        ),
        pytest.param("0 7\n9 0\n* +\n", 7, id="zeros"),
        pytest.param("1 1 1 1 1\n1 1 1 1 1\n+ * + * +\n", 8, id="many-columns"),
        pytest.param("999999\n999999\n999999\n*\n", 999999**3, id="big-product"),
    ],
)
def test_main(data, expected):
    assert main(data, version=1) == expected


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(EXAMPLE, 3263827, id="example"),
        pytest.param(EXAMPLE_PADDED, 3263827, id="example-padded"),
        pytest.param(EXAMPLE_PADDED.rstrip("\n"), 3263827, id="no-trailing-newline"),
        pytest.param("1\n2\n+\n", 12, id="single-digit-column"),
        pytest.param("12\n34\n+ \n", 37, id="two-digit-columns-sum"),
        pytest.param("12\n34\n* \n", 312, id="two-digit-columns-product"),
        pytest.param("1 2\n3 4\n+ *\n", 37, id="two-problems"),
        pytest.param(" 7\n89\n+ \n", 87, id="blank-at-top"),
        pytest.param("78\n9 \n* \n", 632, id="blank-at-bottom"),
        pytest.param("12 3\n4  5\n*  +\n", 63, id="operator-carried-over-blanks"),
        pytest.param("123\n+  \n", 6, id="single-row"),
        pytest.param("50\n01\n* \n", 50, id="zero-digit"),
        pytest.param("999\n999\n999\n*  \n", 997002999, id="three-digit-product"),
        pytest.param("1 23\n4 56\n+ * \n", 914, id="parts-of-different-width"),
        pytest.param(
            "12 3 45\n67 8 9 \n*  + + \n", 524, id="three-parts-different-widths"
        ),
        pytest.param(EXAMPLE_RAGGED, 3263827, id="ragged-example"),
        pytest.param("1 2\n3 4 \n+ *\n", 37, id="one-line-longer"),
        pytest.param("1 2 \n3 4\n+ *\n", 37, id="first-line-longer"),
        pytest.param("12\n34\n*\n", 312, id="operator-line-shorter"),
    ],
)
def test_main_v2(data, expected):
    assert main(data, version=2) == expected
