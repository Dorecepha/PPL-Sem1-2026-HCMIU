grammar Ex3;

// Exercise 3: a language that only accepts float numbers.
// A float needs a decimal point or an exponent (like C/Java/Python float literals):
//   3.14   -2.5   .5   7.   1.5e10   6.02E-23   1e5
// A plain integer such as 123 is NOT a float.
// Constraint: exactly ONE token (WORD). Everything the language needs is written
// inside that single lexer rule; the parser only checks "one WORD, then end of input".

// Parser rule: the whole input must be exactly one float
start : WORD EOF ;

// Lexer rule: optional sign, then
//   (a) digits '.' digits?  or  '.' digits     followed by an optional exponent, or
//   (b) digits with a mandatory exponent
WORD : [+-]? ( [0-9]+ '.' [0-9]* | '.' [0-9]+ ) ( [eE] [+-]? [0-9]+ )?
     | [+-]? [0-9]+ [eE] [+-]? [0-9]+
     ;

// Skip spaces, tabs, newlines around the number
WS : [ \t\r\n]+ -> skip ;
