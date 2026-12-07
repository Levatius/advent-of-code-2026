from itertools import product


def parse(lines: list[str]) -> list[str]:
    return [button[1:-1] for button in lines[0].split(" ")]


def press_button(button: str, number: int) -> int:
    match button:
        case "bksp":
            number //= 10
        case "oct":
            number = int(f"{number:o}")
        case b if b.startswith("*"):
            number *= int(b[1])
        case b if b.startswith("/"):
            value = int(b[1])
            number //= value
        case b if b[1:-1] == "->":
            number = int(str(number).replace(b[0], b[-1]))
        case _:
            number = 10 * number + int(b)
    return number


def find_possible_numbers(buttons: list[str], max_presses: int | None = None, max_digits: int = 4) -> set[int]:
    numbers = {0}
    new_numbers = {0}
    total_presses = 0
    while new_numbers and (max_presses is None or total_presses < max_presses):
        new_numbers = {
            new_number
            for button, number in product(buttons, numbers)
            if (new_number := press_button(button, number)) < 10**max_digits
        } - numbers
        numbers |= new_numbers
        total_presses += 1
    return numbers


def part_1(buttons: list[str]) -> int:
    return sum(find_possible_numbers(buttons, max_presses=3))


def part_2(buttons: list[str]) -> int:
    return sum(find_possible_numbers(buttons))
