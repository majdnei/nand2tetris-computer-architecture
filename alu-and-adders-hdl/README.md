# Project 02: Boolean Arithmetic, Bit Shifters & ALU (HDL)

Hardware Description Language (HDL) implementations of binary adders, bit-shifting circuits, and the 16-bit Hack Arithmetic Logic Unit (ALU).

## Implemented Chips
* **Binary Adders:** `HalfAdder`, `FullAdder`, `Add16`, `Inc16`
* **Bit Shifters:** `ShiftLeft`, `ShiftRight`
* **Arithmetic Logic Unit:** `ALU` (computes arithmetic and bitwise operations controlled by 6 function bits `zx`, `nx`, `zy`, `ny`, `f`, `no`, producing a 16-bit output along with `zr` and `ng` status flags)