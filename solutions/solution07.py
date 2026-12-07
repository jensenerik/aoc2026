from typing import TypeAlias

from examples.example07 import EXAMPLE

from . import read_input

CONSTANT_X = "CONSTANT_X"
CONSTANT_Y = "CONSTANT_Y"

SparseInstrMatrix: TypeAlias = dict[str, dict[str, int]]


def parse_instruction(loc_description: str) -> SparseInstrMatrix:
    split_instr = loc_description.split()
    base = split_instr[0]
    if "is at" in loc_description:
        coords = split_instr[3].split(",")
        return {base: {base: 1, CONSTANT_X: int(coords[0]), CONSTANT_Y: int(coords[1])}}
    if "is between" in loc_description:
        return {base: {base: 2, split_instr[3]: -1, split_instr[5]: -1}}
    else:
        coords = split_instr[2].split(",")
        return {
            base: {
                base: 1,
                split_instr[4]: -1,
                CONSTANT_X: int(coords[0]),
                CONSTANT_Y: int(coords[1]),
            },
        }


def parse_row(loc_description: str) -> dict[str, int]:
    split_instr = loc_description.split()
    base = split_instr[0]
    if "is at" in loc_description:
        coords = split_instr[3].split(",")
        return {base: 1, CONSTANT_X: int(coords[0]), CONSTANT_Y: int(coords[1])}
    if "is between" in loc_description:
        return {base: 2, split_instr[3]: -1, split_instr[5]: -1}
    else:
        coords = split_instr[2].split(",")
        return {
            base: 1,
            split_instr[4]: -1,
            CONSTANT_X: int(coords[0]),
            CONSTANT_Y: int(coords[1]),
        }


def build_sparse_matrix(instruction_set: str) -> SparseInstrMatrix:
    sparse_matrix: SparseInstrMatrix = {}
    for instr in instruction_set.splitlines():
        sparse_matrix.update(parse_instruction(instr))
    return sparse_matrix


def build_loose_sparse_matrix(instruction_set: str) -> list[dict[str, int]]:
    sparse_matrix: list[dict[str, int]] = []
    for instr in instruction_set.splitlines():
        sparse_matrix.append(parse_row(instr))
    return sparse_matrix


def row_reduce(
    matrix: SparseInstrMatrix, key_val: str, pivot: str
) -> SparseInstrMatrix:
    key_row = matrix[key_val]
    pivot_row = matrix[pivot]
    key_mult = pivot_row[pivot]
    pivot_mult = -key_row[pivot]
    all_keys = set(key_row.keys()).union(pivot_row.keys())
    new_entry = {
        k: key_mult * key_row.get(k, 0) + pivot_mult * pivot_row.get(k, 0)
        for k in all_keys
    }
    cleaned_entry = {k: v for k, v in new_entry.items() if v != 0}
    return matrix | {key_val: cleaned_entry}


def row_reduce_loose(
    matrix: list[dict[str, int]], key_val: str, pivot: str
) -> list[dict[str, int]]:
    key_row = next(row for row in matrix if key_val in row)
    pivot_rows = [row for row in matrix if pivot in row and row != key_row]
    pivot_row = pivot_rows[0]
    new_matrix = [row for row in matrix if row != key_row and row not in pivot_rows]
    key_mult = pivot_row[pivot]
    pivot_mult = -key_row[pivot]
    all_keys = set(key_row.keys()).union(pivot_row.keys())
    new_entry = {
        k: key_mult * key_row.get(k, 0) + pivot_mult * pivot_row.get(k, 0)
        for k in all_keys
    }
    cleaned_entry = {k: v for k, v in new_entry.items() if v != 0}
    new_pivots = [
        {
            k: key_mult * row.get(k, 0) - row[pivot] * pivot_row.get(k, 0)
            for k in set(row.keys()).union(pivot_row.keys())
        }
        for row in pivot_rows[1:]
    ]
    cleaned_pivots = [
        {k: v for k, v in new_pivot.items() if v != 0} for new_pivot in new_pivots
    ]
    return [cleaned_entry] + new_matrix + cleaned_pivots


def reduce_key_row(matrix: SparseInstrMatrix, key_val: str) -> dict[str, int]:
    matrix_copy = matrix
    required_keys = {key_val, CONSTANT_X, CONSTANT_Y}
    while not required_keys.issuperset(matrix_copy[key_val].keys()):
        matrix_copy = row_reduce(
            matrix_copy,
            key_val,
            set(matrix_copy[key_val].keys()).difference(required_keys).pop(),
        )
    return matrix_copy[key_val]


def reduce_key_row_loose(matrix: list[dict[str, int]], key_val: str) -> dict[str, int]:
    matrix_copy = matrix
    required_keys = {key_val, CONSTANT_X, CONSTANT_Y}
    all_key_rows = [row for row in matrix_copy if key_val in row]
    while True:
        if (
            len([row for row in all_key_rows if required_keys.issuperset(row.keys())])
            > 0
        ):
            return next(
                row for row in all_key_rows if required_keys.issuperset(row.keys())
            )
        first_key_row = all_key_rows[0]
        pivot_val = set(first_key_row.keys()).difference(required_keys).pop()
        matrix_copy = row_reduce_loose(matrix_copy, key_val, pivot_val)
        all_key_rows = [row for row in matrix_copy if key_val in row]


def simplify_answer(key_row: dict[str, int], key_val: str) -> tuple[int, int]:
    return (
        key_row.get(CONSTANT_X, 0) // key_row.get(key_val, 1),
        key_row.get(CONSTANT_Y, 0) // key_row.get(key_val, 1),
    )


# print(transpose_matrix(build_sparse_matrix(EXAMPLE)))
assert simplify_answer(
    reduce_key_row(build_sparse_matrix(EXAMPLE), "SHOVEL"), "SHOVEL"
) == (10185, 13797)
print(
    simplify_answer(
        reduce_key_row(build_sparse_matrix(read_input("07")), "SHOVEL"), "SHOVEL"
    )
)

print(
    simplify_answer(
        reduce_key_row_loose(build_loose_sparse_matrix(read_input("07")), "X"),
        "X",
    )
)
