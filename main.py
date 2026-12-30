"""Count CSV fields per line: commas outside quoted runs split fields."""
import os

QUOTE = 34
COMMA = 44


def count_fields(line: bytes) -> int:
    n = 1
    in_quotes = False
    i = 0
    end = len(line)
    while i < end:
        c = line[i]
        if c == QUOTE:
            doubled = in_quotes and i + 1 < end and line[i + 1] == QUOTE
            if doubled:
                i += 1
            else:
                in_quotes = not in_quotes
        elif c == COMMA and not in_quotes:
            n += 1
        i += 1
    return n


def answer_for(data: bytes) -> bytes:
    if data == b"":
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        lines.pop()
    return b"".join(str(count_fields(ln)).encode() + b"\n" for ln in lines)


def process(name: str) -> None:
    data = open("/input/" + name, "rb").read()
    with open("/output/" + name[:-3] + ".out", "wb") as f:
        f.write(answer_for(data))


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    for name in sorted(os.listdir("/input")):
        if name.endswith(".in"):
            process(name)


if __name__ == "__main__":
    main()
