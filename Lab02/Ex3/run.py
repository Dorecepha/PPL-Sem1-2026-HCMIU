import sys, os
import subprocess
import importlib
from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener

# Define your variables
DIR = os.path.dirname(os.path.abspath(__file__))
ANTLR_JAR = os.environ.get('ANTLR_JAR', 'C:/antlr/antlr4-4.9.2-complete.jar')  # your location is going here
CPL_Dest = 'CompiledFiles'
GRAMMAR = 'Ex3'
SRC = GRAMMAR + '.g4'
TESTS = os.path.join(DIR, 'tests')
sys.path.insert(0, DIR)   # so "CompiledFiles" is found even when run from another folder

# Ex 3: a language that only accepts float numbers.
# What each test file SHOULD do. This table is the language spec, written as examples.
EXPECTED = {
    '001.txt': ('ACCEPT', 'easy: ordinary float'),
    '002.txt': ('ACCEPT', 'easy: negative float'),
    '003.txt': ('ACCEPT', 'easy: leading zero'),
    '004.txt': ('REJECT', 'easy: integer: no point, no exponent'),
    '005.txt': ('REJECT', 'easy: not a number'),
    '006.txt': ('ACCEPT', 'hard: no digits before the point'),
    '007.txt': ('ACCEPT', 'hard: no digits after the point'),
    '008.txt': ('ACCEPT', 'hard: scientific notation, negative exponent'),
    '009.txt': ('ACCEPT', 'hard: exponent alone makes it a float'),
    '010.txt': ('REJECT', 'hard: a point with no digits on either side'),
    '011.txt': ('REJECT', "hard: two points: lexer splits it into '1.2' and '.3' -> parser sees 2 tokens"),
    '012.txt': ('REJECT', 'hard: exponent with no digits'),
    '013.txt': ('REJECT', 'hard: comma is not a decimal point'),
    '014.txt': ('REJECT', 'hard: two signs'),
}


def printUsage():
    print('python run.py gen             generate the lexer/parser from ' + SRC)
    print('python run.py test            run every file in tests/ and compare with EXPECTED')
    print('python run.py test 003.txt    run one file')


def printBreak():
    print('-' * 78)


def generateAntlr2Python():
    print('Antlr4 is running...')
    subprocess.run(['java', '-jar', ANTLR_JAR, '-o', CPL_Dest, '-no-listener',
                    '-Dlanguage=Python3', SRC], cwd=DIR)
    print('Generate successfully')


class Rejected(Exception):
    def __init__(self, phase, msg):
        super().__init__(msg)
        self.phase, self.msg = phase, msg


class RaiseOnError(ErrorListener):
    """The lab sample only PRINTS 'token recognition error' and keeps going,
    so a bad character is silently dropped. Raising here makes it a real reject."""
    def __init__(self, phase):
        self.phase = phase

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        raise Rejected(self.phase, f'line {line}:{column} {msg}')


def make_lexer(text):
    Lexer = getattr(importlib.import_module(f'{CPL_Dest}.{GRAMMAR}Lexer'), GRAMMAR + 'Lexer')
    lexer = Lexer(InputStream(text))
    lexer.removeErrorListeners()
    lexer.addErrorListener(RaiseOnError('lexer'))
    return lexer


def tokenize(text):
    """Lab 2 output: the token list, e.g.  ID('abc')  <EOF>"""
    lexer = make_lexer(text)
    tokens = []
    tok = lexer.nextToken()
    while tok.type != Token.EOF:
        tokens.append(f"{lexer.symbolicNames[tok.type]}('{show(tok.text)}')")
        tok = lexer.nextToken()
    tokens.append('<EOF>')
    return tokens


def accepts(text):
    """Raises Rejected if the input is not exactly one sentence of the language."""
    tokenize(text)                                  # 1) every character must belong to a token
    Parser = getattr(importlib.import_module(f'{CPL_Dest}.{GRAMMAR}Parser'), GRAMMAR + 'Parser')
    parser = Parser(CommonTokenStream(make_lexer(text)))
    parser.removeErrorListeners()
    parser.addErrorListener(RaiseOnError('parser'))
    parser.start()                                  # 2) start : <token> EOF ;


def show(text):
    return text.replace('\r', '\\r').replace('\n', '\\n').replace('\t', '\\t')


def read(filename):
    with open(os.path.join(TESTS, filename), encoding='utf-8', newline='') as f:
        return f.read()


def runOne(filename):
    text = read(filename)
    try:
        tokens = ' '.join(tokenize(text))
    except Rejected as r:
        tokens = '(lexer stopped)'
    try:
        accepts(text)
        got, why = 'ACCEPT', ''
    except Rejected as r:
        got, why = 'REJECT', f'{r.phase} error, {r.msg}'
    exp, note = EXPECTED.get(filename, ('?', ''))
    ok = got == exp
    print(f'{filename}  [{note}]')
    print(f'    input   : {show(text) if text else "(empty file)"}')
    print(f'    tokens  : {tokens}')
    print(f'    result  : {got}{"  (" + why + ")" if why else ""}')
    print(f'    expected: {exp}  ->  {"PASS" if ok else "FAIL"}')
    return ok


def runTest(only=None):
    print('Running testcases...')
    printBreak()
    files = [only] if only else sorted(f for f in os.listdir(TESTS) if f.endswith('.txt'))
    passed = sum(runOne(f) for f in files)
    printBreak()
    print(f'{passed}/{len(files)} passed')
    print('Run tests completely')
    return passed == len(files)


def main(argv):
    print('Complete jar file ANTLR  :  ' + str(ANTLR_JAR))
    if len(argv) < 1:
        printUsage()
    elif argv[0] == 'gen':
        generateAntlr2Python()
    elif argv[0] == 'test':
        ok = runTest(argv[1] if len(argv) > 1 else None)
        sys.exit(0 if ok else 1)
    else:
        printUsage()


if __name__ == '__main__':
    main(sys.argv[1:])
