import sys
from antlr4 import *

def run_test(grammar_name, input_text, start_rule):
    lexer_module = __import__(f"{grammar_name}Lexer", fromlist=[f"{grammar_name}Lexer"])
    parser_module = __import__(f"{grammar_name}Parser", fromlist=[f"{grammar_name}Parser"])
    
    LexerClass = getattr(lexer_module, f"{grammar_name}Lexer")
    ParserClass = getattr(parser_module, f"{grammar_name}Parser")
    
    input_stream = InputStream(input_text)
    lexer = LexerClass(input_stream)
    token_stream = CommonTokenStream(lexer)
    token_stream.fill()
    
    print("TOKENS:")
    for token in token_stream.tokens:
            symbolic_name = lexer.symbolicNames[token.type] if token.type < len(lexer.symbolicNames) else None
            literal_name = lexer.literalNames[token.type] if token.type < len(lexer.literalNames) else None
            
            token_name = symbolic_name or literal_name or f"Type_{token.type}"
            print(f"Texto: {token.text}  Tipo: {token_name}")
            
    parser = ParserClass(token_stream)
    tree = getattr(parser, start_rule)()
    
    print("\nÁRBOL SINTÁCTICO:")
    print(tree.toStringTree(recog=parser))

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python run_test_generic.py <GrammarName> <StartRule> <Input>")
    else:
        run_test(sys.argv[1], sys.argv[3], sys.argv[2])
