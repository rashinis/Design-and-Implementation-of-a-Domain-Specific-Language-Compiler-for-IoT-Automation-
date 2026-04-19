from houslang_lexer import HousLexer
from houslang_parser import HousParser
import pprint
import time

class HousCompiler:
    def __init__(self):
        self.lexer = HousLexer()
        self.parser = HousParser()
        self.symbol_table = set()

    def compile(self, text):
        # --------------------------------------------------
        # PHASE 1: LEXICAL ANALYSIS
        # --------------------------------------------------
        print("\n" + "="*60)
        print("PHASE 1: LEXICAL ANALYSIS (GENERATING TOKENS)")
        print("="*60)
        
        # We convert to a list to print them, then re-tokenize for the parser
        tokens_list = list(self.lexer.tokenize(text))
        for tok in tokens_list:
            # Using f-string padding to ensure perfect column alignment
            print(f"  [TOKEN] Type: {tok.type:<15} Value: {tok.value}")

        # --------------------------------------------------
        # PHASE 2: SYNTAX ANALYSIS
        # --------------------------------------------------
        print("\n" + "="*60)
        print("PHASE 2: SYNTAX ANALYSIS (BUILDING AST)")
        print("="*60)
        
        # Resetting tokens for the parser
        tokens_for_parser = self.lexer.tokenize(text)
        ast = self.parser.parse(tokens_for_parser)
        pprint.pprint(ast, indent=4, width=60)

        # --------------------------------------------------
        # PHASE 3: SEMANTIC ANALYSIS & OPTIMIZATION
        # --------------------------------------------------
        print("\n" + "="*60)
        print("PHASE 3: SEMANTIC ANALYSIS & OPTIMIZATION")
        print("="*60)
        self.semantic_analysis(ast)
        print("Status: Target Code Generated Successfully")

        # --------------------------------------------------
        # PHASE 4: FINAL DEPLOYMENT
        # --------------------------------------------------
        print("\n" + "="*60)
        print("DEPLOYMENT READY: Run 'python output.py' now!")
        print("="*60 + "\n")
        
        return self.generate_python(ast)

    def semantic_analysis(self, nodes):
        for node in nodes:
            tag = node[0]
            if tag in ['assign', 'device_stmt']:
                self.symbol_table.add(node[1])
            if tag in ['if_stmt', 'if_else', 'while_loop']:
                var_name = node[1][1]
                if var_name not in self.symbol_table:
                    print(f"  [WARNING] Variable '{var_name}' utilized before assignment")
                self.semantic_analysis(node[2])

    def generate_python(self, nodes, indent=""):
        code = "import smarthome_system\n\n" if not indent else ""
        for node in nodes:
            tag = node[0]
            if tag == 'assign':
                code += f"{indent}{node[1]} = {node[2]}\n"
            elif tag == 'device_stmt':
                code += f"{indent}smarthome_system.activate('{node[1]}')\n"
            elif tag == 'print_stmt':
                code += f"{indent}print({node[1]})\n"
            elif tag == 'if_stmt':
                cond = f"{node[1][1]} {node[1][2]} {node[1][3]}"
                body = self.generate_python(node[2], indent + "    ")
                code += f"{indent}if {cond}:\n{body}"
            elif tag == 'if_else':
                cond = f"{node[1][1]} {node[1][2]} {node[1][3]}"
                if_body = self.generate_python(node[2], indent + "    ")
                else_body = self.generate_python(node[3], indent + "    ")
                code += f"{indent}if {cond}:\n{if_body}{indent}else:\n{else_body}"
            elif tag == 'while_loop':
                cond = f"{node[1][1]} {node[1][2]} {node[1][3]}"
                body = self.generate_python(node[2], indent + "    ")
                code += f"{indent}while {cond}:\n{body}"
        return code

if __name__ == '__main__':
    c = HousCompiler()
    try:
        with open('test.hous', 'r') as f:
            source = f.read()
        python_result = c.compile(source)
        with open('output.py', 'w') as out:
            out.write(python_result)
    except Exception as e:
        print(f"Compilation Error: {e}")