from . import read_input

PATTERN = "roygbv"

COLOR_MOD = {val: i for i, val in enumerate(PATTERN)}


def run_colors(program: str) -> int:
    cur_mod = 0
    cur_div = 0
    for instruction in program:
        instr_val = COLOR_MOD[instruction]
        if cur_mod >= instr_val:
            cur_div += 1
        cur_mod = instr_val
    return cur_mod + 6 * cur_div


def count_colors(program: str) -> int:
    program_cnts = {val: program.count(val) for val in program}
    total_val = 6 * program_cnts["r"]
    offset = 0
    for color in PATTERN[:0:-1]:
        offset += 1
        if color in program_cnts:
            total_val += 6 * program_cnts[color] - offset
            offset = 0
    return total_val


assert run_colors("obbvb") == 16
assert run_colors("roygbv") == 11
assert run_colors("vbgyor") == 30
assert run_colors("vvvvvv") == 35
print(run_colors(read_input("02")))

assert count_colors("rybryb") == 32
assert count_colors("vrvbvg") == 33
assert count_colors("groovyyoyo") == 55
assert count_colors("roygbvroygbvroygbv") == 103
print(count_colors(read_input("02")))
