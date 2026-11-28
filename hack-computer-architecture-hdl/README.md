# Project 05: Hack Computer Architecture (HDL)

Hardware Description Language (HDL) implementation of the complete 16-bit Hack computer architecture, integrating the CPU, extended ALU/multiplication logic, memory map, and top-level computer system.

## Implemented Chips
* **`Memory.hdl`**: Unified address space mapping `RAM16K`, `Screen`, and `Keyboard` (`KBD`) memory-mapped I/O.
* **`ExtendAlu.hdl`**: Extended arithmetic/logic unit supporting additional ALU operations.
* **`CpuMul.hdl`**: CPU variant incorporating multiplication support alongside standard instruction execution.
* **`CPU.hdl`**: Central Processing Unit decoding A- and C-instructions, managing `A` and `D` registers, `ALU` execution, jump logic, and `Program Counter` (`PC`).
* **`Computer.hdl`**: Top-level Hack computer integrating instruction memory (`ROM32K`), `CPU`, and `Memory`. 
