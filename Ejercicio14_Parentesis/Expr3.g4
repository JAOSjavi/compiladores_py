grammar Expr3;

expr: term ((MAS | MENOS) term)* ;

term: factor ((MUL | DIV) factor)* ;

factor: NUM
      | LPAREN expr RPAREN
      ;

NUM: [0-9]+ ;
MAS: '+' ;
MENOS: '-' ;
MUL: '*' ;
DIV: '/' ;
LPAREN: '(' ;
RPAREN: ')' ;
WS: [ \t\r\n]+ -> skip ;
