import re
import sys
from pathlib import Path

import numpy as np


def hot_encode(s: str, length: int):

    # Extract the text inside each (...) group
    groups = re.findall(r"\((.*?)\)", s)

    # Initialize a zero matrix of shape (num_groups, length)
    res = np.zeros((len(groups), length), dtype=int)

    # Set the specified indices to 1 for each row
    for i, g in enumerate(groups):
        if g.strip():
            indices = [int(x) for x in g.split(",")]
            res[i, indices] = 1

    return res


def parse_line(row: str):
    first = row.index("]") + 1
    last = row.index("{")

    operator = np.array([0 if c == "." else 1 for c in row[1 : first - 1]])
    op_len = len(operator)

    buttons = hot_encode(row[first:last], op_len)
    voltage = np.array(row[last + 1 : -1].split(",")).astype(int)
    return operator, buttons, voltage


def parse_data(data: str):
    return list(map(parse_line, data.splitlines()))


def press_buttons(state_matrix: np.ndarray, buttons: np.ndarray) -> np.ndarray:
    # 1. Check that both inputs are 2D and have the exact same number of columns
    if state_matrix.ndim != 2 or buttons.ndim != 2:
        raise ValueError("Both inputs must be 2D matrices.")
    if state_matrix.shape[1] != buttons.shape[1]:
        raise ValueError(
            f"Column mismatch: state_matrix has {state_matrix.shape[1]} columns, "
            f"but one_hot_matrix has {buttons.shape[1]} columns."
        )

    # 2. Broadcast (N, 1, C) ^ (1, M, C) -> (N, M, C), then flatten to (N * M, C)
    num_cols = state_matrix.shape[1]
    toggled = (state_matrix[:, None, :] ^ buttons[None, :, :]).reshape(-1, num_cols)
    return np.unique(toggled, axis=0)


def process_line(parsed) -> int:
    operator, buttons, _ = parsed
    presses = 1
    results = buttons  # .copy()

    if (buttons == operator).all(axis=1).any():
        return presses

    while True:
        results = press_buttons(results, buttons)
        presses += 1
        if (results == operator).all(axis=1).any():
            break

    return presses


def press_buttons_2(state_matrix: np.ndarray, buttons: np.ndarray) -> np.ndarray:
    # 1. Check that both inputs are 2D and have the exact same number of columns
    if state_matrix.ndim != 2 or buttons.ndim != 2:
        raise ValueError("Both inputs must be 2D matrices.")
    if state_matrix.shape[1] != buttons.shape[1]:
        raise ValueError(
            f"Column mismatch: state_matrix has {state_matrix.shape[1]} columns, "
            f"but one_hot_matrix has {buttons.shape[1]} columns."
        )

    # 2. Broadcast (N, 1, C) ^ (1, M, C) -> (N, M, C), then flatten to (N * M, C)
    num_cols = state_matrix.shape[1]
    toggled = (state_matrix[:, None, :] + buttons[None, :, :]).reshape(-1, num_cols)
    return np.unique(toggled, axis=0)


def is_equal(grid, buttons, solution):
    return (grid @ buttons == solution).all(axis=-1).any()


def process_line_2(parsed) -> int:
    ### idea keep track of [0,0,0,0] for each voltage and the iterate
    _, buttons, solution = parsed

    eye = np.eye(len(buttons), dtype=int)

    level = eye  # level 1
    presses = 1
    while True:
        if is_equal(level, buttons, solution):
            break
        level = press_buttons_2(level, eye)
        presses += 1

    return presses


def _solve_version1(parsed) -> int:
    return sum([process_line(p) for p in parsed])


def solve_version2(parsed) -> int:
    return sum([process_line_2(p) for p in parsed])


def main(data: str, version=1):
    parsed = parse_data(data)

    if version == 1:
        return _solve_version1(parsed)
    return solve_version2(parsed)


def run():
    version = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    print(main(Path(__file__).with_name("input.txt").read_text(), version=version))


if __name__ == "__main__":
    run()
