grammar Ex1;

program : command EOF ;

command   : action 'message to' receivers ;
action    : ('send' | 'recall') ;
receivers : NAME
          | NAME 'and' NAME
          | NAME (',' NAME)+ ',' 'and' NAME ;

NAME : [A-Z][a-z]+ ;
WORD : [a-zA-Z]+ ;

WS : [ \t\r\n]+ -> skip ;
ERROR_CHAR : . ;
