from pathlib import Path

_commands = {
    "LOAD": [15, 1],
    "READ": [2, 0],
    "WRITE": [5, 1],
    "DIV": [1, 1]
}
_sizes = {
    15: (5, 31),
    2: (1, 0),
    5: (4, 23),
    1: (4, 23),
}
COMMAND, ARGS = 0, 1


def run(input_file, output_file, test) -> None:
    res = _compile(input_file)
    if isinstance(res, str):
        print(res)
        return

    error = _pack(res, output_file, test)
    if error:
        print(error)
        return


def _compile(input_file) -> str | list[dict]:
    with open(input_file, "r") as f:
        lines = f.readlines()

    res = []

    for ind, line in enumerate(lines):
        if not line.strip():
            continue
        line = line.strip().split()
        if not (t := _commands.get(line[COMMAND])):
            return f"Unknown command '{line[COMMAND]}' at line {ind + 1}"
        elif len(line) - 1 != t[ARGS]:
            return (f"Wrong amount of arguments "
                    f"{len(line) - 1}/{t[ARGS]} at line {ind + 1}")

        r = {"A": t[COMMAND]}
        if t[ARGS]:
            r["B"] = int(line[1])
        res.append(r)

    return res


def _pack(program, output_file, test):
    res = []

    for ind, inst in enumerate(program):
        A, B = inst.get("A"), inst.get("B")
        size, max_bits = _sizes[A]

        if B is not None:
            if B < 0 or B.bit_length() > max_bits:
                return f"Instruction operand too big at instruction {ind + 1}"

            mv = 4
            packed = (B << mv) | A
        else:
            packed = A

        bits, byte = 8, 0xFF
        prog_bytes = bytes((packed >> (i * bits)) & byte for i in range(size))
        res.append(prog_bytes)

        if test:
            print([prog_bytes[i:i + 1].hex() for i in
                   range(0, len(prog_bytes), 1)])

    Path(output_file).parent.mkdir(parents=True, exist_ok=True)
    with open(output_file, "wb") as f:
        for i in res:
            f.write(i)
    return None
