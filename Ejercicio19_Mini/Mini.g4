grammar Mini;

prog: stat+ ;

stat: ID IGUAL expr
    | PRINT expr
    ;

expr: expr MAS expr
    | NUM
    | ID
    ;

PRINT: 'print' ;
ID: [a-zA-Z]+ ;
NUM: [0-9]+ ;
IGUAL: '=' ;
MAS: '+' ;
WS: [ \t\r\n]+ -> skip ;
