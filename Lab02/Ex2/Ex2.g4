grammar Ex2;

// Exercise 2: identifiers start with an uppercase letter, followed by letters or digits.
// Constraint: exactly ONE token (ID). Everything the language needs is written
// inside that single lexer rule; the parser only checks "one ID, then end of input".

// Parser rule: the whole input must be exactly one identifier
start : ID EOF ;

// Lexer rule: one uppercase letter, then any letters (lower/upper) or digits
ID : [A-Z] [a-zA-Z0-9]* ;

// Skip spaces, tabs, newlines around the identifier
WS : [ \t\r\n]+ -> skip ;
