"""Check every exercise in one go:  python run_all.py   (a helper, not part of the lab)

Ex1-Ex4: runs  python ExN/run.py test  (those run.py files compare against their own table).
Ex5-Ex7: their run.py is the instructor's Example, which only lexes 001.txt. So this script
         lexes every test file itself, the same way, and calls it ACCEPT when the lexer
         gives exactly one ID token and no "token recognition error".
"""
import os, sys, subprocess
from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener

DIR = os.path.dirname(os.path.abspath(__file__))

# Expected verdicts for the Example-style exercises (Ex5-Ex7)
EXPECTED_SAMPLE_STYLE = {5: {'001.txt': ('ACCEPT', 'easy: basic sentence'),
     '002.txt': ('ACCEPT', "easy: long lowercase name (it may repeat 'hello')"),
     '003.txt': ('REJECT', "easy: missing '!'"),
     '004.txt': ('REJECT', 'easy: wrong keyword'),
     '005.txt': ('REJECT', 'easy: keyword is case-sensitive'),
     '006.txt': ('ACCEPT', 'hard: shortest name, one letter'),
     '007.txt': ('ACCEPT', "hard: the name may spell 'hello'"),
     '008.txt': ('REJECT', 'hard: no name ([a-z]+ needs at least one letter)'),
     '009.txt': ('REJECT', 'hard: spaces are not allowed inside'),
     '010.txt': ('REJECT', 'hard: name must be lowercase'),
     '011.txt': ('REJECT', 'hard: digit in the name'),
     '012.txt': ('REJECT', "hard: extra '!' after the sentence"),
     '013.txt': ('ACCEPT', 'hard: trailing newline is skipped by WS'),
     '014.txt': ('REJECT', 'hard: keyword only'),
     '015.txt': ('REJECT', "hard: '_' is not a lowercase letter")},
 6: {'001.txt': ('ACCEPT', "easy: keyword 'Do'"),
     '002.txt': ('ACCEPT', "easy: keyword 'Does'"),
     '003.txt': ('REJECT', "easy: 'Did' is not a keyword"),
     '004.txt': ('ACCEPT', "easy: keyword 'Is'"),
     '005.txt': ('REJECT', "easy: missing '?'"),
     '006.txt': ('REJECT', "easy: 'Can' is not a keyword"),
     '007.txt': ('ACCEPT', "hard: read as keyword 'Do' + name 'es'"),
     '008.txt': ('REJECT', 'hard: no name'),
     '009.txt': ('REJECT', 'hard: no name'),
     '010.txt': ('REJECT', 'hard: keywords are case-sensitive'),
     '011.txt': ('REJECT', 'hard: name must be lowercase'),
     '012.txt': ('REJECT', 'hard: spaces are not allowed inside'),
     '013.txt': ('REJECT', "hard: extra '?'"),
     '014.txt': ('REJECT', 'hard: second keyword has an uppercase letter'),
     '015.txt': ('ACCEPT', 'hard: trailing newline is skipped by WS'),
     '016.txt': ('REJECT', 'hard: digit instead of a name')},
 7: {'001.txt': ('ACCEPT', "easy: letters + '_ok'"),
     '002.txt': ('ACCEPT', "easy: letters and a digit, ends with '_fail'"),
     '003.txt': ('REJECT', "easy: missing '_' before 'maybe'"),
     '004.txt': ('REJECT', "easy: missing '_' before the ending"),
     '005.txt': ('REJECT', 'easy: only one letter before the digit'),
     '006.txt': ('ACCEPT', 'hard: shortest word, 2 letters + ending'),
     '007.txt': ('ACCEPT', 'hard: digits right after the two letters'),
     '008.txt': ('ACCEPT', 'hard: letters and digits mixed in the middle'),
     '009.txt': ('ACCEPT', "hard: 'ok' without '_' is just letters in the middle"),
     '010.txt': ('REJECT', 'hard: only one starting letter'),
     '011.txt': ('REJECT', "hard: '_' with no ending word"),
     '012.txt': ('REJECT', 'hard: starts with digits'),
     '013.txt': ('REJECT', 'hard: ending is case-sensitive'),
     '014.txt': ('REJECT', 'hard: something after the ending'),
     '015.txt': ('REJECT', "hard: '_' is only allowed in the ending")}}


class CountErrors(ErrorListener):
    def __init__(self):
        self.errors = 0

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.errors += 1


def verdict(n, filename):
    sys.path.insert(0, os.path.join(DIR, f'Ex{n}'))
    module = __import__(f'CompiledFiles.Ex{n}Lexer', fromlist=[f'Ex{n}Lexer'])
    sys.path.pop(0)
    sys.modules.pop('CompiledFiles', None)          # each ExN has its own CompiledFiles
    lexer = getattr(module, f'Ex{n}Lexer')(FileStream(os.path.join(DIR, f'Ex{n}', 'tests', filename)))
    lexer.removeErrorListeners()
    listener = CountErrors()
    lexer.addErrorListener(listener)
    tokens = []
    token = lexer.nextToken()
    while token.type != Token.EOF:
        tokens.append(token.text)
        token = lexer.nextToken()
    ok = listener.errors == 0 and len(tokens) == 1
    return ('ACCEPT' if ok else 'REJECT'), ','.join(tokens + ['<EOF>'])


def main():
    for n in range(1, 5):
        out = subprocess.run([sys.executable, os.path.join(DIR, f'Ex{n}', 'run.py'), 'test'],
                             capture_output=True, text=True)
        summary = [l for l in out.stdout.splitlines() if l.endswith('passed')]
        print(f'Ex{n}: ' + (summary[0] if summary else 'ERROR\n' + out.stderr))
    for n, table in EXPECTED_SAMPLE_STYLE.items():
        passed = 0
        for filename, (exp, note) in table.items():
            got, tokens = verdict(n, filename)
            passed += got == exp
            if got != exp:
                print(f'  Ex{n} {filename}: got {got}, expected {exp}  ({note})  tokens: {tokens}')
        print(f'Ex{n}: {passed}/{len(table)} passed')
    out = subprocess.run([sys.executable, os.path.join(DIR, 'Ex8', 'regex_check.py')],
                         capture_output=True, text=True)
    print('Ex8: ' + (out.stdout.strip().splitlines() or ['ERROR ' + out.stderr])[-1])


if __name__ == '__main__':
    main()
