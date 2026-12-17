import numpy as np
import pytest

from day10.solution import (
    hot_encode,
    is_equal,
    main,
    parse_data,
    parse_line,
    press_buttons,
)

EXAMPLE = """\
[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}
"""


@pytest.mark.parametrize(
    "s, length, expected",
    [
        pytest.param("(3)", 4, [[0, 0, 0, 1]], id="single"),
        pytest.param("(1,3)", 4, [[0, 1, 0, 1]], id="pair"),
        pytest.param(" (3) (1,3) ", 4, [[0, 0, 0, 1], [0, 1, 0, 1]], id="two-groups"),
        pytest.param("(0,1,2,3,4)", 5, [[1, 1, 1, 1, 1]], id="all"),
        pytest.param("(0)", 1, [[1]], id="length-1"),
        pytest.param("()", 3, [[0, 0, 0]], id="empty-group"),
    ],
)
def test_hot_encode(s, length, expected):
    np.testing.assert_array_equal(hot_encode(s, length), expected)


def test_hot_encode_no_groups():
    assert hot_encode("", 4).shape == (0, 4)


def test_parse_line_first_example_row():
    lights, buttons, voltage = parse_line(EXAMPLE.splitlines()[0])
    np.testing.assert_array_equal(lights, [0, 1, 1, 0])
    np.testing.assert_array_equal(
        buttons,
        [
            [0, 0, 0, 1],
            [0, 1, 0, 1],
            [0, 0, 1, 0],
            [0, 0, 1, 1],
            [1, 0, 1, 0],
            [1, 1, 0, 0],
        ],
    )
    np.testing.assert_array_equal(voltage, [3, 5, 4, 7])


@pytest.mark.parametrize(
    "row, lights, n_buttons",
    [
        pytest.param(EXAMPLE.splitlines()[0], [0, 1, 1, 0], 6, id="example-1"),
        pytest.param(EXAMPLE.splitlines()[1], [0, 0, 0, 1, 0], 5, id="example-2"),
        pytest.param(EXAMPLE.splitlines()[2], [0, 1, 1, 1, 0, 1], 4, id="example-3"),
        pytest.param("[#] (0) {1}", [1], 1, id="tiny"),
    ],
)
def test_parse_line_shapes(row, lights, n_buttons):
    parsed_lights, buttons, _ = parse_line(row)
    np.testing.assert_array_equal(parsed_lights, lights)
    assert buttons.shape == (n_buttons, len(lights))


# Expected (lights, buttons, voltage) for each example line.
PARSED_1 = (
    [0, 1, 1, 0],
    [
        [0, 0, 0, 1],
        [0, 1, 0, 1],
        [0, 0, 1, 0],
        [0, 0, 1, 1],
        [1, 0, 1, 0],
        [1, 1, 0, 0],
    ],
    [3, 5, 4, 7],
)
PARSED_2 = (
    [0, 0, 0, 1, 0],
    [
        [1, 0, 1, 1, 1],
        [0, 0, 1, 1, 0],
        [1, 0, 0, 0, 1],
        [1, 1, 1, 0, 0],
        [0, 1, 1, 1, 1],
    ],
    [7, 5, 12, 7, 2],
)
PARSED_3 = (
    [0, 1, 1, 1, 0, 1],
    [
        [1, 1, 1, 1, 1, 0],
        [1, 0, 0, 1, 1, 0],
        [1, 1, 1, 0, 1, 1],
        [0, 1, 1, 0, 0, 0],
    ],
    [10, 11, 11, 5, 10, 5],
)
EXAMPLE_LINES = EXAMPLE.splitlines()


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param("", [], id="empty"),
        pytest.param(EXAMPLE_LINES[0] + "\n", [PARSED_1], id="example-line-1"),
        pytest.param(EXAMPLE_LINES[1] + "\n", [PARSED_2], id="example-line-2"),
        pytest.param(EXAMPLE_LINES[2] + "\n", [PARSED_3], id="example-line-3"),
        pytest.param(EXAMPLE_LINES[0], [PARSED_1], id="no-trailing-newline"),
        pytest.param(
            "\n".join(reversed(EXAMPLE_LINES)) + "\n",
            [PARSED_3, PARSED_2, PARSED_1],
            id="order-kept",
        ),
        pytest.param(EXAMPLE, [PARSED_1, PARSED_2, PARSED_3], id="example"),
        pytest.param("[#] (0) {1}\n", [([1], [[1]], [1])], id="smallest"),
        pytest.param("[..] (0,1) {0,0}\n", [([0, 0], [[1, 1]], [0, 0])], id="all-off"),
        pytest.param(
            "[##] (1) (0) {5,9}\n",
            [([1, 1], [[0, 1], [1, 0]], [5, 9])],
            id="buttons-keep-their-order",
        ),
        pytest.param(
            "[#.#] (0,2) (0,2) {1,1,1}\n",
            [([1, 0, 1], [[1, 0, 1], [1, 0, 1]], [1, 1, 1])],
            id="duplicate-buttons-kept",
        ),
        pytest.param(
            "[.....#] (5) {0,0,0,0,0,123}\n",
            [([0, 0, 0, 0, 0, 1], [[0, 0, 0, 0, 0, 1]], [0, 0, 0, 0, 0, 123])],
            id="last-light",
        ),
    ],
)
def test_parse_data(data, expected):
    parsed = parse_data(data)
    assert len(parsed) == len(expected)
    for (lights, buttons, voltage), (exp_lights, exp_buttons, exp_voltage) in zip(
        parsed, expected
    ):
        np.testing.assert_array_equal(lights, exp_lights)
        np.testing.assert_array_equal(buttons, exp_buttons)
        assert buttons.shape == (len(exp_buttons), len(exp_lights))
        np.testing.assert_array_equal(voltage, exp_voltage)


