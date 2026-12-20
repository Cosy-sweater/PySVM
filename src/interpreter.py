import xml.etree.ElementTree as et
from pathlib import Path

_COMMANDS = {
    15: (5, 31),
    2: (1, 0),
    5: (4, 23),
    1: (4, 23),
}
LOAD, READ, WRITE, DIV = 15, 2, 5, 1


class Interpreter:
    def __init__(self, program_path):
        with open(program_path, "rb") as f:
            self.program = f.read()

        self.register = None
        self.memory = {}

    def _decode(self, pc: int) -> tuple[dict, int]:
        cmd = 0x0F
        command = self.program[pc] & cmd
        if command not in _COMMANDS:
            raise ValueError(f"Unknown code {command} at byte {pc}")

        size, b_bits = _COMMANDS[command]
        if pc + size > len(self.program):
            raise ValueError(f"Unexpected end of program at byte {pc}")

        raw = int.from_bytes(self.program[pc:pc + size], byteorder="little")
        inst = {"A": command}
        if b_bits > 0:
            mask = (1 << b_bits) - 1
            mv = 4
            inst["B"] = (raw >> mv) & mask

        return inst, pc + size

    def _execute(self, inst: dict) -> None:
        a = inst["A"]

        if a == LOAD:
            self.register = inst["B"]

        elif a == READ:
            if self.register is None:
                raise RuntimeError("READ called with empty accumulator")
            self.register = self.memory.get(self.register, 0)

        elif a == WRITE:
            if self.register is None:
                raise RuntimeError("WRITE called with empty accumulator")
            self.memory[inst["B"]] = self.register

        elif a == DIV:
            if self.register is None:
                raise RuntimeError("DIV called with empty accumulator")
            divisor = self.memory.get(inst["B"], 0)
            if divisor == 0:
                raise ZeroDivisionError(
                    f"Division by zero (address {inst['B']})")
            self.register //= divisor

    def run(self):
        pc = 0
        while pc < len(self.program):
            inst, pc = self._decode(pc)
            self._execute(inst)

    def dump(self, dump_file, memory_range):
        start, end = memory_range
        root = et.Element("memory")

        for addr in range(start, end + 1):
            cell = et.SubElement(root, "cell", address=str(addr))
            cell.text = str(self.memory.get(addr, 0))

        et.indent(root, space="    ")
        Path(dump_file).parent.mkdir(parents=True, exist_ok=True)
        tree = et.ElementTree(root)
        tree.write(dump_file, encoding="utf-8", xml_declaration=True)


def run(input_file, dump_file, memory_range):
    interpreter = Interpreter(input_file)

    interpreter.run()
    interpreter.dump(dump_file, memory_range)
