grammar Ex4;

program  : sentence ;
sentence : KEY PRONOUN? (PHRASE | VERB) M ;
KEY     : ('Can' | 'Could' | 'Should' | 'Would') ;
PRONOUN : ('he' | 'she' | 'they' | 'we') ;
PHRASE  : ('wake' ' '+ 'up' | 'log' ' '+ 'in' | 'check' ' '+ 'out') ;
VERB    : ('run' | 'go' | 'play' | 'study' | 'work') ;
WORD    : [a-zA-Z]+ ;
M       : '?' ;

WS      : [ \t\r\n]+ -> skip ;
