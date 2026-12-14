grammar Sample;

program : command;

command: action 'message to' SOMEONE;
action: ('send'|'recall');

SOMEONE : [a-z]+ ;

WS : [ \t\r\n]+ -> skip ;