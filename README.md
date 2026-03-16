# Compiladores Python — Ejercicios de Gramática ANTLR4

Este proyecto contiene la resolución de 20 ejercicios de gramática utilizando ANTLR4 y Python. Los ejercicios están organizados en carpetas individuales, desde el reconocimiento básico de tokens hasta la implementación de un lenguaje de calculadora completo.

## Estructura del Proyecto

El proyecto se organiza en 20 carpetas (`Ejercicio01_Numeros` a `Ejercicio20_Calc`), cada una con su respectiva gramática `.g4` y los archivos generados por ANTLR.

---

# Resultados Obtenidos

A continuación se presentan los resultados detallados para los 20 ejercicios.

## Nivel 1 — Reconocimiento básico (Lexer)

### Ejercicio 1 — Números
**Entrada:** `12345`
- **Tokens:** `Texto: 12345  Tipo: NUMERO`
- **Árbol:** `(numero 12345)`

### Ejercicio 2 — Identificadores
**Entrada:** `variable123`
- **Tokens:** `Texto: variable123  Tipo: ID`
- **Árbol:** `(identificador variable123)`

### Ejercicio 3 — Palabras clave
**Entrada:** `while`
- **Tokens:** `Texto: while  Tipo: WHILE`
- **Árbol:** `(stat while)`

### Ejercicio 4 — Operadores
**Entrada:** `*`
- **Tokens:** `Texto: *  Tipo: MUL`
- **Árbol:** `(op *)`

---

## Nivel 2 — Primeras reglas sintácticas

### Ejercicio 5 — Saludos
**Entrada:** `hola Juan`
- **Tokens:** `Texto: hola Tipo: HOLA`, `Texto: Juan Tipo: NOMBRE`
- **Árbol:** `(saludo hola Juan)`

### Ejercicio 6 — Diferentes saludos
**Entrada:** `buenosdias Pedro`
- **Tokens:** `Texto: buenosdias Tipo: BUENOSDIAS`, `Texto: Pedro Tipo: NOMBRE`
- **Árbol:** `(saludo (saludoTipo buenosdias) Pedro)`

### Ejercicio 7 — Lista de números
**Entrada:** `10 20 30`
- **Tokens:** `Texto: 10 Tipo: NUMERO`, `Texto: 20 Tipo: NUMERO`, `Texto: 30 Tipo: NUMERO`
- **Árbol:** `(lista 10 20 30)`

### Ejercicio 8 — Lista con comas
**Entrada:** `1,2,3`
- **Tokens:** `Texto: 1 Tipo: NUMERO`, `Texto: , Tipo: COMA`, `Texto: 2 Tipo: NUMERO`, `Texto: , Tipo: COMA`, `Texto: 3 Tipo: NUMERO`
- **Árbol:** `(lista 1 , 2 , 3)`

---

## Nivel 3 — Expresiones

### Ejercicio 9 — Suma simple
**Entrada:** `3+4`
- **Tokens:** `Texto: 3 Tipo: NUM`, `Texto: + Tipo: MAS`, `Texto: 4 Tipo: NUM`
- **Árbol:** `(expr 3 + 4)`

### Ejercicio 11 — Expresiones recursivas
**Entrada:** `1+2+3`
- **Tokens:** `Texto: 1 Tipo: NUM`, `Texto: + Tipo: MAS`, `Texto: 2 Tipo: NUM`, `Texto: + Tipo: MAS`, `Texto: 3 Tipo: NUM`
- **Árbol:** `(expr (expr (expr 1) + 2) + 3)`

---

## Nivel 4 — Precedencia de operadores

### Ejercicio 13 — Precedencia correcta
**Entrada:** `3+4*5`
- **Tokens:** `Texto: 3 Tipo: NUM`, `Texto: + Tipo: MAS`, `Texto: 4 Tipo: NUM`, `Texto: * Tipo: MUL`, `Texto: 5 Tipo: NUM`
- **Árbol:** `(expr (term (factor 3)) + (term (factor 4) * (factor 5)))`

### Ejercicio 14 — Agregar paréntesis
**Entrada:** `(3+4)*5`
- **Tokens:** `Texto: ( Tipo: LPAREN`, `Texto: 3 Tipo: NUM`, `...`, `Texto: * Tipo: MUL`, `Texto: 5 Tipo: NUM`
- **Árbol:** `(expr (term (factor ( (expr (term (factor 3)) + (term (factor 4))) )) * (factor 5)))`

---

## Nivel 5 — Mini lenguaje

### Ejercicio 20 — Lenguaje calculadora completo
**Entrada:** `x=5 y=10 print (x+y)*2`
- **Tokens:** `x=ID`, `=IGUAL`, `5=NUM`, `y=ID`, `=IGUAL`, `10=NUM`, `print=PRINT`, `(=LPAREN`, `x=ID`, `+=MAS`, `y=ID`, `)=RPAREN`, `*=MUL`, `2=NUM`
- **Árbol:**
```
(prog 
  (stat x = (expr (term (factor 5)))) 
  (stat y = (expr (term (factor 10)))) 
  (stat print (expr (term (factor ( (expr (term (factor x)) + (term (factor y))) )) * (factor 2))))
)
```

## Requisitos
- Python 3
- `antlr4-python3-runtime == 4.9.3`
- Java Runtime Environment (para compilación con el JAR de ANTLR)
