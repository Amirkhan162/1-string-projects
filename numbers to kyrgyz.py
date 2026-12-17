import sys

UNITS = {
    0: "нөл",
    1: "бир",
    2: "эки",
    3: "үч",
    4: "төрт",
    5: "беш",
    6: "алты",
    7: "жети",
    8: "сегиз",
    9: "тогуз",
}

TENS = {
    1: "он",
    2: "жыйырма",
    3: "отуз",
    4: "кырк",
    5: "элүү",
    6: "алтымыш",
    7: "жетимиш",
    8: "сексен",
    9: "токсон",
}


def validate_range(value: int) -> int:
    if not 0 <= value <= 1_000_000:
        raise ValueError("Число должно быть в диапазоне от 0 до 1000000")
    return value


def parse_number(raw: str) -> int:
    value = int(raw.strip())
    return validate_range(value)


def convert_unit(n: int) -> str:
    return UNITS[n]


def convert_tens(n: int) -> str:
    ten = n // 10
    unit = n % 10
    parts = []
    if ten > 0:
        parts.append(TENS[ten])
    if unit > 0:
        parts.append(UNITS[unit])
    return " ".join(parts)


def convert_hundreds(n: int) -> str:
    hundred = n // 100
    rem = n % 100
    parts = []
    if hundred > 0:
        if hundred == 1:
            parts.append("жүз")
        else:
            parts.append(f"{UNITS[hundred]} жүз")
    if rem > 0:
        parts.append(convert_tens(rem))
    return " ".join(parts)


def convert_thousands(n: int) -> str:
    thousands = n // 1000
    rem = n % 1000
    parts = []
    if thousands > 0:
        if thousands == 1:
            parts.append("бир миң")
        else:
            parts.append(f"{convert_hundreds(thousands)} миң")
    if rem > 0:
        parts.append(convert_hundreds(rem))
    return " ".join(parts)


def number_to_kyrgyz(n: int) -> str:
    validate_range(n)
    if n == 0:
        return UNITS[0]
    if n == 1_000_000:
        return "бир миллион"
    return convert_thousands(n)


def read_input_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def write_output_file(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def run_cli(args: list[str]) -> None:
    if len(args) == 2:
        raw = read_input_file(args[0])
        num = parse_number(raw)
        result = number_to_kyrgyz(num)
        write_output_file(args[1], result)
    else:
        raw = input("Введите число (0..1000000): ")
        num = parse_number(raw)
        print(number_to_kyrgyz(num))


if __name__ == "__main__":
    run_cli(sys.argv[1:])