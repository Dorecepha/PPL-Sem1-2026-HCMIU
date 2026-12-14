grammar Ex4;

// Exercise 4: identifiers made only of "a", "b", "d", "e", "z",
//             must start with "abc", followed by the allowed alphabet.
// Note: 'c' is NOT in the alphabet; it may appear only inside the fixed prefix "abc".
// Constraint: exactly ONE token (ID). Everything the language needs is written
// inside that single lexer rule; the parser only checks "one ID, then end of input".

// Parser rule: the whole input must be exactly one identifier
start : ID EOF ;

// Lexer rule: the prefix "abc", then zero or more of a, b, d, e, z
ID : 'abc' [abdez]* ;

// Skip spaces, tabs, newlines around the identifier
WS : [ \t\r\n]+ -> skip ;