EXAMPLE_BUTTONS = parse_line(EXAMPLE.splitlines()[0])[1]


def toggle_every_pair(results, buttons):
    # Each results row toggled by each buttons row, sorted, duplicates removed.
    rows = {tuple((r ^ b).tolist()) for r in results for b in buttons}
    return [list(row) for row in sorted(rows)]


@pytest.mark.parametrize(
    "results, buttons, expected",
    [
        pytest.param(
            np.array([[1, 0, 1], [0, 1, 0], [1, 1, 1]]),
            np.array([[1, 0, 0], [0, 0, 1]]),
            [
                [0, 0, 1],
                [0, 1, 1],
                [1, 0, 0],
                [1, 1, 0],
            ],
            id="3-vs-2-rows",
        ),
        pytest.param(
            np.array([[0, 0]]),
            np.array([[1, 0], [0, 1]]),
            [[0, 1], [1, 0]],
            id="from-all-off",
        ),
        pytest.param(
            np.array([[0, 0], [1, 1]]),
            np.array([[1, 0], [0, 1]]),
            [[0, 1], [1, 0]],
            id="duplicates-removed",
        ),
        pytest.param(
            np.array([[1, 1]]),
            np.array([[1, 1]]),
            [[0, 0]],
            id="toggle-back-to-off",
        ),
        pytest.param(
            EXAMPLE_BUTTONS,
            EXAMPLE_BUTTONS,
            toggle_every_pair(EXAMPLE_BUTTONS, EXAMPLE_BUTTONS),
            id="example-buttons-as-both",
        ),
        pytest.param(
            np.array([[0, 1, 1, 0], [1, 0, 0, 1]]),
            EXAMPLE_BUTTONS,
            toggle_every_pair(np.array([[0, 1, 1, 0], [1, 0, 0, 1]]), EXAMPLE_BUTTONS),
            id="2-vs-6-rows",
        ),
    ],
)
def test_press_buttons(results, buttons, expected):
    pressed = press_buttons(results, buttons)
    assert pressed.shape == (len(expected), buttons.shape[1])
    assert pressed.tolist() == expected  # sorted, unique rows


def test_press_buttons_values_are_bits():
    pressed = press_buttons(EXAMPLE_BUTTONS, EXAMPLE_BUTTONS)
    assert set(np.unique(pressed)) <= {0, 1}


# is_equal: grid = press count per button (one row, or many candidate rows);
# value = grid @ buttons; True if any row equals solution.


