import typing
from SymbolTable import SymbolTable
from VMWriter import VMWriter

class CompilationEngine:
    """Gets input from a JackTokenizer and emits its parsed structure into an
    output stream (VM code).
    """

    def __init__(self, input_stream: "JackTokenizer", output_stream) -> None:
        self.tokenizer = input_stream
        self.vm_writer = VMWriter(output_stream)
        self.symbol_table = SymbolTable()
        self.current_class = ""
        self.label_index = 0
        
        self._advance()

    def _advance(self) -> None:
        """Safe advance wrapper to prevent IndexError."""
        if self.tokenizer.has_more_tokens():
            self.tokenizer.advance()

    def _generate_label(self, prefix: str) -> str:
        label = f"{prefix}_{self.label_index}"
        self.label_index += 1
        return label

    def _get_segment(self, kind: str) -> str:
        """Maps SymbolTable kinds to VM memory segments."""
        if kind == "VAR":
            return "LOCAL"
        elif kind == "FIELD":
            return "THIS"
        return kind

    def compile_class(self) -> None:
        self._advance() # 'class'
        self.current_class = self.tokenizer.identifier()
        self._advance() # className
        self._advance() # '{'

        while self.tokenizer.current_token in ["static", "field"]:
            self.compile_class_var_dec()

        while self.tokenizer.current_token in ["constructor", "function", "method"]:
            self.compile_subroutine()

        self._advance() # '}'

    def compile_class_var_dec(self) -> None:
        kind = self.tokenizer.keyword().lower() # 'static' or 'field'
        self._advance()
        
        if self.tokenizer.token_type() == "KEYWORD":
            var_type = self.tokenizer.keyword().lower()
        else:
            var_type = self.tokenizer.identifier()
        self._advance()

        name = self.tokenizer.identifier()
        self.symbol_table.define(name, var_type, kind)
        self._advance()

        while self.tokenizer.current_token == ",":
            self._advance() # ','
            name = self.tokenizer.identifier()
            self.symbol_table.define(name, var_type, kind)
            self._advance()

        self._advance() # ';'

    def compile_subroutine(self) -> None:
        self.symbol_table.start_subroutine()
        subroutine_type = self.tokenizer.keyword().lower() # constructor, function, method
        self._advance()
        
        # return type
        self._advance()
        
        subroutine_name = self.tokenizer.identifier()
        self._advance()
        
        if subroutine_type == "method":
            self.symbol_table.define("this", self.current_class, "ARG")

        self._advance() # '('
        self.compile_parameter_list()
        self._advance() # ')'
        self._advance() # '{'

        while self.tokenizer.current_token == "var":
            self.compile_var_dec()

        n_locals = self.symbol_table.var_count("VAR")
        self.vm_writer.write_function(f"{self.current_class}.{subroutine_name}", n_locals)

        if subroutine_type == "method":
            self.vm_writer.write_push("ARG", 0)
            self.vm_writer.write_pop("POINTER", 0)
        elif subroutine_type == "constructor":
            n_fields = self.symbol_table.var_count("FIELD")
            self.vm_writer.write_push("CONST", n_fields)
            self.vm_writer.write_call("Memory.alloc", 1)
            self.vm_writer.write_pop("POINTER", 0)

        self.compile_statements()
        self._advance() # '}'

    def compile_parameter_list(self) -> None:
        if self.tokenizer.current_token != ")":
            if self.tokenizer.token_type() == "KEYWORD":
                var_type = self.tokenizer.keyword().lower()
            else:
                var_type = self.tokenizer.identifier()
            self._advance()
            
            name = self.tokenizer.identifier()
            self.symbol_table.define(name, var_type, "ARG")
            self._advance()

            while self.tokenizer.current_token == ",":
                self._advance() # ','
                if self.tokenizer.token_type() == "KEYWORD":
                    var_type = self.tokenizer.keyword().lower()
                else:
                    var_type = self.tokenizer.identifier()
                self._advance()
                
                name = self.tokenizer.identifier()
                self.symbol_table.define(name, var_type, "ARG")
                self._advance()

    def compile_var_dec(self) -> None:
        self._advance() # 'var'
        if self.tokenizer.token_type() == "KEYWORD":
            var_type = self.tokenizer.keyword().lower()
        else:
            var_type = self.tokenizer.identifier()
        self._advance()

        name = self.tokenizer.identifier()
        self.symbol_table.define(name, var_type, "VAR")
        self._advance()

        while self.tokenizer.current_token == ",":
            self._advance() # ','
            name = self.tokenizer.identifier()
            self.symbol_table.define(name, var_type, "VAR")
            self._advance()

        self._advance() # ';'

    def compile_statements(self) -> None:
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

    def compile_do(self) -> None:
        self._advance() # 'do'
        self.compile_subroutine_call()
        self._advance() # ';'
        self.vm_writer.write_pop("TEMP", 0) # dump return value of void function

    def compile_let(self) -> None:
        self._advance() # 'let'
        var_name = self.tokenizer.identifier()
        self._advance()

        is_array = False
        if self.tokenizer.current_token == "[":
            is_array = True
            self._advance() # '['
            self.compile_expression()
            self._advance() # ']'
            
            kind = self.symbol_table.kind_of(var_name)
            index = self.symbol_table.index_of(var_name)
            self.vm_writer.write_push(self._get_segment(kind), index)
            self.vm_writer.write_arithmetic("ADD")

        self._advance() # '='
        self.compile_expression()
        self._advance() # ';'

        if is_array:
            self.vm_writer.write_pop("TEMP", 0)
            self.vm_writer.write_pop("POINTER", 1)
            self.vm_writer.write_push("TEMP", 0)
            self.vm_writer.write_pop("THAT", 0)
        else:
            kind = self.symbol_table.kind_of(var_name)
            index = self.symbol_table.index_of(var_name)
            self.vm_writer.write_pop(self._get_segment(kind), index)

    def compile_while(self) -> None:
        l1 = self._generate_label("WHILE_EXP")
        l2 = self._generate_label("WHILE_END")
        
        self.vm_writer.write_label(l1)
        self._advance() # 'while'
        self._advance() # '('
        self.compile_expression()
        self._advance() # ')'
        
        self.vm_writer.write_arithmetic("NOT")
        self.vm_writer.write_if(l2)
        
        self._advance() # '{'
        self.compile_statements()
        self._advance() # '}'
        
        self.vm_writer.write_goto(l1)
        self.vm_writer.write_label(l2)

    def compile_return(self) -> None:
        self._advance() # 'return'
        if self.tokenizer.current_token != ";":
            self.compile_expression()
        else:
            self.vm_writer.write_push("CONST", 0)
        
        self.vm_writer.write_return()
        self._advance() # ';'

    def compile_if(self) -> None:
        l1 = self._generate_label("IF_TRUE")
        l2 = self._generate_label("IF_FALSE")
        l3 = self._generate_label("IF_END")

        self._advance() # 'if'
        self._advance() # '('
        self.compile_expression()
        self._advance() # ')'
        
        self.vm_writer.write_if(l1)
        self.vm_writer.write_goto(l2)
        self.vm_writer.write_label(l1)
        
        self._advance() # '{'
        self.compile_statements()
        self._advance() # '}'
        
        if self.tokenizer.current_token == "else":
            self.vm_writer.write_goto(l3)
            self.vm_writer.write_label(l2)
            self._advance() # 'else'
            self._advance() # '{'
            self.compile_statements()
            self._advance() # '}'
            self.vm_writer.write_label(l3)
        else:
            self.vm_writer.write_label(l2)

    def compile_expression(self) -> None:
        self.compile_term()
        while self.tokenizer.current_token in ["+", "-", "*", "/", "&", "|", "<", ">", "="]:
            op = self.tokenizer.current_token
            self._advance()
            self.compile_term()
            
            if op == "+": self.vm_writer.write_arithmetic("ADD")
            elif op == "-": self.vm_writer.write_arithmetic("SUB")
            elif op == "*": self.vm_writer.write_call("Math.multiply", 2)
            elif op == "/": self.vm_writer.write_call("Math.divide", 2)
            elif op == "&": self.vm_writer.write_arithmetic("AND")
            elif op == "|": self.vm_writer.write_arithmetic("OR")
            elif op == "<": self.vm_writer.write_arithmetic("LT")
            elif op == ">": self.vm_writer.write_arithmetic("GT")
            elif op == "=": self.vm_writer.write_arithmetic("EQ")

    def compile_term(self) -> None:
        if self.tokenizer.token_type() == "INT_CONST":
            self.vm_writer.write_push("CONST", self.tokenizer.int_val())
            self._advance()
            
        elif self.tokenizer.token_type() == "STRING_CONST":
            string_val = self.tokenizer.string_val()
            self.vm_writer.write_push("CONST", len(string_val))
            self.vm_writer.write_call("String.new", 1)
            for char in string_val:
                self.vm_writer.write_push("CONST", ord(char))
                self.vm_writer.write_call("String.appendChar", 2)
            self._advance()
            
        elif self.tokenizer.token_type() == "KEYWORD":
            keyword = self.tokenizer.keyword().lower()
            if keyword == "true":
                self.vm_writer.write_push("CONST", 1)
                self.vm_writer.write_arithmetic("NEG")
            elif keyword in ["false", "null"]:
                self.vm_writer.write_push("CONST", 0)
            elif keyword == "this":
                self.vm_writer.write_push("POINTER", 0)
            self._advance()
            
        elif self.tokenizer.current_token in ["-", "~"]:
            op = self.tokenizer.current_token
            self._advance()
            self.compile_term()
            if op == "-":
                self.vm_writer.write_arithmetic("NEG")
            else:
                self.vm_writer.write_arithmetic("NOT")
                
        elif self.tokenizer.current_token == "(":
            self._advance() # '('
            self.compile_expression()
            self._advance() # ')'
            
        elif self.tokenizer.token_type() == "IDENTIFIER":
            name = self.tokenizer.identifier()
            self._advance()
            
            if self.tokenizer.current_token == "[":
                # Array entry
                self._advance() # '['
                self.compile_expression()
                self._advance() # ']'
                kind = self.symbol_table.kind_of(name)
                index = self.symbol_table.index_of(name)
                self.vm_writer.write_push(self._get_segment(kind), index)
                self.vm_writer.write_arithmetic("ADD")
                self.vm_writer.write_pop("POINTER", 1)
                self.vm_writer.write_push("THAT", 0)
                
            elif self.tokenizer.current_token in ["(", "."]:
                # Subroutine call
                self._compile_subroutine_call_with_name(name)
                
            else:
                # Variable
                kind = self.symbol_table.kind_of(name)
                index = self.symbol_table.index_of(name)
                self.vm_writer.write_push(self._get_segment(kind), index)

    def compile_subroutine_call(self) -> None:
        name = self.tokenizer.identifier()
        self._advance()
        self._compile_subroutine_call_with_name(name)

    def _compile_subroutine_call_with_name(self, name: str) -> None:
        n_args = 0
        if self.tokenizer.current_token == ".":
            self._advance() # '.'
            sub_name = self.tokenizer.identifier()
            self._advance()
            
            kind = self.symbol_table.kind_of(name)
            if kind is not None:
                # Method call on an object
                index = self.symbol_table.index_of(name)
                self.vm_writer.write_push(self._get_segment(kind), index)
                func_name = f"{self.symbol_table.type_of(name)}.{sub_name}"
                n_args = 1
            else:
                # Function/Constructor call
                func_name = f"{name}.{sub_name}"
        else:
            # Method call within the same class
            func_name = f"{self.current_class}.{name}"
            n_args = 1
            self.vm_writer.write_push("POINTER", 0)
            
        self._advance() # '('
        n_args += self.compile_expression_list()
        self._advance() # ')'
        
        self.vm_writer.write_call(func_name, n_args)

    def compile_expression_list(self) -> int:
        n_args = 0
        if self.tokenizer.current_token != ")":
            self.compile_expression()
            n_args += 1
            while self.tokenizer.current_token == ",":
                self._advance() # ','
                self.compile_expression()
                n_args += 1
        return n_args