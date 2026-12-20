import json

_commands = {
    "LOAD": [15, 1],
    "READ": [2, 0],
    "WRITE": [5, 1],
    "DIV": [1, 1]
}


def run(input_file, output_file, test) -> str | None:
    with open(input_file, "r") as f:
        lines = f.readlines()

    res = []

    for ind, line in enumerate(lines):
        if not line.strip():
            continue
        line = line.strip().split()
        if not (t := _commands.get(line[0])):
            return f"Unknown command '{line[0]}' at line {ind + 1}"
        elif len(line) - 1 != t[-1]:
            return (f"Wrong amount of arguments "
                    f"{len(line) - 1}/{t[-1]} at line {ind + 1}")

        r = {"A": t[0]}
        if t[-1]:
            r["B"] = int(line[1])
        res.append(r)

    if test:
        print(json.dumps(res, indent=4))

    return None
