# Nand2Tetris — Computer Architecture (From NAND to Tetris)

Implementation of the 16-bit Hack computer system from elementary logic gates up to a high-level compiler and operating system, organized across hardware description (HDL), Hack assembly, Python toolchains, and Jack OS libraries.

## Repository Modules

| Module | Layer / Tech | Summary |
| :--- | :---: | :--- |
| [`01-logic-gates-hdl`](./01-logic-gates-hdl) | HDL | Elementary (`Not`, `And`, `Or`, `Xor`, `Mux`, `DMux`), 16-bit bus, and multi-way logic gates. |
| [`alu-and-adders-hdl`](./alu-and-adders-hdl) | HDL | Binary adders (`HalfAdder`, `FullAdder`, `Add16`, `Inc16`), bit shifters, and the 16-bit `ALU`. |
| [`sequential-memory-hdl`](./sequential-memory-hdl) | HDL | Stateful `Bit`, `Register`, `PC`, and hierarchical RAM banks (`RAM8` through `RAM16K`). |
| [`hack-assembly`](./hack-assembly) | Hack ASM | Low-level Hack assembly programs including multiplication (`Mult.asm`), screen/keyboard I/O (`Fill.asm`), and swap (`Swap.asm`). |
| [`hack-computer-architecture-hdl`](./hack-computer-architecture-hdl) | HDL | Top-level Hack computer integrating `CPU`, `CpuMul`, `ExtendAlu`, `Memory` map, and `Computer`. |
| [`hack-assembler-py`](./hack-assembler-py) | Python | Two-pass assembler translating `.asm` source files into 16-bit `.hack` binary machine code. |
| [`vm-translator-stack-py`](./vm-translator-stack-py) | Python | Virtual machine translator for stack arithmetic/logical commands and memory segments. |
| [`vm-translator-full-py`](./vm-translator-full-py) | Python | Full VM translator supporting branching, function calls/returns, and multi-file directory translation. |
| [`jack-syntax-analyzer-py`](./jack-syntax-analyzer-py) | Python | Lexical tokenizer and recursive-descent parser generating `.xml` syntax trees for Jack. |
| [`jack-compiler-py`](./jack-compiler-py) | Python | Full Jack compiler with symbol scoping and VM code emission (`.vm`). |
| [`jack-operating-system`](./jack-operating-system) | Jack | Standard OS classes (`Array`, `Math`, `Memory`, `Screen`, `Output`, `Keyboard`, `String`, `Sys`). |
