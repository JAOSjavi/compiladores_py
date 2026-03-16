# Generated from SumaResta.g4 by ANTLR 4.9.3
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
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\3\6")
        buf.write("\r\4\2\t\2\4\3\t\3\3\2\3\2\3\2\3\2\3\3\3\3\3\3\2\2\4\2")
        buf.write("\4\2\3\3\2\4\5\2\n\2\6\3\2\2\2\4\n\3\2\2\2\6\7\7\3\2\2")
        buf.write("\7\b\5\4\3\2\b\t\7\3\2\2\t\3\3\2\2\2\n\13\t\2\2\2\13\5")
        buf.write("\3\2\2\2\2")
        return buf.getvalue()


class SumaRestaParser ( Parser ):

    grammarFileName = "SumaResta.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "<INVALID>", "'+'", "'-'" ]

    symbolicNames = [ "<INVALID>", "NUM", "MAS", "MENOS", "WS" ]

    RULE_expr = 0
    RULE_op = 1

    ruleNames =  [ "expr", "op" ]

    EOF = Token.EOF
    NUM=1
    MAS=2
    MENOS=3
    WS=4

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.3")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUM(self, i:int=None):
            if i is None:
                return self.getTokens(SumaRestaParser.NUM)
            else:
                return self.getToken(SumaRestaParser.NUM, i)

        def op(self):
            return self.getTypedRuleContext(SumaRestaParser.OpContext,0)


        def getRuleIndex(self):
            return SumaRestaParser.RULE_expr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpr" ):
                listener.enterExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpr" ):
                listener.exitExpr(self)




    def expr(self):

        localctx = SumaRestaParser.ExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_expr)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 4
            self.match(SumaRestaParser.NUM)
            self.state = 5
            self.op()
            self.state = 6
            self.match(SumaRestaParser.NUM)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OpContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MAS(self):
            return self.getToken(SumaRestaParser.MAS, 0)

        def MENOS(self):
            return self.getToken(SumaRestaParser.MENOS, 0)

        def getRuleIndex(self):
            return SumaRestaParser.RULE_op

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOp" ):
                listener.enterOp(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOp" ):
                listener.exitOp(self)




    def op(self):

        localctx = SumaRestaParser.OpContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_op)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 8
            _la = self._input.LA(1)
            if not(_la==SumaRestaParser.MAS or _la==SumaRestaParser.MENOS):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





