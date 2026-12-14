# Lab 03: Parser

One folder per exercise. `Sample/` is the sample from the lab, left untouched.

    ExN/ExN.g4          the grammar: parser rules + lexer rules
    ExN/run.py          the Sample's run.py, only the names changed (Sample -> ExN)
    ExN/tests/*.txt     test inputs
    ExN/CompiledFiles/  already generated with ANTLR 4.9.2
    run_all.py          helper: runs every test and prints the lexer's tokens

Ex1 and Ex2 are not here yet. Ex3 contains Ex2's rules (keyword + verb + '?'),
so if Ex2 is written differently, keep Ex3/Ex4 in line with it.

## Running

    cd Ex3
    python run.py gen            (only needed if you edit Ex3.g4)
    python run.py test           parses tests/001.txt, like the Sample

    To pick another test, change  filename = '001.txt'  in run.py.
    Accepted = only the parse tree is printed.
    Rejected = an "Input rejected: ..." line appears.

    python run_all.py            every test of every exercise, PASS/FAIL summary
    python run_all.py 3          every Ex3 test: input, tokens, tree, result
    python run_all.py 4 007.txt  one test (good for report screenshots)

The report asks for the token sequence of each test. run.py (the Sample) only prints
the parse tree, so take the tokens from `run_all.py`, e.g.

    input   : Can he run?
    tokens  : 'Can' 'he' VERB('run') M('?') <EOF>

## Grammar design (worth one line each in the report)

Same style as the instructor's compiled Sample: one flat `sentence` parser rule,
and each group of words is an uppercase lexer rule.

- **Parser vs lexer rules**: parser rules start lowercase (`program`, `sentence`),
  lexer rules start uppercase (`KEY`, `PRONOUN`, `PHRASE`, `VERB`, `M`, `WS`).
- **Rule order**: when two lexer rules match text of the same length, the rule written
  first wins. `KEY`, `PRONOUN`, `PHRASE` come before `VERB`, so `he` is a PRONOUN, not a VERB
  (the Sample does the same: ID3 `'happy'|'good'|'hot'` is listed before ID2 `[a-z]+`).
- **Longest match**: the lexer takes the longest text it can. `shed` is one VERB
  (not `she` + `d`), `wakeup` is one VERB.
- **Optional parts belong in the parser rule** (`PRONOUN?`), never inside a lexer rule:
  a token cannot be "nothing", and ANTLR warns "lexer rule can match the empty string".
- The Sample's `iden: [a-z]+ ;` is a parser rule using a character set, which ANTLR
  does not allow (the Sample.g4 as given does not compile). `[a-z]+` must be a lexer rule.
- Ex4: `PHRASE` is one token that includes the space(s): `'wake' ' '+ 'up'`.
  Longest match does the rest: `wake up` is a PHRASE (7 characters beats VERB `wake`),
  while `wake` alone is still a VERB, so every Ex3 sentence still works (`Can he wake?`).
- Ex4: only the three listed pairs are phrases (`log out`, `check in`, `run up` are
  two VERBs -> rejected). The words must be on one line, separated by spaces.
- No `EOF` in `program` (as in the Sample), so anything after the first sentence is ignored.
