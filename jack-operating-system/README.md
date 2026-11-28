# Project 12: Jack Operating System (Jack)

Implementation of the standard library / operating system classes for the Jack programming language on the 16-bit Hack platform, providing core arithmetic, memory management, I/O, graphics, string, and system initialization routines.

## Implemented OS Classes
* **`Array.jack`**: Dynamic array allocation (`new`) and deallocation (`dispose`) built on top of `Memory`.
* **`Math.jack`**: Integer arithmetic and mathematical operations including multiplication (`multiply`), integer division (`divide`), square root (`sqrt`), `min`, `max`, and `abs`.
* **`Memory.jack`**: Direct RAM access (`peek`, `poke`) and heap memory management (`alloc`, `deAlloc`) using a free-list allocator.
* **`Screen.jack`**: Memory-mapped bitmap display driver (`16384`–`24575`) supporting color selection, pixel plotting, lines, rectangles, and circles.
* **`Output.jack`**: Text output and cursor positioning mapped onto the screen display.
* **`Keyboard.jack`**: Memory-mapped keyboard input (`24576`) supporting key polling (`keyPressed`), character input (`readChar`), and line input (`readLine`, `readInt`).
* **`String.jack`**: Heap-allocated mutable character sequences supporting character access/mutation, concatenation, integer formatting/parsing (`setInt`, `intValue`), and backspace/newline helpers.
* **`Sys.jack`**: System startup (`init` calling `Main.main` and `halt`), program termination (`halt`), error reporting (`error`), and millisecond delay (`wait`).