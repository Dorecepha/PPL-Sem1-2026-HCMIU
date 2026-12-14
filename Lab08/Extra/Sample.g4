grammar Sample;

program: statement+ EOF;

statement: Identifier Assign expression     // assignment: store the value in x
         | expression;                      // expression: print its value

expression: expression (Add | Sub) term | term;

term: term (Mul | Div) unary | unary;

unary: Sub unary | power;

power: factor Pow unary | factor;

factor: Integer | Identifier;

Add : '+';
Sub : '-';
Mul : '*';
Div : '/';
Pow : '^';
Assign : '=';

Integer: [0-9]+ ;
Identifier: [a-zA-Z_][a-zA-Z0-9_]* ;

WS : [ \t\r\n]+ -> skip; // skip spaces, tabs, newlines
