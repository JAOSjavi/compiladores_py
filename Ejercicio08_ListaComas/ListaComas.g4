grammar ListaComas;

lista: NUMERO (COMA NUMERO)* ;

NUMERO: [0-9]+ ;
COMA: ',' ;
WS: [ \t\r\n]+ -> skip ;
