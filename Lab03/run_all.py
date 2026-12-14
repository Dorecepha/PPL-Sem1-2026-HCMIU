"""Check every Lab 3 exercise in one go (a helper, not part of the lab).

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

# What each test file SHOULD do. Add Ex1/Ex2 here when their folders exist.
EXPECTED = {
 3: {'001.txt': ('ACCEPT', 'keyword + pronoun + verb'),
     '002.txt': ('ACCEPT', 'keyword + pronoun + verb'),
     '003.txt': ('ACCEPT', 'no pronoun: the pronoun is optional (an Ex2 sentence)'),
     '004.txt': ('ACCEPT', 'pronoun "they", verb "play"'),
     '005.txt': ('REJECT', '"you" is not in the pronoun list (WORD)'),
     '006.txt': ('REJECT', "missing '?'"),
     '007.txt': ('REJECT', 'two pronouns'),
     '008.txt': ('REJECT', 'a pronoun is not a verb, so the verb is missing'),
     '009.txt': ('REJECT', 'must start with Can/Could/Should/Would'),
     '010.txt': ('REJECT', '"fly" is not in the verb list (WORD)'),
     '011.txt': ('REJECT', 'longest match: "running" is one WORD, not VERB "run" + "ning"'),
     '012.txt': ('REJECT', 'verb must be lowercase ("Run" is a WORD)'),
     '013.txt': ('REJECT', 'keywords are case-sensitive ("can" is a WORD)'),
     '014.txt': ('ACCEPT', "newlines and a space before '?' are skipped by WS"),
     '015.txt': ('ACCEPT', 'verb "study" from the list'),
     '016.txt': ('ACCEPT', 'verb "work" from the list'),
     '017.txt': ('REJECT', '"worked" is one WORD, not VERB "work" + "ed"')},
 4: {'001.txt': ('ACCEPT', 'phrase "wake up"'),
     '002.txt': ('ACCEPT', 'phrase "log in"'),
     '003.txt': ('ACCEPT', 'phrase "check out"'),
     '004.txt': ('ACCEPT', 'one-word verb (an Ex3 sentence) still works'),
     '005.txt': ('ACCEPT', 'phrase without a pronoun'),
     '006.txt': ('REJECT', '"wake" alone is not in the verb list, only the phrase "wake up"'),
     '007.txt': ('REJECT', '"log out" is not a predefined phrase'),
     '008.txt': ('REJECT', '"check in" is not a predefined phrase'),
     '009.txt': ('REJECT', 'words of the phrase in the wrong order'),
     '010.txt': ('REJECT', 'extra word after the phrase'),
     '011.txt': ('REJECT', "missing '?'"),
     '012.txt': ('REJECT', '"wakeup" without a space is one WORD'),
     '013.txt': ('ACCEPT', 'several spaces between the two words'),
     '014.txt': ('REJECT', 'phrase must be lowercase ("Wake" is a WORD)'),
     '015.txt': ('REJECT', '"wake out" is not a predefined phrase'),
     '016.txt': ('REJECT', '"run up" is not a predefined phrase')},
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
