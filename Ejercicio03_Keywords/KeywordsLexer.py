# Generated from Keywords.g4 by ANTLR 4.9.3
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO



def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\2\6")
        buf.write("!\b\1\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\3\2\3\2\3\2\3\3")
        buf.write("\3\3\3\3\3\3\3\3\3\3\3\4\3\4\3\4\3\4\3\4\3\4\3\5\6\5\34")
        buf.write("\n\5\r\5\16\5\35\3\5\3\5\2\2\6\3\3\5\4\7\5\t\6\3\2\3\5")
        buf.write("\2\13\f\17\17\"\"\2!\2\3\3\2\2\2\2\5\3\2\2\2\2\7\3\2\2")
        buf.write("\2\2\t\3\2\2\2\3\13\3\2\2\2\5\16\3\2\2\2\7\24\3\2\2\2")
        buf.write("\t\33\3\2\2\2\13\f\7k\2\2\f\r\7h\2\2\r\4\3\2\2\2\16\17")
        buf.write("\7y\2\2\17\20\7j\2\2\20\21\7k\2\2\21\22\7n\2\2\22\23\7")
        buf.write("g\2\2\23\6\3\2\2\2\24\25\7r\2\2\25\26\7t\2\2\26\27\7k")
        buf.write("\2\2\27\30\7p\2\2\30\31\7v\2\2\31\b\3\2\2\2\32\34\t\2")
        buf.write("\2\2\33\32\3\2\2\2\34\35\3\2\2\2\35\33\3\2\2\2\35\36\3")
        buf.write("\2\2\2\36\37\3\2\2\2\37 \b\5\2\2 \n\3\2\2\2\4\2\35\3\b")
        buf.write("\2\2")
        return buf.getvalue()


class KeywordsLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    IF = 1
    WHILE = 2
    PRINT = 3
    WS = 4

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'if'", "'while'", "'print'" ]

    symbolicNames = [ "<INVALID>",
            "IF", "WHILE", "PRINT", "WS" ]

    ruleNames = [ "IF", "WHILE", "PRINT", "WS" ]

    grammarFileName = "Keywords.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.3")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


