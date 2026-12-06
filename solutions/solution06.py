from examples.example06 import EXAMPLE, EXAMPLE_KNOWN_COORDS

from . import read_input


def create_tuples(instructions: str) -> dict[int, set[int]]:
    pairs: dict[int, set[int]] = {}
    for row in instructions.splitlines():
        left, right = row.split("-")
        for item in right.split(","):
            pairs[int(left)] = {int(item)}.union(pairs.get(int(left), set()))
            pairs[int(item)] = {int(left)}.union(pairs.get(int(item), set()))
    return pairs


def flood_from_corners(connections: dict[int, set[int]]) -> int:
    currently_touched = {node for node in connections if len(connections[node]) == 2}
    never_touched = {node for node in connections if len(connections[node]) > 2}
    while len(never_touched) > 1:
        being_touched = {
            node
            for curr in currently_touched
            for node in connections[curr]
            if node in never_touched
        }
        never_touched.difference_update(being_touched)
        currently_touched = being_touched
    return never_touched.pop()


def coord_flood(connections: dict[int, set[int]]) -> dict[int, tuple[int, int]]:
    test_corner = next(node for node in connections if len(connections[node]) == 2)
    test_coords = {test_corner: (0, 0)}
    never_touched = set(connections.keys()).difference({test_corner})
    currently_touched = connections[test_corner]
    for i, item in enumerate(currently_touched):
        test_coords[item] = (i, 1 - i)  # pick direction arbitrarily
        never_touched.remove(item)
    while len(never_touched) > 0:
        being_touched = {
            node
            for curr in currently_touched
            for node in connections[curr]
            if node in never_touched
        }
        for item in being_touched:
            prev_coords = [
                test_coords[last_val]
                for last_val in connections[item].intersection(currently_touched)
            ]
            if len(prev_coords) == 1:
                prev_coord = prev_coords[0]
                test_coords[item] = (
                    0 if prev_coord[0] == 0 else prev_coord[0] + 1,
                    0 if prev_coord[1] == 0 else prev_coord[1] + 1,
                )
            else:
                test_coords[item] = (
                    max(prev_coord[0] for prev_coord in prev_coords),
                    max(prev_coord[1] for prev_coord in prev_coords),
                )
        never_touched.difference_update(being_touched)
        currently_touched = being_touched
    return test_coords


def flip_coords(coords: dict[int, tuple[int, int]]) -> list[dict[int, tuple[int, int]]]:
    flipped = []
    for m in [(1, 1), (-1, 1), (-1, -1), (1, -1)]:
        for i in [0, 1]:
            flipped.append(
                {
                    item: (m[0] * val[i], m[1] * val[1 - i])
                    for item, val in coords.items()
                }
            )
    return flipped


def check_arrangement(
    coords: dict[int, tuple[int, int]], known_vals=dict[int, tuple[int, int]]
) -> tuple[int, int] | None:
    offsets: set[tuple[int, int]] = set()
    for item, coord in known_vals.items():
        offsets.add((coord[0] - coords[item][0], coord[1] - coords[item][1]))
    if len(offsets) == 1:
        return offsets.pop()
    return None


def search_for_val(
    flipped_coords: list[dict[int, tuple[int, int]]],
    known_vals: dict[int, tuple[int, int]],
    search_val: int,
) -> tuple[int, int] | None:
    for coord_sys in flipped_coords:
        offset = check_arrangement(coord_sys, known_vals)
        if offset is not None:
            search_coords = coord_sys[search_val]
            return (search_coords[0] + offset[0], search_coords[1] + offset[1])
    return None


assert len(create_tuples(EXAMPLE)) == 9
assert sum(len(val) for val in create_tuples(EXAMPLE).values()) == 24
assert flood_from_corners(create_tuples(EXAMPLE)) == 6
print(flood_from_corners(create_tuples(read_input("06"))))


assert search_for_val(
    flip_coords(coord_flood(create_tuples(EXAMPLE))), EXAMPLE_KNOWN_COORDS, 7
) == (12, 22)

INPUT_KNOWN_COORDS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
print(
    search_for_val(
        flip_coords(coord_flood(create_tuples(read_input("06")))),
        INPUT_KNOWN_COORDS,
        2026,
    )
)
