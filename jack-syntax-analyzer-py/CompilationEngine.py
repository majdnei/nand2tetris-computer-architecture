"""
This file is part of nand2tetris, as taught in The Hebrew University, and
was written by Aviv Yaish. It is an extension to the specifications given
[here](https://www.nand2tetris.org) (Shimon Schocken and Noam Nisan, 2017),
as allowed by the Creative Common Attribution-NonCommercial-ShareAlike 3.0
Unported [License](https://creativecommons.org/licenses/by-nc-sa/3.0/).
"""
import typing


class CompilationEngine:
    """Gets input from a JackTokenizer and emits its parsed structure into an
    output stream.
    """

    def __init__(self, input_stream: "JackTokenizer", output_stream) -> None:
        """
        Creates a new compilation engine with the given input and output. The
        next routine called must be compileClass()
        :param input_stream: The input stream.
        :param output_stream: The output stream.
        """
        # Your code goes here!
        # Note that you can write to output_stream like so:
        # output_stream.write("Hello world! \n")
        self.tokenizer = input_stream
        self.output_stream = output_stream
        self.indent = 0
        if self.tokenizer.has_more_tokens():
            self.tokenizer.advance()
    def _write(self, text: str) -> None:
        self.output_stream.write("  " * self.indent + text + "\n")

    def _process(self) -> None:
        if not self.tokenizer.current_token:
            return
        t_type = self.tokenizer.token_type()
        val = self.tokenizer.current_token
        if t_type == "KEYWORD":
            tag = "keyword"
        elif t_type == "SYMBOL":
            tag = "symbol"
            if val == '<': val = '&lt;'
            elif val == '>': val = '&gt;'
            elif val == '&': val = '&amp;'
        elif t_type == "IDENTIFIER":
            tag = "identifier"
        elif t_type == "INT_CONST":
            tag = "integerConstant"
        elif t_type == "STRING_CONST":
            tag = "stringConstant"
            val = self.tokenizer.string_val()
        else:
            return
            
        self._write(f"<{tag}> {val} </{tag}>")
        
        if self.tokenizer.has_more_tokens():
            self.tokenizer.advance()
        else:
            self.tokenizer.current_token = ""
    def compile_class(self) -> None:
        """Compiles a complete class."""
        # Your code goes here!
        self._write("<class>")
        self.indent += 1
        self._process()
        self._process()
        self._process()
        while self.tokenizer.current_token in ["static", "field"]:
            self.compile_class_var_dec()
        while self.tokenizer.current_token in ["constructor", "function", "method"]:
            self.compile_subroutine()
        self._process()
        self.indent -= 1
        self._write("</class>")
        

    def compile_class_var_dec(self) -> None:
        """Compiles a static declaration or a field declaration."""
        # Your code goes here!
        self._write("<classVarDec>")
        self.indent += 1
        self._process()
        self._process()
        self._process()
        while self.tokenizer.current_token == ",":
            self._process()
            self._process()
        self._process()
        self.indent -= 1
        self._write("</classVarDec>")

    def compile_subroutine(self) -> None:
        """
        Compiles a complete method, function, or constructor.
        You can assume that classes with constructors have at least one field,
        you will understand why this is necessary in project 11.
        """
        # Your code goes here!
        self._write("<subroutineDec>")
        self.indent += 1
        self._process()
        self._process()
        self._process()
        self._process()
        self.compile_parameter_list()
        self._process()
        
        self._write("<subroutineBody>")
        self.indent += 1
        self._process()
        while self.tokenizer.current_token == "var":
            self.compile_var_dec()
        self.compile_statements()
        self._process()
        self.indent -= 1
        self._write("</subroutineBody>")
        
        self.indent -= 1
        self._write("</subroutineDec>")

    def compile_parameter_list(self) -> None:
        """Compiles a (possibly empty) parameter list, not including the 
        enclosing "()".
        """
        # Your code goes here!
        self._write("<parameterList>")
        self.indent += 1
        if self.tokenizer.current_token != ")":
            self._process()
            self._process()
            while self.tokenizer.current_token == ",":
                self._process()
                self._process()
                self._process()
        self.indent -= 1
        self._write("</parameterList>")

    def compile_var_dec(self) -> None:
        """Compiles a var declaration."""
        # Your code goes here!
        self._write("<varDec>")
        self.indent += 1
        self._process()
        self._process()
        self._process()
        while self.tokenizer.current_token == ",":
            self._process()
            self._process()
        self._process()
        self.indent -= 1
        self._write("</varDec>")

    def compile_statements(self) -> None:
        """Compiles a sequence of statements, not including the enclosing 
        "{}".
        """
        # Your code goes here!
        self._write("<statements>")
        self.indent += 1
        while self.tokenizer.current_token in ["let", "if", "while", "do", "return"]:
            if self.tokenizer.current_token == "let":
                self.compile_let()
            elif self.tokenizer.current_token == "if":
                self.compile_if()
            elif self.tokenizer.current_token == "while":
                self.compile_while()
            elif self.tokenizer.current_token == "do":
                self.compile_do()
            elif self.tokenizer.current_token == "return":
                self.compile_return()
        self.indent -= 1
        self._write("</statements>")

    def compile_do(self) -> None:
        """Compiles a do statement."""
        # Your code goes here!
        self._write("<doStatement>")
        self.indent += 1
        self._process()
        self._process()
        if self.tokenizer.current_token == ".":
            self._process()
            self._process()
        self._process()
        self.compile_expression_list()
        self._process()
        self._process()
        self.indent -= 1
        self._write("</doStatement>")

    def compile_let(self) -> None:
        """Compiles a let statement."""
        # Your code goes here!
        self._write("<letStatement>")
        self.indent += 1
        self._process()
        self._process()
        if self.tokenizer.current_token == "[":
            self._process()
            self.compile_expression()
            self._process()
        self._process()
        self.compile_expression()
        self._process()
        self.indent -= 1
        self._write("</letStatement>")

    def compile_while(self) -> None:
        """Compiles a while statement."""
        # Your code goes here!
        self._write("<whileStatement>")
        self.indent += 1
        self._process()
        self._process()
        self.compile_expression()
        self._process()
        self._process()
        self.compile_statements()
        self._process()
        self.indent -= 1
        self._write("</whileStatement>")

    def compile_return(self) -> None:
        """Compiles a return statement."""
        # Your code goes here!
        self._write("<returnStatement>")
        self.indent += 1
        self._process()
        if self.tokenizer.current_token != ";":
            self.compile_expression()
        self._process()
        self.indent -= 1
        self._write("</returnStatement>")

    def compile_if(self) -> None:
        """Compiles a if statement, possibly with a trailing else clause."""
        # Your code goes here!
        self._write("<ifStatement>")
        self.indent += 1
        self._process()
        self._process()
        self.compile_expression()
        self._process()
        self._process()
        self.compile_statements()
        self._process()
        if self.tokenizer.current_token == "else":
            self._process()
            self._process()
            self.compile_statements()
            self._process()
        self.indent -= 1
        self._write("</ifStatement>")

    def compile_expression(self) -> None:
        """Compiles an expression."""
        # Your code goes here!
        self._write("<expression>")
        self.indent += 1
        self.compile_term()
        while self.tokenizer.current_token in ["+", "-", "*", "/", "&", "|", "<", ">", "=", "^", "#"]:
            self._process()
            self.compile_term()
        self.indent -= 1
        self._write("</expression>")

    def compile_term(self) -> None:
        """Compiles a term. 
        This routine is faced with a slight difficulty when
        trying to decide between some of the alternative parsing rules.
        Specifically, if the current token is an identifier, the routing must
        distinguish between a variable, an array entry, and a subroutine call.
        A single look-ahead token, which may be one of "[", "(", or "." suffices
        to distinguish between the three possibilities. Any other token is not
        part of this term and should not be advanced over.
        """
        # Your code goes here!
        self._write("<term>")
        self.indent += 1
        if self.tokenizer.token_type() in ["INT_CONST", "STRING_CONST"] or self.tokenizer.current_token in ["true", "false", "null", "this"]:
            self._process()
        elif self.tokenizer.current_token in ["-", "~", "^", "#"]:
            self._process()
            self.compile_term()
        elif self.tokenizer.current_token == "(":
            self._process()
            self.compile_expression()
            self._process()
        else:
            self._process()
            if self.tokenizer.current_token == "[":
                self._process()
                self.compile_expression()
                self._process()
            elif self.tokenizer.current_token == ".":
                self._process()
                self._process()
                self._process()
                self.compile_expression_list()
                self._process()
            elif self.tokenizer.current_token == "(":
                self._process()
                self.compile_expression_list()
                self._process()
        self.indent -= 1
        self._write("</term>")

    def compile_expression_list(self) -> None:
        """Compiles a (possibly empty) comma-separated list of expressions."""
        # Your code goes here!
        self._write("<expressionList>")
        self.indent += 1
        if self.tokenizer.current_token != ")":
            self.compile_expression()
            while self.tokenizer.current_token == ",":
                self._process()
                self.compile_expression()
        self.indent -= 1
        self._write("</expressionList>")
