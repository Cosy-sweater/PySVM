py src/main.py assemble input/vector.asm output/vector.bin
py src/main.py interpret output/vector.bin dumps/vector_dump.xml 0:10

py src/main.py assemble input/example1.asm output/example1.bin
py src/main.py interpret output/example1.bin dumps/example1_dump.xml 0:3

py src/main.py assemble input/example2.asm output/example2.bin
py src/main.py interpret output/example2.bin dumps/example2_dump.xml 0:8

py src/main.py assemble input/example3.asm output/example3.bin
py src/main.py interpret output/example3.bin dumps/example3_dump.xml 0:5