# Project 06: Hack Assembler (Python)

A two-pass assembler implemented in Python that translates symbolic Hack assembly programs (`.asm`) into 16-bit binary machine code (`.hack`).

## Project Structure
* **`Main.py`**: CLI entry point orchestrating symbol resolution, instruction parsing, binary encoding, and output generation.
* **`Parser.py`**: Reads and strips comments/whitespace from `.asm` files and classifies A-instructions, C-instructions, and labels.
* **`SymbolTable.py`**: Manages predefined symbols (`R0`–`R15`, `SP`, `LCL`, `ARG`, `THIS`, `THAT`, `SCREEN`, `KBD`), label addresses, and dynamically allocated variable addresses.
* **`Code.py`**: Translates mnemonic `dest`, `comp`, and `jump` fields into their corresponding binary bit patterns.
* **`Makefile`**: Build/automation rules for running or packaging the assembler.