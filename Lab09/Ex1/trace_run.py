"""Lab 9 helper: trace Input -> Parse Tree -> AST -> Evaluation -> Output.

The sample files (Sample.g4, ASTGeneration.py, ASTUtils.py, CodeRunner.py,
run.py) are NOT changed. This script subclasses the two visitors and prints
every visit call in the order Python makes it, with what each call returns.

    python trace_run.py                      traces tests/testcase.txt
    python trace_run.py "min(4, 2*3)"        traces any other input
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


class Tracer:
    """Logs a call on entry (->) and its return value on exit (<-)."""
    def _init_trace(self):
        self.step = 0
        self.depth = 0

    def _trace(self, name, label, method, arg):
        self.step += 1
        pad = '    ' * self.depth
        print(f'{self.step:>2}. {pad}-> {name}({label})')
        self.depth += 1
        result = method(arg)
        self.depth -= 1
        print(f'    {pad}<- {name} returns {result}')
        return result


class TracingASTGeneration(Tracer, ASTGeneration):
    def __init__(self):
        self._init_trace()

    def _t(self, name, ctx, method):
        return self._trace(name, f'"{ctx.getText()}"', method, ctx)

    def visitProgram(self, ctx):    return self._t('visitProgram', ctx, super().visitProgram)
    def visitExpression(self, ctx): return self._t('visitExpression', ctx, super().visitExpression)
    def visitTerm(self, ctx):       return self._t('visitTerm', ctx, super().visitTerm)
    def visitFactor(self, ctx):     return self._t('visitFactor', ctx, super().visitFactor)
    def visitFuncCall(self, ctx):   return self._t('visitFuncCall', ctx, super().visitFuncCall)
    def visitInteger(self, node):   return self._t('visitInteger', node, super().visitInteger)


class TracingCodeRunner(Tracer, CodeRunner):
    def __init__(self):
        self._init_trace()

    def _t(self, name, node, method):
        return self._trace(name, str(node), method, node)

    def visitProg(self, node):     return self._t('visitProg', node, super().visitProg)
    def visitBinOp(self, node):    return self._t('visitBinOp', node, super().visitBinOp)
    def visitInt(self, node):      return self._t('visitInt', node, super().visitInt)
    def visitParens(self, node):   return self._t('visitParens', node, super().visitParens)
    def visitFuncCall(self, node): return self._t('visitFuncCall', node, super().visitFuncCall)


def main(argv):
    if argv:
        text = ' '.join(argv)
        stream = InputStream(text)
    else:
        path = os.path.join(DIR, 'tests', 'testcase.txt')
        text = open(path).read().strip()
        stream = FileStream(path)
    print('Input:', text)
    printBreak()

    # 1. Lexer: characters -> tokens
    lexer = SampleLexer(stream)
    tokens = CommonTokenStream(lexer)
    tokens.fill()
    print('Tokens:')
    for t in tokens.tokens:
        if t.type == -1:
            name = 'EOF'
        else:
            # the parser's name tables are indexed by token type
            name = SampleParser.symbolicNames[t.type]
            if name == '<INVALID>':
                name = 'T__%d (implicit)' % (t.type - 1)
        print(f'   {name:<16} {t.text!r}')
    printBreak()

    # 2. Parser: tokens -> parse tree
    parser = SampleParser(tokens)
    tree = parser.program()
    print('Parse tree:')
    print('  ', Trees.toStringTree(tree, None, parser))
    printBreak()

    # 3. ASTGeneration: parse tree -> AST
    print('AST generation (call order, indented by depth):')
    ast = tree.accept(TracingASTGeneration())
    printBreak()
    print('This is ast string: ', ast)
    printBreak()

    # 4. CodeRunner: AST -> value
    print('Evaluation (call order, indented by depth):')
    result = ast.accept(TracingCodeRunner())
    printBreak()
    print('Result:', result)


if __name__ == '__main__':
    main(sys.argv[1:])
