"""Check every Lab 4 exercise in one go (a helper, not part of the lab).

    python run_all.py               every test of every exercise, one line each
    python run_all.py 3             every test of Ex3, in detail
    python run_all.py 3 008.txt     one test, in detail (good for report screenshots)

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
 1: {'001.txt': ('ACCEPT', 'three names: commas, then ", and" before the last one'),
     '002.txt': ('ACCEPT', 'one receiver'),
     '003.txt': ('ACCEPT', 'two receivers joined by "and", action "recall"'),
     '004.txt': ('ACCEPT', 'four receivers'),
     '005.txt': ('REJECT', 'comma before "and" is required with 3+ names'),
     '006.txt': ('REJECT', 'name must start with an uppercase letter ("tom" is a WORD)'),
     '007.txt': ('REJECT', 'rest of the name must be lowercase ("TOM" is a WORD)'),
     '008.txt': ('REJECT', 'last name is not preceded by "and"'),
     '009.txt': ('REJECT', 'two names with no separator (EOF expected)'),
     '010.txt': ('REJECT', '"and" may appear only once, before the last name'),
     '011.txt': ('REJECT', 'two names must be joined by "and" only, not ", and"'),
     '012.txt': ('REJECT', 'nothing after "and"'),
     '013.txt': ('REJECT', '"delete" is not an action (WORD)'),
     '014.txt': ('REJECT', "'!' is an ERROR_CHAR (EOF expected)"),
     '015.txt': ('REJECT', 'only one action ("send and recall" is not in the spec)')},
 3: {'001.txt': ('ACCEPT', 'the sample input from the exercise'),
     '002.txt': ('ACCEPT', 'action "updated", status "completed", ID with leading zeros'),
     '003.txt': ('ACCEPT', 'action "changed", status "in-progress" (hyphen is part of the keyword)'),
     '004.txt': ('ACCEPT', 'status "canceled"'),
     '005.txt': ('ACCEPT', 'extra spaces and newlines are skipped by WS'),
     '006.txt': ('REJECT', 'sender must be capitalized ("john" is a WORD)'),
     '007.txt': ('REJECT', 'sender must be capitalized, not all caps ("JOHN" is a WORD)'),
     '008.txt': ('REJECT', '"deleted" is not an action keyword (WORD)'),
     '009.txt': ('REJECT', 'action keywords are case-sensitive ("Modified" is a SENDER)'),
     '010.txt': ('REJECT', 'task ID with 2 digits (NUMBER, not TASK_ID)'),
     '011.txt': ('REJECT', 'longest match: "9821" is one NUMBER, not TASK_ID "982" + "1"'),
     '012.txt': ('REJECT', 'task ID must be digits only ("98" NUMBER + "a" WORD)'),
     '013.txt': ('REJECT', '"done" is not a task status (WORD)'),
     '014.txt': ('REJECT', '"in progress" without the hyphen is two WORDs'),
     '015.txt': ('REJECT', "missing keyword 'to'"),
     '016.txt': ('REJECT', "missing keyword 'task'"),
     '017.txt': ('REJECT', 'extra word after the status (EOF expected)'),
     '018.txt': ('REJECT', "'!' is an ERROR_CHAR (EOF expected)"),
     '019.txt': ('REJECT', 'missing sender name')},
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