@pytest.mark.parametrize(
    "grid, buttons, solution, expected",
    [
        pytest.param([0, 0], [[1, 0], [0, 1]], [0, 0], True, id="no-presses"),
        pytest.param([1, 0], [[1, 0], [0, 1]], [1, 0], True, id="one-press"),
        pytest.param([2, 3], [[1, 0], [0, 1]], [2, 3], True, id="repeat-presses"),
        pytest.param([2, 3], [[1, 0], [0, 1]], [3, 2], False, id="swapped"),
        pytest.param([3, 2], [[1, 1], [1, 0]], [5, 3], True, id="overlapping"),
        pytest.param([1, 1], [[1, 0], [0, 1]], [2, 0], False, id="same-sum-wrong"),
        pytest.param(
            [1, 3, 0, 3, 1, 2],  # puzzle text: 10 presses for line 1
            EXAMPLE_BUTTONS,
            [3, 5, 4, 7],
            True,
            id="example-line-1",
        ),
        pytest.param(
            [1, 3, 0, 3, 1, 1],
            EXAMPLE_BUTTONS,
            [3, 5, 4, 7],
            False,
            id="example-line-1-one-short",
        ),
        # Many candidate rows: True if any row matches
        pytest.param(
            [[1, 0], [0, 1]], [[1, 0], [0, 1]], [0, 1], True, id="rows-second-matches"
        ),
        pytest.param(
            [[1, 0], [0, 1]], [[1, 0], [0, 1]], [1, 1], False, id="rows-none-match"
        ),
        pytest.param(
            [[1, 1], [2, 0], [1, 1]],
            [[1, 0], [0, 1]],
            [1, 1],
            True,
            id="rows-several-match",
        ),
        pytest.param(
            [[1, 3, 0, 3, 1, 1], [1, 3, 0, 3, 1, 2]],
            EXAMPLE_BUTTONS,
            [3, 5, 4, 7],
            True,
            id="rows-example-line-1",
        ),
        pytest.param(
            [[1, 3, 0, 3, 1, 2]],
            EXAMPLE_BUTTONS,
            [3, 5, 4, 7],
            True,
            id="rows-single-row",
        ),
    ],
)
def test_is_equal(grid, buttons, solution, expected):
    assert (
        bool(is_equal(np.array(grid), np.array(buttons), np.array(solution)))
        is expected
    )


BUTTONS_2 = parse_line(EXAMPLE.splitlines()[1])[1]
BUTTONS_3 = parse_line(EXAMPLE.splitlines()[2])[1]
UNIT = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]


# is_equal with many candidate rows: True when one or more rows match.
@pytest.mark.parametrize(
    "grid, buttons, solution, expected",
    [
        pytest.param(
            [[1, 0], [0, 2], [3, 3]], [[1, 0], [0, 1]], [1, 0], True, id="first-row"
        ),
        pytest.param(
            [[0, 2], [3, 3], [1, 0]], [[1, 0], [0, 1]], [1, 0], True, id="last-row"
        ),
        pytest.param(
            [[2, 2], [2, 2], [2, 2]], [[1, 0], [0, 1]], [2, 2], True, id="all-rows"
        ),
        pytest.param(
            [[1, 2], [0, 0], [1, 2]],
            [[1, 0], [0, 1]],
            [1, 2],
            True,
            id="duplicate-match-rows",
        ),
        pytest.param(
            [[1, 0], [0, 1], [1, 1]],
            [[1, 0], [0, 1]],
            [2, 2],
            False,
            id="close-but-none",
        ),
        pytest.param(np.eye(3, dtype=int), UNIT, [0, 1, 0], True, id="eye-one-press"),
        pytest.param(np.eye(3, dtype=int), UNIT, [1, 1, 0], False, id="eye-needs-two"),
        pytest.param(
            np.eye(3, dtype=int), UNIT, [0, 0, 0], False, id="eye-zero-not-in-grid"
        ),
        pytest.param(
            [[1, 0, 1], [0, 1, 1], [2, 0, 0]],
            [[1, 1, 0], [0, 1, 1], [1, 0, 1]],  # overlapping buttons
            [2, 1, 1],
            True,
            id="overlapping-first-of-two",
        ),
        pytest.param(
            [[2, 5, 0, 5, 1], [2, 5, 0, 5, 0], [0, 0, 0, 0, 0]],
            BUTTONS_2,
            [7, 5, 12, 7, 2],
            True,
            id="example-line-2",  # puzzle text: 12 presses
        ),
        pytest.param(
            [[5, 0, 5, 1], [5, 0, 5, 0], [5, 1, 5, 1]],
            BUTTONS_3,
            [10, 11, 11, 5, 10, 5],
            True,
            id="example-line-3",  # puzzle text: 11 presses
        ),
        pytest.param(
            [[5, 0, 5, 0], [5, 1, 5, 1], [4, 0, 5, 1]],
            BUTTONS_3,
            [10, 11, 11, 5, 10, 5],
            False,
            id="example-line-3-none",
        ),
    ],
)
def test_is_equal_many_rows(grid, buttons, solution, expected):
    assert (
        bool(is_equal(np.array(grid), np.array(buttons), np.array(solution)))
        is expected
    )


LINES = EXAMPLE.splitlines()


