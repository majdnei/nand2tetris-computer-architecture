import os
import sys
import typing
from Parser import Parser
from CodeWriter import CodeWriter

def translate_file(input_file: typing.TextIO, code_writer: CodeWriter) -> None:
    parser = Parser(input_file)
    code_writer.set_file_name(input_file.name)
    while parser.has_more_commands():
        parser.advance()
        cmd_type = parser.command_type()
        if not cmd_type:
            continue
        if cmd_type == "C_ARITHMETIC":
            code_writer.write_arithmetic(parser.arg1())
        elif cmd_type in ["C_PUSH", "C_POP"]:
            code_writer.write_push_pop(cmd_type, parser.arg1(), parser.arg2())
        elif cmd_type == "C_LABEL":
            code_writer.write_label(parser.arg1())
        elif cmd_type == "C_GOTO":
            code_writer.write_goto(parser.arg1())
        elif cmd_type == "C_IF":
            code_writer.write_if(parser.arg1())
        elif cmd_type == "C_FUNCTION":
            code_writer.write_function(parser.arg1(), parser.arg2())
        elif cmd_type == "C_CALL":
            code_writer.write_call(parser.arg1(), parser.arg2())
        elif cmd_type == "C_RETURN":
            code_writer.write_return()

if "__main__" == __name__:
    if not len(sys.argv) == 2:
        sys.exit("Invalid usage")
    argument_path = os.path.abspath(sys.argv[1])
    if os.path.isdir(argument_path):
        files_to_translate = [
            os.path.join(argument_path, filename)
            for filename in os.listdir(argument_path)]
        output_path = os.path.join(argument_path, os.path.basename(argument_path))
    else:
        files_to_translate = [argument_path]
        output_path, _ = os.path.splitext(argument_path)
    output_path += ".asm"
    with open(output_path, 'w') as output_file:
        code_writer = CodeWriter(output_file)
        code_writer.write_init()
        for input_path in files_to_translate:
            _, extension = os.path.splitext(input_path)
            if extension.lower() != ".vm":
                continue
            with open(input_path, 'r') as input_file:
                translate_file(input_file, code_writer)