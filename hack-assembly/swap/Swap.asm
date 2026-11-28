// This file is part of nand2tetris, as taught in The Hebrew University, and
// was written by Aviv Yaish. It is an extension to the specifications given
// [here](https://www.nand2tetris.org) (Shimon Schocken and Noam Nisan, 2017),
// as allowed by the Creative Common Attribution-NonCommercial-ShareAlike 3.0
// Unported [License](https://creativecommons.org/licenses/by-nc-sa/3.0/).

// The program should swap between the max. and min. elements of an array.
// Assumptions:
// - The array's start address is stored in R14, and R15 contains its length
// - Each array value x is between -16384 < x < 16384
// - The address in R14 is at least >= 2048
// - R14 + R15 <= 16383
//
// Requirements:
// - Changing R14, R15 is not allowed.

// Put your code here.
@R15
    D=M
    @1
    D=D-A
    @END
    D;JLE      


    @R14
    D=M
    @maxAddr
    M=D 
    @minAddr
    M=D 
    
    A=M
    D=M
    @max 
    M=D 
    @min 
    M=D 

    @1
    D=A
    @i 
    M=D 

(LOOP)
    @i 
    D=M 
    @R15 
    D=D-M 
    @SWAP_LOGIC
    D;JEQ

    @R14 
    D=M 
    @i 
    D=D+M 
    @currAddr
    M=D 
    
    A=M 
    D=M
    @max 
    D=D-M 
    @CHANGEMAX
    D;JGT

    @currAddr
    A=M 
    D=M 
    @min 
    D=D-M 
    @CHANGEMIN 
    D;JLT

(CONTINUE)
    @i 
    M=M+1 
    @LOOP
    0;JMP

(CHANGEMAX)
    @currAddr
    D=M 
    @maxAddr
    M=D 
    A=M
    D=M 
    @max
    M=D 
    @CONTINUE
    0;JMP

(CHANGEMIN)
    @currAddr
    D=M
    @minAddr
    M=D 
    A=M
    D=M 
    @min
    M=D 
    @CONTINUE
    0;JMP

(SWAP_LOGIC)
    @max
    D=M 
    @minAddr
    A=M 
    M=D 
    @min 
    D=M 
    @maxAddr
    A=M 
    M=D 

(END)
    @END
    0;JMP