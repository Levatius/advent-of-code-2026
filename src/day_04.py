from itertools import batched


def parse(lines: list[str]) -> list[str]:
    return lines


def is_instruction_valid(barcode: str, instruction_length: int, wildcard_colour: str = "?") -> bool:
    instruction = list(barcode[:instruction_length])

    # Check the instruction against each part of the barcode
    # The instruction's wildcard colours are updated when the barcode forces it to
    for subcode in batched(barcode, n=instruction_length):
        for i, colour in enumerate(subcode):
            # Wildcard colours in the barcode do not matter, skip
            if colour == wildcard_colour:
                continue

            if instruction[i] == wildcard_colour:
                instruction[i] = colour
            elif instruction[i] != colour:
                return False

    return True


def calculate_cost(barcode: str) -> int:
    for instruction_length in range(1, len(barcode)):
        if is_instruction_valid(barcode, instruction_length):
            return instruction_length

    return len(barcode)


def part_1(barcodes: list[str]) -> int:
    return sum(map(calculate_cost, barcodes))


def part_2(barcodes: list[str]) -> int:
    return calculate_cost("".join(barcodes))
