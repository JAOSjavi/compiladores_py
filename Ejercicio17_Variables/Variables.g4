grammar Variables;

expr: expr MAS expr
    | ID
    | NUM
    ;

ID: [a-zA-Z]+ ;
NUM: [0-9]+ ;
MAS: '+' ;
WS: [ \t\r\n]+ -> skip ;
