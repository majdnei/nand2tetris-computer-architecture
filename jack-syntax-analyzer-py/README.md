# Project 10: Jack Syntax Analyzer (Python)

A syntax analyzer implemented in Python for the object-based Jack programming language, tokenizing source files (`.jack`) and compiling parse trees into structured XML output (`.xml`).

## Project Structure
* **`JackTokenizer.py`**: Lexically scans `.jack` source files and classifies tokens into keywords, symbols, integer constants, string constants, and identifiers.
* **`JackAnalyzer.py`**: Entry point handling single `.jack` files and directories of `.jack` files, invoking `JackTokenizer` and `CompilationEngine` to emit output `.xml` files.
* **`CompilationEngine.py`**: Recursive-descent parser generating structured XML representations for Jack grammar constructs (`class`, `classVarDec`, `subroutineDec`, `parameterList`, `subroutineBody`, `varDec`, statements, and `expression`s).
* **`Makefile`**: Build/automation rules for running or packaging the syntax analyzer.