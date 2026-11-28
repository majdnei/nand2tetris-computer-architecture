# Project 04: Low-Level Hack Assembly Programming

Assembly programs written for the 16-bit Hack computer architecture, using A-instructions, C-instructions, predefined symbols, labels, loops, and memory-mapped I/O.

## Project Structure
* **`mult/`**
  * `Mult.asm`: Multiplies the values stored in `RAM[0]` and `RAM[1]` and writes the product into `RAM[2]`.
* **`fill/`**
  * `Fill.asm`: Polls the keyboard (`KBD`) and fills or clears the memory-mapped screen (`SCREEN`) in a continuous loop depending on whether a key is pressed.
* **`swap/`**
  * `Swap.asm`: Swaps values in memory/registers on the Hack platform.