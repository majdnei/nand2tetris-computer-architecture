# Project 08: Virtual Machine Translator — Control Flow & Subroutines (Python)

Full-featured Hack virtual machine translator in Python extending stack and memory segment translation with branching (`label`, `goto`, `if-goto`), function calls and returns (`function`, `call`, `return`), and multi-file directory translation.

## Project Structure
* **`Main.py`**: CLI entry point supporting single `.vm` files and directories of `.vm` files, managing `CodeWriter` initialization and output `.asm` generation.
* **`Parser.py`**: Parses VM instructions, comments, whitespace, command categories, and arguments (`arg1`, `arg2`).
* **`CodeWriter.py`**: Generates Hack assembly for arithmetic/stack operations, program flow (`label`, `goto`, `if-goto`), bootstrap initialization (`SP=256`, `call Sys.init 0`), and subroutine call frames (`call`, `function`, `return`).
* **`Makefile`**: Build/automation rules for running or packaging the full VM translator.