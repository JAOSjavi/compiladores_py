# Generated from ListaComas.g4 by ANTLR 4.9.3
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO


def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\3\5")
        buf.write("\r\4\2\t\2\3\2\3\2\3\2\7\2\b\n\2\f\2\16\2\13\13\2\3\2")
        buf.write("\2\2\3\2\2\2\2\f\2\4\3\2\2\2\4\t\7\3\2\2\5\6\7\4\2\2\6")
        buf.write("\b\7\3\2\2\7\5\3\2\2\2\b\13\3\2\2\2\t\7\3\2\2\2\t\n\3")
        buf.write("\2\2\2\n\3\3\2\2\2\13\t\3\2\2\2\3\t")
        return buf.getvalue()


class ListaComasParser ( Parser ):

    grammarFileName = "ListaComas.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "<INVALID>", "','" ]

    symbolicNames = [ "<INVALID>", "NUMERO", "COMA", "WS" ]

    RULE_lista = 0

    ruleNames =  [ "lista" ]

    EOF = Token.EOF
    NUMERO=1
    COMA=2
    WS=3

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.3")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ListaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMERO(self, i:int=None):
            if i is None:
                return self.getTokens(ListaComasParser.NUMERO)
            else:
                return self.getToken(ListaComasParser.NUMERO, i)

        def COMA(self, i:int=None):
            if i is None:
                return self.getTokens(ListaComasParser.COMA)
            else:
                return self.getToken(ListaComasParser.COMA, i)

        def getRuleIndex(self):
            return ListaComasParser.RULE_lista

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLista" ):
                listener.enterLista(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLista" ):
                listener.exitLista(self)




    def lista(self):

        localctx = ListaComasParser.ListaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_lista)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 2
            self.match(ListaComasParser.NUMERO)
            self.state = 7
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==ListaComasParser.COMA:
                self.state = 3
                self.match(ListaComasParser.COMA)
                self.state = 4
                self.match(ListaComasParser.NUMERO)
                self.state = 9
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





