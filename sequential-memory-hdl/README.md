# Project 03: Sequential Logic, Registers & RAM Hierarchy (HDL)

Hardware Description Language (HDL) implementations of stateful sequential circuits, flip-flop-backed registers, a program counter, and hierarchical RAM banks.

## Project Structure
* **`a/`**
  * `Bit.hdl`: 1-bit register unit with load control.
  * `Register.hdl`: 16-bit register built from 1-bit `Bit` units.
  * `RAM8.hdl`: 8-word 16-bit memory bank addressed via 3-bit selector.
  * `RAM64.hdl`: 64-word 16-bit memory bank built hierarchically from `RAM8` units.
  * `PC.hdl`: 16-bit Program Counter supporting `reset`, `load`, and `inc` control signals.
* **`b/`**
  * `RAM512.hdl`: 512-word 16-bit memory bank built from `RAM64` units.
  * `RAM4K.hdl`: 4,096-word 16-bit memory bank built from `RAM512` units.
  * `RAM16K.hdl`: 16,384-word 16-bit memory bank built from `RAM4K` units.