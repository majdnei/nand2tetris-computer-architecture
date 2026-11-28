# Project 07: Virtual Machine Translator — Stack & Memory Arithmetic (Python)

A virtual machine translator in Python that compiles Hack VM commands (`.vm`) into low-level Hack assembly instructions (`.asm`), focusing on stack operations, arithmetic/logical commands, and virtual memory segments.

## Project Structure
* **`Main.py`**: Entry point handling input `.vm` file selection, parsing loop, code generation, and output `.asm` file writing.
* **`Parser.py`**: Reads `.vm` source lines, strips comments and whitespace, and parses command types and arguments.
* **`CodeWriter.py`**: Emits Hack assembly code for arithmetic/logical operations (`add`, `sub`, `neg`, `eq`, `gt`, `lt`, `and`, `or`, `not`) and `push`/`pop` across segments (`local`, `argument`, `this`, `that`, `constant`, `static`, `pointer`, `temp`).
* **`Makefile`**: Build/automation rules for running or packaging the VM translator.