from examples.example04 import EX_INSTR_COUNTS, EXAMPLE

from . import read_input


def test_length(barcode: str, instr_cnt: int) -> bool:
    for mod in range(instr_cnt):
        colors_present = {
            color for i, color in enumerate(barcode) if i % instr_cnt == mod
        }
        if len(colors_present.difference({"?"})) > 1:
            return False
    return True


def find_smallest_length(barcode: str) -> int:
    for pattern_length in range(1, len(barcode) + 1):
        if test_length(barcode, pattern_length):
            return pattern_length
    return 0


for i, row in enumerate(EXAMPLE.splitlines()):
    assert find_smallest_length(row) == EX_INSTR_COUNTS[i]

answers_part_1 = [find_smallest_length(row) for row in read_input("04").splitlines()]
print(sum(answers_part_1))

print(find_smallest_length(read_input("04").replace("\n", "")))
