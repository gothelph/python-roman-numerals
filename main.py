"""Перевести число между арабской и римской записью."""

import argparse

VALUES = (
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
)


def to_roman(number: int) -> str:
    parts = []
    for value, symbol in VALUES:
        count, number = divmod(number, value)
        parts.append(symbol * count)
    return "".join(parts)


def from_roman(text: str) -> int:
    text = text.upper()
    if not 1 <= len(text) <= 15:
        raise ValueError("Введите римское число от I до MMMCMXCIX.")
    position = 0
    total = 0
    for value, symbol in VALUES:
        while text.startswith(symbol, position):
            total += value
            position += len(symbol)
    if not 1 <= total <= 3999 or to_roman(total) != text:
        raise ValueError("Введите римское число от I до MMMCMXCIX.")
    return total


def main() -> None:
    parser = argparse.ArgumentParser(description="Конвертер римских чисел")
    commands = parser.add_subparsers(dest="direction", required=True)
    roman = commands.add_parser("to-roman", help="перевести в римскую запись")
    roman.add_argument("number", type=int, metavar="ЧИСЛО")
    arabic = commands.add_parser("to-arabic", help="перевести в арабскую запись")
    arabic.add_argument("text", metavar="ЧИСЛО")
    args = parser.parse_args()

    if args.direction == "to-roman":
        if not 1 <= args.number <= 3999:
            parser.error("Введите число от 1 до 3999.")
        print(to_roman(args.number))
    else:
        try:
            print(from_roman(args.text))
        except ValueError as exc:
            parser.error(str(exc))


if __name__ == "__main__":
    main()
