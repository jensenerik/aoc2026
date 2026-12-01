from math import prod

from . import read_input

EXAMPLE = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""


def count_items(seq: str) -> dict[int, int]:
    id_list = [int(item) for item in seq.splitlines()]
    return {val: id_list.count(val) for val in id_list}


def most_common_ids(id_count: dict[int, int], top_k: int) -> list[int]:
    return sorted(id_count.items(), key=lambda x: x[1], reverse=True)[
        min(0, top_k) : top_k if top_k > 0 else None
    ]


def score_ids(top_ids: list[tuple[int, int]]) -> int:
    return prod([id[0] for id in top_ids])


assert score_ids(most_common_ids(count_items(EXAMPLE), 3)) == 186276
assert score_ids(most_common_ids(count_items(EXAMPLE), -3)) == 193050

print(score_ids(most_common_ids(count_items(read_input("01")), 3)))
print(score_ids(most_common_ids(count_items(read_input("01")), -3)))
