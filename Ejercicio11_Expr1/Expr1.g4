grammar Expr1;

expr: expr MAS NUM
    | NUM
    ;

NUM: [0-9]+ ;
MAS: '+' ;
WS: [ \t\r\n]+ -> skip ;
