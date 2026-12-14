"""Check every Lab 6 exercise in one go (a helper, not part of the lab).

    python run_all.py               every test of every exercise, one line each
    python run_all.py 4             every test of Ex4, in detail
    python run_all.py 4 001.txt     one test, in detail (good for report screenshots)

Each ExN/run.py is the instructor's Sample run.py with only the names changed, so it
parses just tests/001.txt. This script parses every file in ExN/tests the same way
(start rule `program`, an input is rejected when the parser reports a syntax error)
and also prints the token sequence produced by the lexer, which the report asks for.
"""
import os, sys
from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener

DIR = os.path.dirname(os.path.abspath(__file__))

# What each test file SHOULD do.
EXPECTED = {
 3: {'001.txt': ('ACCEPT', 'the exercise example: capitalised first word + lowercase word'),
     '002.txt': ('ACCEPT', 'three lowercase words, joined left to right'),
     '003.txt': ('ACCEPT', 'three words, the first capitalised'),
     '004.txt': ('REJECT', 'only the first word may start with a capital (Llo is CAP)'),
     '005.txt': ('REJECT', "'+' with no word after it"),
     '006.txt': ('REJECT', "two words without '+'"),
     '007.txt': ('REJECT', "digit '1' is an ERROR_CHAR"),
     '008.txt': ('REJECT', "expression cannot start with '+'")},
 4: {'001.txt': ('ACCEPT', 'the exercise shape a + b * c - d / e: * and / bind tighter'),
     '002.txt': ('ACCEPT', 'left-to-right: (10 - 4) - 3'),
     '003.txt': ('ACCEPT', 'parentheses override precedence: ((2 + 3) * 4) / 5'),
     '004.txt': ('REJECT', 'operator after an operator, then the input ends'),
     '005.txt': ('REJECT', 'two operators in a row'),
     '006.txt': ('REJECT', 'operator with no right operand'),
     '007.txt': ('REJECT', 'unclosed parenthesis'),
     '008.txt': ('REJECT', "'^' is not supported (ERROR_CHAR)"),
     '009.txt': ('REJECT', 'two integers with no operator'),
     '010.txt': ('REJECT', 'empty input')},
}


class Collect(ErrorListener):
    def __init__(self):
        self.messages = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.messages.append(msg)


def load(n):
    sys.path.insert(0, os.path.join(DIR, f'Ex{n}'))
    sys.modules.pop('CompiledFiles', None)          # each ExN has its own CompiledFiles
    lexer = getattr(__import__(f'CompiledFiles.Ex{n}Lexer', fromlist=['x']), f'Ex{n}Lexer')
    parser = getattr(__import__(f'CompiledFiles.Ex{n}Parser', fromlist=['x']), f'Ex{n}Parser')
    sys.path.pop(0)
    return lexer, parser


def token_name(Parser, t):
    name = Parser.symbolicNames[t.type]             # the parser has the full name tables
    if name != '<INVALID>':
        return f"{name}('{show(t.text)}')"          # e.g. VERB('run')
    return Parser.literalNames[t.type]              # quoted words: 'Can', 'he', ...


def show(text):
    return text.replace('\r', '\\r').replace('\n', '\\n').replace('\t', '\\t')


def check(n, filename, Lexer, Parser):
    path = os.path.join(DIR, f'Ex{n}', 'tests', filename)
    with open(path, encoding='utf-8', newline='') as f:
        text = f.read()

    lexer = Lexer(FileStream(path))
    lexer.removeErrorListeners()
    tokens = [token_name(Parser, t) for t in lexer.getAllTokens()] + ['<EOF>']

    parser = Parser(CommonTokenStream(Lexer(FileStream(path))))
    parser.removeErrorListeners()
    errors = Collect()
    parser.addErrorListener(errors)
    tree = parser.program()
    got = 'REJECT' if errors.messages else 'ACCEPT'
    return text, tokens, tree.toStringTree(recog=parser), got, errors.messages


def main(argv):
    exercises = [int(argv[0])] if argv else sorted(
        int(d[2:]) for d in os.listdir(DIR) if d.startswith('Ex') and d[2:].isdigit())
    detail = len(argv) >= 1
    for n in exercises:
        Lexer, Parser = load(n)
        table = EXPECTED.get(n, {})
        files = [argv[1]] if len(argv) > 1 else sorted(
            f for f in os.listdir(os.path.join(DIR, f'Ex{n}', 'tests')) if f.endswith('.txt'))
        passed = 0
        for filename in files:
            text, tokens, tree, got, errs = check(n, filename, Lexer, Parser)
            exp, note = table.get(filename, ('?', ''))
            passed += got == exp
            mark = 'PASS' if got == exp else 'FAIL'
            if detail:
                print(f'Ex{n} {filename}  [{note}]')
                print(f'    input   : {show(text)}')
                print(f'    tokens  : {" ".join(tokens)}')
                print(f'    tree    : {tree}')
                print(f'    result  : {got}' + (f'  (Input rejected: {errs[0]})' if errs else ''))
                print(f'    expected: {exp}  ->  {mark}')
            elif got != exp:
                print(f'  Ex{n} {filename}: got {got}, expected {exp}  ({note})  {" ".join(tokens)}')
        print(f'Ex{n}: {passed}/{len(files)} passed')


if __name__ == '__main__':
    main(sys.argv[1:])
