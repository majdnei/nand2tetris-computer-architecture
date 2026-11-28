"""
This file is part of nand2tetris, as taught in The Hebrew University, and
was written by Aviv Yaish. It is an extension to the specifications given
[here](https://www.nand2tetris.org) (Shimon Schocken and Noam Nisan, 2017),
as allowed by the Creative Common Attribution-NonCommercial-ShareAlike 3.0
Unported [License](https://creativecommons.org/licenses/by-nc-sa/3.0/).
"""
import typing
import os


class CodeWriter:
    def __init__(self, output_stream: typing.TextIO) -> None:
        self.output_stream = output_stream
        self.filename = ""
        self.label_counter = 0

    def set_file_name(self, filename: str) -> None:
        self.filename = os.path.splitext(os.path.basename(filename))[0]

    def write_arithmetic(self, command: str) -> None:
        asm_code = []

        if command in ["add", "sub", "and", "or"]:
            asm_code.extend([
                "@SP", "AM=M-1", "D=M",
                "A=A-1"
            ])
            if command == "add":
                asm_code.append("M=D+M")
            elif command == "sub":
                asm_code.append("M=M-D")
            elif command == "and":
                asm_code.append("M=D&M")
            elif command == "or":
                asm_code.append("M=D|M")

        elif command in ["neg", "not", "shiftleft", "shiftright"]:
            asm_code.extend(["@SP", "A=M-1"])
            if command == "neg":
                asm_code.append("M=-M")
            elif command == "not":
                asm_code.append("M=!M")
            elif command == "shiftleft":
                asm_code.append("M=M<<")
            elif command == "shiftright":
                asm_code.append("M=M>>")

        elif command in ["eq", "lt", "gt"]:
            label_true = f"COMP_TRUE_{self.label_counter}"
            label_end = f"COMP_END_{self.label_counter}"
            label_same_sign = f"SAME_SIGN_{self.label_counter}"
            label_x_pos = f"X_POS_{self.label_counter}"
            self.label_counter += 1

            asm_code.extend([
                "@SP", "A=M-1", "A=A-1", "D=M",
                f"@{label_x_pos}", "D;JGE",
                "@SP", "A=M-1", "D=M",
                f"@{label_same_sign}", "D;JLT"
            ])
            
            if command == "lt":
                asm_code.extend([f"@{label_true}", "0;JMP"])
            elif command in ["eq", "gt"]:
                asm_code.extend([f"@{label_end}", "0;JMP"])

            asm_code.extend([
                f"({label_x_pos})",
                "@SP", "A=M-1", "D=M",
                f"@{label_same_sign}", "D;JGE"
            ])
            
            if command == "gt":
                asm_code.extend([f"@{label_true}", "0;JMP"])
            elif command in ["eq", "lt"]:
                asm_code.extend([f"@{label_end}", "0;JMP"])

            asm_code.extend([
                f"({label_same_sign})",
                "@SP", "AM=M-1", "D=M",
                "A=A-1", "D=M-D",
                f"@{label_true}"
            ])

            if command == "eq":
                asm_code.append("D;JEQ")
            elif command == "lt":
                asm_code.append("D;JLT")
            elif command == "gt":
                asm_code.append("D;JGT")

            asm_code.extend([
                "@SP", "A=M-1", "M=0",
                f"@{label_end}", "0;JMP",
                f"({label_true})",
                "@SP", "A=M-1", "M=-1",
                f"({label_end})"
            ])

        if asm_code:
            self.output_stream.write("\n".join(asm_code) + "\n")

    def write_push_pop(self, command: str, segment: str, index: int) -> None:
        asm_code = []
        segment_pointers = {"local": "LCL", "argument": "ARG", "this": "THIS", "that": "THAT"}

        if command == "C_PUSH":
            if segment == "constant":
                asm_code.extend([f"@{index}", "D=A"])
            elif segment in segment_pointers:
                asm_code.extend([f"@{segment_pointers[segment]}", "D=M", f"@{index}", "A=D+A", "D=M"])
            elif segment == "temp":
                asm_code.extend([f"@{5 + index}", "D=M"])
            elif segment == "pointer":
                pointer_reg = "THIS" if index == 0 else "THAT"
                asm_code.extend([f"@{pointer_reg}", "D=M"])
            elif segment == "static":
                asm_code.extend([f"@{self.filename}.{index}", "D=M"])

            asm_code.extend(["@SP", "A=M", "M=D", "@SP", "M=M+1"])

        elif command == "C_POP":
            if segment in segment_pointers:
                asm_code.extend([f"@{segment_pointers[segment]}", "D=M", f"@{index}", "D=D+A", "@R13", "M=D"])
            elif segment == "temp":
                asm_code.extend([f"@{5 + index}", "D=A", "@R13", "M=D"])
            elif segment == "pointer":
                pointer_reg = "THIS" if index == 0 else "THAT"
                asm_code.extend([f"@{pointer_reg}", "D=A", "@R13", "M=D"])
            elif segment == "static":
                asm_code.extend([f"@{self.filename}.{index}", "D=A", "@R13", "M=D"])

            asm_code.extend(["@SP", "AM=M-1", "D=M", "@R13", "A=M", "M=D"])

        if asm_code:
            self.output_stream.write("\n".join(asm_code) + "\n")

    def close(self) -> None:
        self.output_stream.close()

    def write_label(self, label: str) -> None:
        pass
    
    def write_goto(self, label: str) -> None:
        pass
    
    def write_if(self, label: str) -> None:
        pass
    
    def write_function(self, function_name: str, n_vars: int) -> None:
        pass
    
    def write_call(self, function_name: str, n_args: int) -> None:
        pass
    
    def write_return(self) -> None:
        pass