import argparse
import assembler
import interpreter


def parse_range(value: str) -> tuple[int, int]:
    try:
        start_str, end_str = value.split(":")
        start, end = int(start_str), int(end_str)
    except ValueError:
        raise ValueError("Range must be in 'start:end' format, e.g. 0:20")

    if start < 0 or end < start:
        raise ValueError("Invalid range: require 0 <= start <= end")
    return start, end


def main() -> None:
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="mode", required=True)

    asm_parser = subparsers.add_parser("assemble")
    asm_parser.add_argument("input_file")
    asm_parser.add_argument("output_file")
    asm_parser.add_argument("-t", "--test", action="store_true")

    int_parser = subparsers.add_parser("interpret")
    int_parser.add_argument("binary_file")
    int_parser.add_argument("dump_file")
    int_parser.add_argument("memory_range", type=parse_range)

    args = parser.parse_args()

    if args.mode == "assemble":
        assembler.run(args.input_file, args.output_file, test=args.test)
    elif args.mode == "interpret":
        interpreter.run(args.binary_file, args.dump_file, args.memory_range)


if __name__ == "__main__":
    main()
