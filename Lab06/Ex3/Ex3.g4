grammar Ex3;

program : expr EOF ;

expr    : expr PLUS LOWER
        | first ;

first   : CAP
        | LOWER ;

PLUS    : '+' ;
CAP     : [A-Z][a-z]* ;
LOWER   : [a-z]+ ;

WS      : [ \t\r\n]+ -> skip ;
ERROR_CHAR : . ;
