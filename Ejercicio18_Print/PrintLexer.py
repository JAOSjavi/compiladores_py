# Generated from Print.g4 by ANTLR 4.9.3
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
        buf.write("\"\b\1\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\3\2\3\2\3\2\3\2")
        buf.write("\3\2\3\2\3\3\6\3\23\n\3\r\3\16\3\24\3\4\6\4\30\n\4\r\4")
        buf.write("\16\4\31\3\5\6\5\35\n\5\r\5\16\5\36\3\5\3\5\2\2\6\3\3")
        buf.write("\5\4\7\5\t\6\3\2\5\4\2C\\c|\3\2\62;\5\2\13\f\17\17\"\"")
        buf.write("\2$\2\3\3\2\2\2\2\5\3\2\2\2\2\7\3\2\2\2\2\t\3\2\2\2\3")
        buf.write("\13\3\2\2\2\5\22\3\2\2\2\7\27\3\2\2\2\t\34\3\2\2\2\13")
        buf.write("\f\7r\2\2\f\r\7t\2\2\r\16\7k\2\2\16\17\7p\2\2\17\20\7")
        buf.write("v\2\2\20\4\3\2\2\2\21\23\t\2\2\2\22\21\3\2\2\2\23\24\3")
        buf.write("\2\2\2\24\22\3\2\2\2\24\25\3\2\2\2\25\6\3\2\2\2\26\30")
        buf.write("\t\3\2\2\27\26\3\2\2\2\30\31\3\2\2\2\31\27\3\2\2\2\31")
        buf.write("\32\3\2\2\2\32\b\3\2\2\2\33\35\t\4\2\2\34\33\3\2\2\2\35")
        buf.write("\36\3\2\2\2\36\34\3\2\2\2\36\37\3\2\2\2\37 \3\2\2\2 !")
        buf.write("\b\5\2\2!\n\3\2\2\2\6\2\24\31\36\3\b\2\2")
        return buf.getvalue()


class PrintLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    PRINT = 1
    ID = 2
    NUM = 3
    WS = 4

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'print'" ]

    symbolicNames = [ "<INVALID>",
            "PRINT", "ID", "NUM", "WS" ]

    ruleNames = [ "PRINT", "ID", "NUM", "WS" ]

    grammarFileName = "Print.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.3")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


