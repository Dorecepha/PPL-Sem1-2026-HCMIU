grammar Ex3;

program  : sentence ;
sentence : KEY PRONOUN? VERB M ;
KEY     : ('Can' | 'Could' | 'Should' | 'Would') ;
PRONOUN : ('he' | 'she' | 'they' | 'we') ;
VERB    : ('run' | 'go' | 'play' | 'study' | 'work') ;
WORD    : [a-zA-Z]+ ;
M       : '?' ;

WS      : [ \t\r\n]+ -> skip ;
