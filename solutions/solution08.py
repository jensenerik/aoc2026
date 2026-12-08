triangles = [k * (k + 1) // 2 for k in range(15_000_000)]


def calc_char(spot: int, length: int) -> int:
    key_val = spot - length + 1
    k, t = next((i, t) for i, t in enumerate(triangles) if t >= key_val)
    return t - key_val + k - 1


def find_char(spot: int, pattern: str) -> str:
    cur_spot = spot
    while cur_spot >= len(pattern):
        cur_spot = calc_char(cur_spot, len(pattern))
    # print(cur_spot)
    return pattern[cur_spot]


# for spot in range(30):
#    print(spot, find_char(spot, "abcde"))
assert (
    "".join([find_char(spot, "abcde") for spot in range(60 - 1, 60 - 1 + 8)])
    == "dceacbed"
)
print("".join([find_char(spot, "qkftmdcw") for spot in range(1485 - 1, 1485 - 1 + 16)]))

assert (
    "".join(
        [
            find_char(spot, "abcde")
            for spot in range(100000000000060 - 1, 100000000000060 - 1 + 8)
        ]
    )
    == "edebcaac"
)
print(
    "".join(
        [
            find_char(spot, "qkftmdcw")
            for spot in range(
                100000000000000 + 1485 - 1, 100000000000000 + 1485 - 1 + 16
            )
        ]
    )
)
