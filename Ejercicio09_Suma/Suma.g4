grammar Suma;

expr: NUM MAS NUM ;

NUM: [0-9]+ ;
MAS: '+' ;
WS: [ \t\r\n]+ -> skip ;
