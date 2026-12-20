import assembler
import sys

two, three = 2, 3
args = sys.argv[1:]
if len(args) < two:
    print("Not enough arguments ['input_file', 'output_file', *-t]")
    exit()
elif len(args) > three:
    print("Too many arguments ['input_file', 'output_file', *-t]")
    exit()

input_file, output_file = args[0], args[1]
test = False
if len(args) == three and args[two] == '-t':
    test = True

error = assembler.run(input_file, output_file, test=test)
if error:
    print(error)
