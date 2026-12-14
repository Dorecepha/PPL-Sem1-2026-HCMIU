"""Exercise 8: the regular-expression form of the languages.

Each regex below describes the same language as the single token in ExN.g4.
This script runs every regex on the test files of Ex1..Ex7 and checks it gives
the same ACCEPT/REJECT verdict as the expected table (Ex1-Ex4: in their run.py,
Ex5-Ex7: in run_all.py).

    python regex_check.py
"""
import os, re, ast

LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

REGEX = {
    1: r'[a-z][a-zA-Z0-9]*',
    2: r'[A-Z][a-zA-Z0-9]*',
    3: r'[+-]?([0-9]+\.[0-9]*|\.[0-9]+)([eE][+-]?[0-9]+)?|[+-]?[0-9]+[eE][+-]?[0-9]+',
    4: r'abc[abdez]*',
    5: r'hello[a-z]+!',
    6: r'(Do(es)?|Are|Is)[a-z]+\?',
    7: r'[a-z][a-z]+[a-z0-9]*(_ok|_fail|_maybe)',
}


def read_dict(path, name):
    # read a  NAME = {...}  literal from a .py file without running it (no antlr4 needed)
    tree = ast.parse(open(path, encoding='utf-8').read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and node.targets[0].id == name:
            return ast.literal_eval(node.value)


def expected_table(n):
    if n <= 4:   # Ex1-Ex4 keep their table in run.py
        return read_dict(os.path.join(LAB, f'Ex{n}', 'run.py'), 'EXPECTED')
    # Ex5-Ex7 use the Example's run.py, so their table lives in run_all.py
    return read_dict(os.path.join(LAB, 'run_all.py'), 'EXPECTED_SAMPLE_STYLE')[n]


def main():
    total = agree = 0
    for n, rx in REGEX.items():
        table = expected_table(n)
        ok_here = 0
        for name, (exp, note) in sorted(table.items()):
            with open(os.path.join(LAB, f'Ex{n}', 'tests', name), encoding='utf-8', newline='') as f:
                text = f.read()
            # WS is skipped around the token, so strip it before matching the whole string
            got = 'ACCEPT' if re.fullmatch(rx, text.strip(' \t\r\n')) else 'REJECT'
            total += 1
            if got == exp:
                agree += 1
                ok_here += 1
            else:
                print(f'  Ex{n} {name}: regex says {got}, expected {exp}  ({note})')
        print(f'Ex{n}  {rx}\n      {ok_here}/{len(table)} tests agree')
    print(f'\n{agree}/{total} verdicts agree with the ANTLR grammars')


if __name__ == '__main__':
    main()
