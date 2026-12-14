grammar Ex4;

program : expr EOF ;

expr    : expr (ADD | SUB) term   | term ;

term    : term (MUL | DIV) factor | factor ;

factor  : INT
        | LPAREN expr RPAREN ;

ADD     : '+' ;
SUB     : '-' ;
MUL     : '*' ;
DIV     : '/' ;
LPAREN  : '(' ;
RPAREN  : ')' ;
INT     : [0-9]+ ;

WS      : [ \t\r\n]+ -> skip ;
ERROR_CHAR : . ;
