import typing
import re

class JackTokenizer:

    def __init__(self, input_stream: typing.TextIO) -> None:
        input_text = input_stream.read()
        
        input_text = re.sub(r'//.*', '', input_text)
        input_text = re.sub(r'/\*.*?\*/', '', input_text, flags=re.DOTALL)
        
        token_pattern = re.compile(r'"[^"]*"|[a-zA-Z_]\w*|\d+|[{}()\[\].,;+\-*/&|<>=~^#]')
        self.tokens = token_pattern.findall(input_text)
        self.current_token_index = -1
        self.current_token = ""

    def has_more_tokens(self) -> bool:
        return self.current_token_index + 1 < len(self.tokens)

    def advance(self) -> None:
        self.current_token_index += 1
        self.current_token = self.tokens[self.current_token_index]

    def token_type(self) -> str:
        keywords = {"class", "constructor", "function", "method", "field", "static", "var", "int", "char", "boolean", "void", "true", "false", "null", "this", "let", "do", "if", "else", "while", "return"}
        if self.current_token in keywords:
            return "KEYWORD"
        elif self.current_token in "{}()[].,;+-*/&|<>=~^#":
            return "SYMBOL"
        elif self.current_token.isdigit():
            return "INT_CONST"
        elif self.current_token.startswith('"'):
            return "STRING_CONST"
        else:
            return "IDENTIFIER"

    def keyword(self) -> str:
        return self.current_token.upper()

    def symbol(self) -> str:
        return self.current_token

    def identifier(self) -> str:
        return self.current_token

    def int_val(self) -> int:
        return int(self.current_token)

    def string_val(self) -> str:
        return self.current_token[1:-1]