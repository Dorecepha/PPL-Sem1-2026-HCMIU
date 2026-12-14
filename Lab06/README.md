# Lab 06: Parser with Precedence and Associativity

Exercises 3 and 4 (Ex1–Ex2 are done by the teammate).

    Ex3/Ex3.g4          the grammar (string concatenation with '+')
    Ex3/run.py, tests/  001-003 accepted, 004-008 rejected
    Ex4/Ex4.g4          the grammar (+ - * / on integers, with brackets)
    Ex4/run.py          the Sample run.py (from Lab 4), only the names changed (Sample -> Ex4)
    Ex4/tests/*.txt     001-003 accepted, 004-010 rejected
    run_all.py          helper: runs every test, prints tokens + tree + PASS/FAIL

## Running

    cd Ex4
    python run.py gen            generates CompiledFiles/ (do this first)
    python run.py test           tokens, parse tree, "Input accepted" / "Input rejected" for tests/001.txt
    (change  filename = '001.txt'  in run.py to pick another test)

    cd ..
    python run_all.py            PASS/FAIL summary
    python run_all.py 4          every Ex4 test in detail
    python run_all.py 4 001.txt  one test (good for report screenshots)

## Ex3 grammar design (for the report)

    program : expr EOF ;
    expr    : expr PLUS LOWER | first ;
    first   : CAP | LOWER ;

- Parser rules: `program`, `expr`, `first`. Lexer rules: `PLUS`, `CAP`, `LOWER`, `WS`, `ERROR_CHAR`.
- `CAP : [A-Z][a-z]*` (word starting with a capital) and `LOWER : [a-z]+` (all lowercase) are
  **disjoint**: no word matches both, so the lexer's tie-break never decides. Only the first word
  may be capitalised (`first : CAP | LOWER`); after `+` only `LOWER` is allowed.
- The earlier version `WORD1 : [A-Z]?[a-z]+` / `WORD2 : [a-z]+` overlapped: a lowercase word matches
  both with the same length, the first-listed rule (WORD1) wins, so WORD2 was never produced and
  every input with '+' was rejected.
- Order: `expr PLUS LOWER` is left-recursive, so `a + b + c` is `(a + b) + c`: strings are joined
  left to right, keeping the written order (concatenation is not commutative).
- Expected tree for 002 (`a + b + c`):
  `(program (expr (expr (expr (first a)) + b) + c) <EOF>)`
- Expected tree for 003 (`Good + morning + sir`, the one drawn in the report):
  `(program (expr (expr (expr (first Good)) + morning) + sir) <EOF>)`

## Ex4 grammar design (for the report)

    program : expr EOF ;
    expr    : expr (ADD | SUB) term   | term ;
    term    : term (MUL | DIV) factor | factor ;
    factor  : INT | LPAREN expr RPAREN ;

- **Parser rules** (lowercase): `program`, `expr`, `term`, `factor`.
  **Lexer rules** (uppercase): `ADD`, `SUB`, `MUL`, `DIV`, `LPAREN`, `RPAREN`, `INT`, `WS`, `ERROR_CHAR`.
  Every operator is its own named token, so no constants appear inside the parser rules.

### How the order of calculation is controlled

1. **Precedence = one rule per level.** `expr` handles `+ -`, `term` handles `* /`,
   `factor` handles numbers and brackets. A `term` can never contain a bare `+` or `-`,
   so in `1 + 2 * 3` the parser must build `2 * 3` as one `term` first, and only then
   join it to `1` with `+`. The deeper the rule, the tighter its operators bind:
   `* /` sit lower in the parse tree than `+ -`, so they are evaluated first.
2. **Same level = one alternative.** `ADD | SUB` share one alternative (and `MUL | DIV`
   another), so `+` and `-` have equal precedence, and so do `*` and `/`.
3. **Left-to-right = left recursion.** `expr : expr (ADD | SUB) term` repeats on the
   left, so the tree grows to the left: `10 - 4 - 3` is `(10 - 4) - 3 = 3`, not
   `10 - (4 - 3) = 9`. Same for `term` with `*` and `/` (`8 / 4 / 2` = `(8 / 4) / 2`).
4. **Brackets override precedence.** `factor : LPAREN expr RPAREN` restarts at the
   lowest level inside brackets, so `(2 + 3) * 4` adds first.
5. This is the lecture's unambiguous grammar `E → E + T | T`, `T → T * F | F`,
   `F → (E) | a`, written in ANTLR. The ambiguous `expr : expr (ADD|SUB|MUL|DIV) expr`
   would give all four operators the same precedence and read `1 + 2 * 3` as `(1 + 2) * 3`.

Applied to the exercise's `a + b * c - d / e`, the grammar gives
`(a + (b * c)) - (d / e)`. With test 001, `1 + 2 * 3 - 8 / 4` = `(1 + 6) - 2` = 5.

- `EOF` in `program`: without it the parser stops at the first complete expression and
  ignores the rest (`1 2 + 3` would be accepted as `1`).
- `ERROR_CHAR : .` (last rule) turns unsupported characters such as `^` into a token,
  so the parser rejects them. Without it the lexer would only print "token recognition
  error" and skip the character (run.py only catches parser errors), so `2 ^` would be
  wrongly accepted as `2`.

### Tests

| File | Input | Expected | Why |
|---|---|---|---|
| 001 | `1 + 2 * 3 - 8 / 4` | accept | exercise shape; `*` and `/` first |
| 002 | `10 - 4 - 3` | accept | left to right: `(10 - 4) - 3` |
| 003 | `(2 + 3) * 4 / 5` | accept | brackets override precedence |
| 004 | `42 + -` | reject | operator after an operator, input ends |
| 005 | `1 + * 2` | reject | two operators in a row |
| 006 | `3 * 4 -` | reject | missing right operand |
| 007 | `(1 + 2` | reject | unclosed bracket |
| 008 | `2 ^ 3` | reject | `^` not supported (ERROR_CHAR) |
| 009 | `1 2 + 3` | reject | missing operator (EOF expected after `1`) |
| 010 | (empty) | reject | no expression |

### Expected parse tree for 001 (to draw by hand)

    (program (expr (expr (expr (term (factor 1))) + (term (term (factor 2)) * (factor 3))) - (term (term (factor 8)) / (factor 4))) <EOF>)
