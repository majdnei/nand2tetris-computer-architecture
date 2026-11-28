"""
This file is part of nand2tetris, as taught in The Hebrew University, and
was written by Aviv Yaish. It is an extension to the specifications given
[here](https://www.nand2tetris.org) (Shimon Schocken and Noam Nisan, 2017),
as allowed by the Creative Common Attribution-NonCommercial-ShareAlike 3.0
Unported [License](https://creativecommons.org/licenses/by-nc-sa/3.0/).
"""
import os
import sys
import typing
from SymbolTable import SymbolTable
from Parser import Parser
from Code import Code


def assemble_file(
        input_file: typing.TextIO, output_file: typing.TextIO) -> None:
    """Assembles a single file.

    Args:
        input_file (typing.TextIO): the file to assemble.
        output_file (typing.TextIO): writes all output to this file.
    """
    # Your code goes here!
    # A good place to start is to initialize a new Parser object:
    # parser = Parser(input_file)
    # Note that you can write to output_file like so:
    # output_file.write("Hello world! \n")
    symbol_table = SymbolTable()
    content = input_file.read()
    input_file.seek(0)
    from io import StringIO
    first_pass_parser = Parser(StringIO(content))
    rom_address = 0
    while first_pass_parser.has_more_commands():
        first_pass_parser.advance()
        if not first_pass_parser.current_command:
            continue
        
        c_type = first_pass_parser.command_type()
        if c_type in ["A_COMMAND", "C_COMMAND"]:
            rom_address += 1
        elif c_type == "L_COMMAND":
            symbol_table.add_entry(first_pass_parser.symbol(), rom_address)
    second_pass_parser = Parser(StringIO(content))
    next_ram_address = 16
    while second_pass_parser.has_more_commands():
        second_pass_parser.advance()
        if not second_pass_parser.current_command:
            continue
        
        c_type = second_pass_parser.command_type()
        binary_line = None

        if c_type == "A_COMMAND":
            symbol = second_pass_parser.symbol()
            if symbol.isdigit():
                address = int(symbol)
            else:
                if not symbol_table.contains(symbol):
                    symbol_table.add_entry(symbol, next_ram_address)
                    next_ram_address += 1
                address = symbol_table.get_address(symbol)
            binary_line = format(address, '016b')

        elif c_type == "C_COMMAND":
            comp_mnemonic = second_pass_parser.comp()
            dest_mnemonic = second_pass_parser.dest()
            jump_mnemonic = second_pass_parser.jump()
            
            comp_bits = Code.comp(comp_mnemonic)
            dest_bits = Code.dest(dest_mnemonic)
            jump_bits = Code.jump(jump_mnemonic)
            if "<<" in comp_mnemonic or ">>" in comp_mnemonic:
                prefix = "101"
            else:
                prefix = "111"
            
            binary_line = prefix + comp_bits + dest_bits + jump_bits

        if binary_line:
            output_file.write(binary_line + "\n")


if "__main__" == __name__:
    # Parses the input path and calls assemble_file on each input file.
    # This opens both the input and the output files!
    # Both are closed automatically when the code finishes running.
    # If the output file does not exist, it is created automatically in the
    # correct path, using the correct filename.
    if not len(sys.argv) == 2:
        sys.exit("Invalid usage, please use: Assembler <input path>")
    argument_path = os.path.abspath(sys.argv[1])
    if os.path.isdir(argument_path):
        files_to_assemble = [
            os.path.join(argument_path, filename)
            for filename in os.listdir(argument_path)]
    else:
        files_to_assemble = [argument_path]
    for input_path in files_to_assemble:
        filename, extension = os.path.splitext(input_path)
        if extension.lower() != ".asm":
            continue
        output_path = filename + ".hack"
        with open(input_path, 'r') as input_file, \
                open(output_path, 'w') as output_file:
            assemble_file(input_file, output_file)
