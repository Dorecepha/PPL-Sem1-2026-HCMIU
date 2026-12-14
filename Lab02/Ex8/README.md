# Exercise 8: regular expressions

Picked **Exercise 3** (float numbers) and **Exercise 7** (_ok / _fail / _maybe).

Notation: `|` = or, `*` = zero or more, `+` = one or more, `?` = optional.

## Exercise 3

    digit = 0 | 1 | ... | 9
    float = digit+ . digit+

As written in the grammar: `[0-9]+'.'[0-9]+`

## Exercise 7

    letter = a | b | ... | z
    digit  = 0 | 1 | ... | 9
    word   = letter letter+ (letter | digit)* (_ok | _fail | _maybe)

As written in the grammar: `[a-z][a-z]+[a-z0-9]*('_ok'|'_fail'|'_maybe')`

`python regex_check.py` runs each exercise's regex over its test files and checks it
agrees with the expected verdicts.
