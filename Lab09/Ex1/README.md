# Lab 09: trace `max((5+2), 3, (9-11-5))`

This folder is a copy of `Sample_Function_Call` with **no changes to the sample files**
(Sample.g4, ASTGeneration.py, ASTUtils.py, CodeRunner.py, run.py, tests/testcase.txt).
The lab only asks to trace and explain the given code, so nothing is modified.
The one added file is `trace_run.py`.

    trace_run.py   subclasses ASTGeneration and CodeRunner (the originals stay as given)
                   and prints the tokens, the parse tree, every visit call of both
                   visitors in call order with what it returns, the AST and the result.

## Running

    python run.py test                     the instructor's pipeline, ends with "Result: 7"
    python trace_run.py                    full trace of tests/testcase.txt
    python trace_run.py "min(4, 2*3)"      trace any other input

## Expected result

    This is ast string:  Prog(FuncCall("max", [Parens(expr=BinOp(op='+', ...)), Int(value=3), Parens(...)]))
    Result: 7

    max(5+2, 3, (9-11)-5) = max(7, 3, -7) = 7

The report (with diagrams) is in `../Report`.
