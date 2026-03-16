grammar SumaResta;

expr: NUM op NUM ;

op: MAS | MENOS ;

NUM: [0-9]+ ;
MAS: '+' ;
MENOS: '-' ;
WS: [ \t\r\n]+ -> skip ;
