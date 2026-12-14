grammar Ex7;

// Define the start rule for the language
start : ID ; // The language must begin with an identifier

// Define the identifier rule
ID : [a-z][a-z]+[a-z0-9]*('_ok'|'_fail'|'_maybe'); 

// Skip spaces, tabs, newlines before/after the word
WS : [ \t\r\n]+ -> skip ;
