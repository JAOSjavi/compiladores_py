grammar Expr2;

expr: expr MAS expr
    | expr MUL expr
    | NUM
    ;

NUM: [0-9]+ ;
MAS: '+' ;
MUL: '*' ;
WS: [ \t\r\n]+ -> skip ;