MORE_MACHINES = [
    "[.#.#] (0,1) (1,2) (2,3) {1,2,2,1}",
    "[#..#] (0,1) (1,2) (2,3) (0,3) {2,1,1,2}",
    "[####] (0,1,2,3) (0) (3) {4,3,3,4}",
    "[#.#.#] (0,1) (1,2) (2,3) (3,4) (0,2,4) {3,3,3,3,3}",
    "[.#] (0) (1) (0,1) {4,6}",
    "[#] (0) {7}",
    "[##.] (0,1) (1,2) (0,2) {2,2,2}",
]


@pytest.mark.parametrize(
    "data, expected",
    [
        pytest.param(LINES[0] + "\n", 2, id="example-line-1"),
        pytest.param(LINES[1] + "\n", 3, id="example-line-2"),
        pytest.param(LINES[2] + "\n", 2, id="example-line-3"),
        pytest.param("\n".join(LINES[:2]) + "\n", 5, id="example-lines-1-2"),
        pytest.param(EXAMPLE, 7, id="example"),
        # Small hand-made machines
        pytest.param("[#.] (0) (1) {1,1}\n", 1, id="one-press"),
        pytest.param("[##] (0) (1) {1,1}\n", 2, id="two-presses"),
        pytest.param("[###] (0) (1) (2) {1,1,1}\n", 3, id="three-presses"),
        pytest.param("[##] (0,1) (0) {1,1}\n", 1, id="one-button-does-all"),
        pytest.param(
            "[#.] (0) (1) {1,1}\n[##] (0) (1) {1,1}\n", 3, id="hand-made-summed"
        ),
        pytest.param(MORE_MACHINES[0] + "\n", 2, id="chain"),
        pytest.param(MORE_MACHINES[1] + "\n", 1, id="ring"),
        pytest.param(MORE_MACHINES[2] + "\n", 1, id="wide-button"),
        pytest.param(MORE_MACHINES[3] + "\n", 1, id="five-lights"),
        pytest.param(MORE_MACHINES[4] + "\n", 1, id="overlapping-buttons"),
        pytest.param(MORE_MACHINES[5] + "\n", 1, id="single-light"),
        pytest.param(MORE_MACHINES[6] + "\n", 1, id="triangle"),
        pytest.param(
            EXAMPLE + "\n".join(MORE_MACHINES) + "\n", 15, id="example-plus-more"
        ),
    ],
)
def test_main_v1(data, expected):
    assert main(data, version=1) == expected


@pytest.mark.parametrize(
    "data, expected",
    [
        # From the puzzle text: 10 + 12 + 11 = 33
        pytest.param(LINES[0] + "\n", 10, id="example-line-1"),
        pytest.param(LINES[1] + "\n", 12, id="example-line-2"),
        pytest.param(LINES[2] + "\n", 11, id="example-line-3"),
        pytest.param("\n".join(LINES[:2]) + "\n", 22, id="example-lines-1-2"),
        pytest.param(EXAMPLE, 33, id="example"),
        # Small hand-made machines
        pytest.param("[#.] (0) (1) {1,1}\n", 2, id="one-each"),
        pytest.param("[##] (0) (1) {2,3}\n", 5, id="repeat-presses"),
        pytest.param("[###] (0) (1) (2) {1,1,1}\n", 3, id="three-counters"),
        pytest.param("[##] (0,1) (0) {3,3}\n", 3, id="one-button-does-all"),
        pytest.param("[##] (0,1) (0) {5,3}\n", 5, id="mix-of-buttons"),
        pytest.param(
            "[#.] (0) (1) {1,1}\n[##] (0) (1) {2,3}\n", 7, id="hand-made-summed"
        ),
        pytest.param(MORE_MACHINES[0] + "\n", 3, id="chain"),
        pytest.param(MORE_MACHINES[1] + "\n", 3, id="ring"),
        pytest.param(MORE_MACHINES[2] + "\n", 5, id="wide-button"),
        pytest.param(MORE_MACHINES[3] + "\n", 7, id="five-lights"),
        pytest.param(MORE_MACHINES[4] + "\n", 6, id="overlapping-buttons"),
        pytest.param(MORE_MACHINES[5] + "\n", 7, id="single-light"),
        pytest.param(MORE_MACHINES[6] + "\n", 3, id="triangle"),
        pytest.param(
            EXAMPLE + "\n".join(MORE_MACHINES) + "\n", 67, id="example-plus-more"
        ),
    ],
)
def test_main_v2(data, expected):
    assert main(data, version=2) == expected
