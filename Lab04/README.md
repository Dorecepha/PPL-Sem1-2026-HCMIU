# Lab 04: Parse Tree (Part 2)

`Sample_Lab4/` is the instructor's sample, left untouched.

    Ex1/Ex1.g4          the grammar (send message to a list of receivers)
    Ex1/run.py, tests/  001-005 accepted, 006-015 rejected
    Ex3/Ex3.g4          the grammar (task-status DSL)
    Ex3/run.py          the Sample's run.py, only the names changed (Sample -> Ex3)
    Ex3/tests/*.txt     test inputs (001-005 accepted, 006-019 rejected)
    run_all.py          helper: runs every test, prints tokens + tree + PASS/FAIL

## Running (same for Ex1 and Ex3)

    cd Ex3                       (or cd Ex1)
    python run.py gen            generates CompiledFiles/ (do this first)
    python run.py test           tokens, parse tree, "Input accepted" / "Input rejected" for tests/001.txt

    To pick another test, change  filename = '001.txt'  in run.py.

    cd ..
    python run_all.py            PASS/FAIL summary of every test
    python run_all.py 1          every Ex1 test in detail
    python run_all.py 3          every Ex3 test in detail
    python run_all.py 3 011.txt  one test (good for report screenshots)

## Ex1 grammar design (for the report)

    program   : command EOF ;
    command   : action 'message to' receivers ;
    action    : ('send' | 'recall') ;
    receivers : NAME
              | NAME 'and' NAME
              | NAME (',' NAME)+ ',' 'and' NAME ;

- Extends the Sample: `command` and `action` are the Sample's rules unchanged;
  `SOMEONE : [a-z]+` became `NAME : [A-Z][a-z]+` and `receivers` replaces it in `command`.
- **Parser rules**: `program`, `command`, `action`, `receivers`.
  **Lexer rules**: `NAME`, `WORD`, `WS`, `ERROR_CHAR` (+ the quoted tokens).
- `receivers` has three alternatives: one name / two names joined by `and` /
  three or more names separated by commas, with `, and` before the last one
  (`Tom, Anna, and Ben`; the instructor wants the comma before `and`, so
  `Tom, Anna and Ben` is rejected). Two names take no comma: `Tom and Anna`.
- `(',' NAME)+` (one or more), not `*`: with `*`, `Tom, and Ben` would be accepted.
- `WORD`, `ERROR_CHAR` and `EOF` do the same job as in Ex3 below.
- Note: run.py prints tokens joined with commas, so the ',' token shows up as `,,,`
  in `send,message to,Tom,,,Anna,,,and,Ben,<EOF>`.

## Ex3 grammar design (for the report)

    program : command EOF ;
    command : SENDER action 'task' TASK_ID 'to' status ;
    action  : ('updated' | 'changed' | 'modified') ;
    status  : ('completed' | 'in-progress' | 'pending' | 'canceled') ;

- **Parser rules** (lowercase): `program`, `command`, `action`, `status`.
  Same style as the Sample (`action: ('send'|'recall');`), so the parse tree has an
  `action` node and a `status` node.
- **Lexer rules** (uppercase): `SENDER`, `TASK_ID`, `NUMBER`, `WORD`, `WS`, `ERROR_CHAR`.
  The quoted words (`'task'`, `'to'`, the actions, the statuses) are also tokens:
  ANTLR creates them automatically and places them *before* every named lexer rule.
- `SENDER : [A-Z][a-z]+` = a capitalized word (same idea as the receiver names in Ex1).
- `TASK_ID : [0-9][0-9][0-9]` = exactly three digits.
- **Longest match** makes the "exactly 3 digits" check work: `NUMBER : [0-9]+` matches
  `9821` (4 chars), longer than `TASK_ID`'s `982` (3 chars), so `9821` becomes one NUMBER
  and is rejected. On `982` both match 3 chars; `TASK_ID` is written first, so it wins.
- `WORD : [a-zA-Z]+` catches any other word (`john`, `deleted`, `done`) as one token,
  so the parser rejects it with a clear message. `updated`, `in-progress` etc. win over
  WORD because ANTLR's quoted tokens come first; `updatedx` is longer, so it is a WORD.
- `ERROR_CHAR : .` (last rule) turns any other character (`!`, `.`) into a token. Without
  it the lexer would only print "token recognition error", *skip* the character, and the
  parser would still accept the sentence (run.py only catches parser errors).
- **`EOF` in `program`** (the Sample has none): without it the parser stops after the
  status and ignores the rest, so `John modified task 982 to pending today` would be
  accepted. With `EOF`, the whole input must be exactly one command.
- `'task'` and `'to'` are separate tokens (the Sample's `'message to'` is one token
  containing one space), so any amount of spaces/newlines between words is fine.
