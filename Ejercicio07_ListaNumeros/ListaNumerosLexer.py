# Generated from ListaNumeros.g4 by ANTLR 4.9.3
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO



def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\2\4")
        buf.write("\23\b\1\4\2\t\2\4\3\t\3\3\2\6\2\t\n\2\r\2\16\2\n\3\3\6")
        buf.write("\3\16\n\3\r\3\16\3\17\3\3\3\3\2\2\4\3\3\5\4\3\2\4\3\2")
        buf.write("\62;\5\2\13\f\17\17\"\"\2\24\2\3\3\2\2\2\2\5\3\2\2\2\3")
        buf.write("\b\3\2\2\2\5\r\3\2\2\2\7\t\t\2\2\2\b\7\3\2\2\2\t\n\3\2")
        buf.write("\2\2\n\b\3\2\2\2\n\13\3\2\2\2\13\4\3\2\2\2\f\16\t\3\2")
        buf.write("\2\r\f\3\2\2\2\16\17\3\2\2\2\17\r\3\2\2\2\17\20\3\2\2")
        buf.write("\2\20\21\3\2\2\2\21\22\b\3\2\2\22\6\3\2\2\2\5\2\n\17\3")
        buf.write("\b\2\2")
        return buf.getvalue()


class ListaNumerosLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    NUMERO = 1
    WS = 2

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
 ]

    symbolicNames = [ "<INVALID>",
            "NUMERO", "WS" ]

    ruleNames = [ "NUMERO", "WS" ]

    grammarFileName = "ListaNumeros.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.3")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


