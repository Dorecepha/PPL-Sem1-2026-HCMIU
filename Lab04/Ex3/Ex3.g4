grammar Ex3;

program : command EOF ;

command : SENDER action 'task' TASK_ID 'to' status ;
action  : ('updated' | 'changed' | 'modified') ;
status  : ('completed' | 'in-progress' | 'pending' | 'canceled') ;

SENDER  : [A-Z][a-z]+ ;
TASK_ID : [0-9][0-9][0-9] ;
NUMBER  : [0-9]+ ;
WORD    : [a-zA-Z]+ ;

WS      : [ \t\r\n]+ -> skip ;
ERROR_CHAR : . ;
