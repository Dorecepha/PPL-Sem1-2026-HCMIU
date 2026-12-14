# Lab 08, Q.1: Trace AST generation for `3 + 5 * 2`

This folder is a copy of `Sample_Code` with **no changes to the sample files**
(Sample.g4, ASTGeneration.py, ASTUtils.py, CodeRunner.py, run.py, tests/testcase.txt).
Q.1 only asks to trace the given visitor, so nothing in it is modified.
The one added file is `trace_ast.py`.

    trace_ast.py   wraps every ASTGeneration visit method (a subclass, so
                   ASTGeneration.py stays as given) and prints the tokens,
                   the parse tree, the numbered visitor calls with what each
                   one returns, the AST, and the CodeRunner result.

## Running

    python run.py gen                 only if CompiledFiles/ is missing (needs the ANTLR 4.9.2 jar)
    python run.py test                the instructor's pipeline: "Input accepted", AST string, Result: 13
    python trace_ast.py               the full trace of tests/testcase.txt (3 + 5 * 2)
    python trace_ast.py "8 - 6 / 2"   trace any other expression

## Expected result

    This is ast string:  Prog(BinOp("+",Int(3),BinOp("*",Int(5),Int(2))))
    Result: 13

Visitor call order (12 calls, depth first, left child before right child):

     1 visitProgram    "3+5*2"
     2 visitExpression "3+5*2"   has expression child + Add  -> BinOp("+", ...)
     3 visitExpression "3"       single child, passes through
     4 visitTerm       "3"
     5 visitFactor     "3"
     6 visitInteger    "3"       -> Int(3)
     7 visitTerm       "5*2"     has term child + Mul       -> BinOp("*", ...)
     8 visitTerm       "5"
     9 visitFactor     "5"
    10 visitInteger    "5"       -> Int(5)
    11 visitFactor     "2"
    12 visitInteger    "2"       -> Int(2)

The report section (with diagrams) is in `../Report`.
