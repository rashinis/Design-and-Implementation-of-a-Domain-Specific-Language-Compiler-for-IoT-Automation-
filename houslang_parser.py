from sly import Parser
from houslang_lexer import HousLexer

class HousParser(Parser):
    tokens = HousLexer.tokens

    @_('statement_list')
    def program(self, p): return p.statement_list

    @_('statement statement_list')
    def statement_list(self, p): return [p.statement] + p.statement_list

    @_('empty')
    def statement_list(self, p): return []

    @_('NUMBER PLUS NUMBER')
    def expr(self, p):
        # Optimization: Constant Folding (Calculating 10+20 = 30 here)
        return str(int(p.NUMBER0) + int(p.NUMBER1))

    @_('ID ASSIGN expr')
    def statement(self, p):
        return ('assign', p.ID, p.expr)

    @_('ID ASSIGN NUMBER')
    def statement(self, p):
        return ('assign', p.ID, p.NUMBER)

    @_('WHILE condition THEN statement_list END')
    def statement(self, p):
        return ('while_loop', p.condition, p.statement_list)

    @_('IF condition THEN statement_list ELSE statement_list END')
    def statement(self, p):
        return ('if_else', p.condition, p.statement_list0, p.statement_list1)

    @_('IF condition THEN statement_list END')
    def statement(self, p):
        return ('if_stmt', p.condition, p.statement_list)

    @_('DEVICE ID', 'PRINT STRING')
    def statement(self, p):
        return (p[0].lower() + '_stmt', p[1])

    @_('ID GREATER NUMBER', 'ID EQEQ NUMBER')
    def condition(self, p):
        op = '>' if p[1] == '>' else '=='
        return ('condition', p.ID, op, p.NUMBER)

    @_('')
    def empty(self, p): pass