"""Lab 8, Q.1 helper: trace how ASTGeneration turns an expression into an AST.

The sample files (Sample.g4, ASTGeneration.py, ASTUtils.py, CodeRunner.py) are NOT
changed. This script only wraps the visitor's methods so every call is printed
in the order Python makes it.

    python run.py gen        (once, only if CompiledFiles/ is missing)
    python trace_ast.py      traces tests/testcase.txt  (3 + 5 * 2)
    python trace_ast.py "1 - 2 * 3"   traces any other expression
"""
import sys, os
from antlr4 import InputStream, FileStream, CommonTokenStream
from antlr4.tree.Trees import Trees

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)

from CompiledFiles.SampleLexer import SampleLexer
from CompiledFiles.SampleParser import SampleParser
from ASTGeneration import ASTGeneration
from CodeRunner import CodeRunner


def printBreak():
    print('-----------------------------------------------')


class TracingASTGeneration(ASTGeneration):
    """Same visitor as ASTGeneration; each visit method is logged on entry and exit."""
    def __init__(self):
        self.step = 0
        self.depth = 0

    def _trace(self, name, ctx, method):
        self.step += 1
        n = self.step
        pad = '    ' * self.depth
        print(f'{n:>2}. {pad}-> {name}("{ctx.getText()}")')
        self.depth += 1
        result = method(ctx)
        self.depth -= 1
        print(f'    {pad}<- {name} returns {result}')
        return result

    def visitProgram(self, ctx):
        return self._trace('visitProgram', ctx, super().visitProgram)

    def visitExpression(self, ctx):
        return self._trace('visitExpression', ctx, super().visitExpression)

    def visitTerm(self, ctx):
        return self._trace('visitTerm', ctx, super().visitTerm)

    def visitFactor(self, ctx):
        return self._trace('visitFactor', ctx, super().visitFactor)

    def visitInteger(self, node):
        return self._trace('visitInteger', node, super().visitInteger)


def main(argv):
    if argv:
        text = ' '.join(argv)
        stream = InputStream(text)
    else:
        path = os.path.join(DIR, 'tests', 'testcase.txt')
        text = open(path).read().strip()
        stream = FileStream(path)
    print('Input expression :', text)
    printBreak()

    # 1. Lexer: characters -> tokens
    lexer = SampleLexer(stream)
    tokens = CommonTokenStream(lexer)
    tokens.fill()
    print('Tokens:')
    for t in tokens.tokens:
        name = 'EOF' if t.type == -1 else SampleLexer.symbolicNames[t.type]
        print(f'   {name:<8} {t.text!r}')
    printBreak()

    # 2. Parser: tokens -> parse tree
    parser = SampleParser(tokens)
    tree = parser.program()
    print('Parse tree:')
    print('  ', Trees.toStringTree(tree, None, parser))
    printBreak()

    # 3. ASTGeneration: parse tree -> AST (traced)
    print('Visitor calls (numbered in call order, indented by depth):')
    ast = tree.accept(TracingASTGeneration())
    printBreak()
    print('This is ast string: ', ast)

    # 4. (beyond Q.1) CodeRunner: AST -> value, as in run.py
    print('Result:', ast.accept(CodeRunner()))


if __name__ == '__main__':
    main(sys.argv[1:])
