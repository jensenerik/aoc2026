from examples.example03 import (
    FIVE_ROT_SQUARE,
    FIVE_SQUARE,
    ONE_NINETY_SIX_ROT_SQUARE,
    ONE_ROT_SQUARE,
    ONE_SQUARE,
    SIX_ROT_SQUARE,
    THIRTY_SQUARE,
    TWO_SQUARE,
)

from . import read_input


def parse_map(tree_map: str) -> set[tuple[int, int]]:
    trees: set[tuple[int, int]] = set()
    for row_num, row in enumerate(tree_map.splitlines()):
        for col_num, char in enumerate(row):
            if char == "#":
                trees.add((row_num, col_num))
    return trees


def count_squares(tree_map: set[tuple[int, int]]) -> int:
    square_count = 0
    for tree in tree_map:
        for opp_corner in [
            opp for opp in tree_map if opp[0] - tree[0] == opp[1] - tree[1] > 0
        ]:
            other_corners = {(tree[0], opp_corner[1]), (opp_corner[0], tree[1])}
            if other_corners.issubset(tree_map):
                square_count += 1
    return square_count


def rotate_vector(v_x: int, v_y: int) -> tuple[int, int]:
    return (-v_y, v_x)


def count_rot_squares(tree_map: set[tuple[int, int]]) -> int:
    square_count = 0
    for tree in tree_map:
        for opp_corner in [opp for opp in tree_map if opp != tree]:
            x_diff = opp_corner[0] - tree[0]
            y_diff = opp_corner[1] - tree[1]
            diff_sum = x_diff + y_diff
            diff_diff = x_diff - y_diff
            if diff_sum % 2 == 0 and diff_diff % 2 == 0:
                oth_corners = {
                    (tree[0] + (diff_sum // 2), tree[1] - (diff_diff // 2)),
                    (tree[0] + (diff_diff // 2), tree[1] + (diff_sum // 2)),
                }
                if oth_corners.issubset(tree_map):
                    square_count += 1
    return square_count // 4


def parse_and_count(tree_map: str) -> int:
    return count_squares(parse_map(tree_map))


def parse_and_rot(tree_map: str) -> int:
    return count_rot_squares(parse_map(tree_map))


assert all(parse_and_count(tree_map) == 1 for tree_map in ONE_SQUARE)
assert all(parse_and_count(tree_map) == 2 for tree_map in TWO_SQUARE)
assert all(parse_and_count(tree_map) == 5 for tree_map in FIVE_SQUARE)
assert all(parse_and_count(tree_map) == 30 for tree_map in THIRTY_SQUARE)
print(parse_and_count(read_input("03")))

assert all(parse_and_rot(tree_map) == 1 for tree_map in ONE_ROT_SQUARE)
assert all(parse_and_rot(tree_map) == 6 for tree_map in SIX_ROT_SQUARE)
assert all(parse_and_rot(tree_map) == 5 for tree_map in FIVE_ROT_SQUARE)
assert all(parse_and_rot(tree_map) == 196 for tree_map in ONE_NINETY_SIX_ROT_SQUARE)
print(parse_and_rot(read_input("03")))
