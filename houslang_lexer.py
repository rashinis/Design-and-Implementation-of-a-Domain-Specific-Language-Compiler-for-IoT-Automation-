from sly import Lexer

class HousLexer(Lexer):
    tokens = { ID, NUMBER, STRING, IF, THEN, ELSE, END, DEVICE, 
              EQEQ, GREATER, PRINT, WHILE, ASSIGN, PLUS }
    ignore = ' \t'

    ID = r'[a-zA-Z_][a-zA-Z0-9_]*'
    NUMBER = r'\d+'
    STRING = r'\".*?\"'
    EQEQ = r'=='
    GREATER = r'>'
    ASSIGN = r'='
    PLUS = r'\+' 
    
    ID['IF'] = 'IF'
    ID['THEN'] = 'THEN'
    ID['ELSE'] = 'ELSE'
    ID['END'] = 'END'
    ID['WHILE'] = 'WHILE'
    ID['DEVICE'] = 'DEVICE'
    ID['PRINT'] = 'PRINT'

    @_(r'\n+')
    def ignore_newline(self, t):
        self.lineno += t.value.count('\n')

    def error(self, t):
        print(f"Lexical Error: Line {self.lineno}, Bad character '{t.value[0]}'")
        self.index += 1