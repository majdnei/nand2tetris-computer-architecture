# Project 11: Jack Compiler — Code Generation (Python)

A full compiler implemented in Python for the Jack programming language that translates `.jack` source files into Hack Virtual Machine instructions (`.vm`) using lexical analysis, symbol scoping, recursive-descent parsing, and VM code emission.

## Project Structure
* **`JackTokenizer.py`**: Tokenizes `.jack` input files into keywords, symbols, identifiers, integer literals, and string constants.
* **`SymbolTable.py`**: Manages class-level (`static`, `field`) and subroutine-level (`arg`, `var`) symbol scopes, types, and running indices.
* **`VMWriter.py`**: Emits formatted VM commands for memory segment pushes/pops, arithmetic/logical operations, branching labels/jumps, and function calls/returns.
* **`CompilationEngine.py`**: Parses Jack syntax and generates corresponding VM instructions for classes, subroutines, variable declarations, control flow statements, expressions, arrays, and object method/constructor calls.
* **`JackCompiler.py`**: CLI entry point processing single `.jack` files or directories and writing output `.vm` files.
* **`Makefile`**: Build/automation rules for running or packaging the compiler.