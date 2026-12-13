import pytest

from day8.solution import main

EXAMPLE = """\
162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689
"""


# Example answer is after the ten shortest connections.
@pytest.mark.parametrize("data, expected", [pytest.param(EXAMPLE, 40, id="example")])
def test_main(data, expected):
    assert main(data, version=1, to_connect=10) == expected


@pytest.mark.parametrize("data, expected", [pytest.param(EXAMPLE, 25272, id="example")])
def test_main_v2(data, expected):
    assert main(data, version=2) == expected
