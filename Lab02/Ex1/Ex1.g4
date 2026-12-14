grammar Ex1;

// Exercise 1: identifiers start with a lowercase letter, followed by letters or digits.
// Constraint: exactly ONE token (ID). Everything the language needs is written
// inside that single lexer rule; the parser only checks "one ID, then end of input".

// Parser rule: the whole input must be exactly one identifier
start : ID EOF ;

// Lexer rule: one lowercase letter, then any letters (lower/upper) or digits
ID : [a-z] [a-zA-Z0-9]* ;

// Skip spaces, tabs, newlines around the identifier
WS : [ \t\r\n]+ -> skip ;
