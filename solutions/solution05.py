from itertools import chain

from examples.example05 import EXAMPLE

from . import read_input


def parse_buttons(buttons: str) -> list[str]:
    return [button[1:-1] for button in buttons.split()] + ["None"]


def run_button(cur_value: int, button: str) -> int:
    if button == "None":
        return cur_value
    if button == "oct":
        return oct_button(cur_value)
    if button == "bksp":
        return int_div_button(cur_value, 10)
    if button[0] == "/":
        return int_div_button(cur_value, int(button[1:]))
    if button[0] == "*":
        return mult_button(cur_value, int(button[1:]))
    if "->" in button:
        vals = button.split("->")
        return replace_button(cur_value, vals[0], vals[1])
    else:
        return append_button(cur_value, button)


def oct_button(cur_value: int) -> int:
    return int(oct(cur_value)[2:])


def int_div_button(cur_value: int, div: int) -> int:
    return cur_value // div


def mult_button(cur_value: int, mult: int) -> int:
    return cur_value * mult


def replace_button(cur_value: int, search: str, replace: str) -> int:
    return int(str(cur_value).replace(search, replace))


def append_button(cur_value: int, button: str) -> int:
    return cur_value * (10 ** len(button)) + int(button)


def run_button_list(cur_value: int, button_list: list[str]) -> list[int]:
    return [run_button(cur_value, button) for button in button_list]


def check_all_buttons(
    button_str: str, max_presses: int, limit: int | None = None
) -> int:
    buttons = parse_buttons(button_str)
    all_states = {0}
    for _ in range(max_presses):
        old_len = len(all_states)
        all_states = set(
            chain.from_iterable([run_button_list(val, buttons) for val in all_states])
        )
        if limit is not None:
            all_states.intersection_update(range(limit))
        if len(all_states) == old_len:
            return sum(all_states)
    return sum(all_states)


assert check_all_buttons(EXAMPLE, 3) == 4268
print(check_all_buttons(read_input("05"), 3))

assert check_all_buttons(EXAMPLE, 50, 10000) == 35332647
print(check_all_buttons(read_input("05"), 50, 10000))
