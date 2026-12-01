from math import prod

from examples.example01 import EXAMPLE

from . import read_input


def count_items(seq: str) -> dict[int, int]:
    id_list = [int(item) for item in seq.splitlines()]
    return {val: id_list.count(val) for val in id_list}


def most_common_ids(id_count: dict[int, int], top_k: int) -> list[tuple[int, int]]:
    return sorted(id_count.items(), key=lambda x: x[1], reverse=True)[
        min(0, top_k) : top_k if top_k > 0 else None
    ]


def score_ids(top_ids: list[tuple[int, int]]) -> int:
    return prod([id[0] for id in top_ids])


assert score_ids(most_common_ids(count_items(EXAMPLE), 3)) == 186276
assert score_ids(most_common_ids(count_items(EXAMPLE), -3)) == 193050

print(score_ids(most_common_ids(count_items(read_input("01")), 3)))
print(score_ids(most_common_ids(count_items(read_input("01")), -3)))
