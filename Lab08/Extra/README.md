# Lab 08 extra: negative numbers and assignment

The instructor's follow-up questions, built on top of Q.2 (with ^). Not part of the report.
Run exactly like the sample:  python run.py gen  (CompiledFiles/ is already generated, ANTLR 4.9.2)  then  python run.py test
Change tests/testcase.txt to try other inputs (copies are in tests/more/).

| Input                         | AST                                                                  | Result       |
|-------------------------------|----------------------------------------------------------------------|--------------|
| -5 + 3                        | Prog(BinOp("+",UnaryOp("-",Int(5)),Int(3)))                          | -2           |
| x = 5 + 3 * 4  (newline)  x   | Prog(Assign(x,BinOp("+",Int(5),BinOp("*",Int(3),Int(4)))),Var(x))    | x = 17, 17   |
| 5 - -3                        | Prog(BinOp("-",Int(5),UnaryOp("-",Int(3))))                          | 8            |
| -2 ^ 2                        | Prog(UnaryOp("-",BinOp("^",Int(2),Int(2))))                          | -4           |
| 2 ^ -1                        | Prog(BinOp("^",Int(2),UnaryOp("-",Int(1))))                          | 0.5          |

What changed compared with the sample (+ the ^ from Q.2):
- Sample.g4: program is now  statement+ EOF ; a statement is  Identifier '=' expression  or an expression;
  new rule  unary: Sub unary | power  between term and power; factor may be an Identifier; new tokens Assign, Identifier.
- ASTUtils.py: new nodes UnaryOp(op, operand), Var(name), Assign(name, value).
- ASTGeneration.py: visitProgram visits every statement; new visitStatement, visitUnary; visitPower, visitFactor extended.
- CodeRunner.py: keeps a dict env of variables; visitAssign stores and prints "x = 17", visitVar reads, visitUnaryOp negates.

Why the minus is handled in the parser and not in the lexer (Integer: '-'?[0-9]+):
with a lexer rule, "5 -3" would lex as Integer(5) Integer(-3) and be rejected; as a parser rule,
"5 -3" is still 5 - 3 = 2, and "5 - -3" = 8 also works.
Precedence: -2 ^ 2 = -(2 ^ 2) = -4, the usual math convention, because ^ is below unary.
