# Generated from Mini.g4 by ANTLR 4.9.3
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO



def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\2\b")
        buf.write("*\b\1\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7")
        buf.write("\3\2\3\2\3\2\3\2\3\2\3\2\3\3\6\3\27\n\3\r\3\16\3\30\3")
        buf.write("\4\6\4\34\n\4\r\4\16\4\35\3\5\3\5\3\6\3\6\3\7\6\7%\n\7")
        buf.write("\r\7\16\7&\3\7\3\7\2\2\b\3\3\5\4\7\5\t\6\13\7\r\b\3\2")
        buf.write("\5\4\2C\\c|\3\2\62;\5\2\13\f\17\17\"\"\2,\2\3\3\2\2\2")
        buf.write("\2\5\3\2\2\2\2\7\3\2\2\2\2\t\3\2\2\2\2\13\3\2\2\2\2\r")
        buf.write("\3\2\2\2\3\17\3\2\2\2\5\26\3\2\2\2\7\33\3\2\2\2\t\37\3")
        buf.write("\2\2\2\13!\3\2\2\2\r$\3\2\2\2\17\20\7r\2\2\20\21\7t\2")
        buf.write("\2\21\22\7k\2\2\22\23\7p\2\2\23\24\7v\2\2\24\4\3\2\2\2")
        buf.write("\25\27\t\2\2\2\26\25\3\2\2\2\27\30\3\2\2\2\30\26\3\2\2")
        buf.write("\2\30\31\3\2\2\2\31\6\3\2\2\2\32\34\t\3\2\2\33\32\3\2")
        buf.write("\2\2\34\35\3\2\2\2\35\33\3\2\2\2\35\36\3\2\2\2\36\b\3")
        buf.write("\2\2\2\37 \7?\2\2 \n\3\2\2\2!\"\7-\2\2\"\f\3\2\2\2#%\t")
        buf.write("\4\2\2$#\3\2\2\2%&\3\2\2\2&$\3\2\2\2&\'\3\2\2\2\'(\3\2")
        buf.write("\2\2()\b\7\2\2)\16\3\2\2\2\6\2\30\35&\3\b\2\2")
        return buf.getvalue()


class MiniLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    PRINT = 1
    ID = 2
    NUM = 3
    IGUAL = 4
    MAS = 5
    WS = 6

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'print'", "'='", "'+'" ]

    symbolicNames = [ "<INVALID>",
            "PRINT", "ID", "NUM", "IGUAL", "MAS", "WS" ]

    ruleNames = [ "PRINT", "ID", "NUM", "IGUAL", "MAS", "WS" ]

    grammarFileName = "Mini.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.3")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


