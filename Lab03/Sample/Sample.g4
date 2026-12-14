grammar Sample;
program: sentence;
sentence: key1 iden key2 M;
key1: ('Are'|'Is');
key2: ('happy'|'good'|'hot');
iden: [a-z]+ ;
M: '?';
WS : [ \t\r\n]+ -> skip; // skip spaces, tabs, newlines