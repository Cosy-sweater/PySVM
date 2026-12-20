import assembler
import sys

args = sys.argv[1:]
if len(args) < 2:
    print("Not enough arguments ['input_file', 'output_file', *-t]")
    exit()
elif len(args) > 3:
    print("Too many arguments ['input_file', 'output_file', *-t]")
    exit()

input_file, output_file = args[0], args[1]
test = False
if len(args) == 3 and args[2] == '-t':
    test = True

error = assembler.run(input_file, output_file, test=test)
if error:
    print(error)
