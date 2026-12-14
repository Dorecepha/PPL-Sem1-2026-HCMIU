# Generated from Ex3.g4 by ANTLR 4.9.2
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
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\3\7")
        buf.write("\31\4\2\t\2\4\3\t\3\4\4\t\4\3\2\3\2\3\2\3\3\3\3\3\3\3")
        buf.write("\3\3\3\3\3\7\3\22\n\3\f\3\16\3\25\13\3\3\4\3\4\3\4\2\3")
        buf.write("\4\5\2\4\6\2\3\3\2\4\5\2\26\2\b\3\2\2\2\4\13\3\2\2\2\6")
        buf.write("\26\3\2\2\2\b\t\5\4\3\2\t\n\7\2\2\3\n\3\3\2\2\2\13\f\b")
        buf.write("\3\1\2\f\r\5\6\4\2\r\23\3\2\2\2\16\17\f\4\2\2\17\20\7")
        buf.write("\3\2\2\20\22\7\5\2\2\21\16\3\2\2\2\22\25\3\2\2\2\23\21")
        buf.write("\3\2\2\2\23\24\3\2\2\2\24\5\3\2\2\2\25\23\3\2\2\2\26\27")
        buf.write("\t\2\2\2\27\7\3\2\2\2\3\23")
        return buf.getvalue()


class Ex3Parser ( Parser ):

    grammarFileName = "Ex3.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'+'" ]

    symbolicNames = [ "<INVALID>", "PLUS", "CAP", "LOWER", "WS", "ERROR_CHAR" ]

    RULE_program = 0
    RULE_expr = 1
    RULE_first = 2

    ruleNames =  [ "program", "expr", "first" ]

    EOF = Token.EOF
    PLUS=1
    CAP=2
    LOWER=3
    WS=4
    ERROR_CHAR=5

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(Ex3Parser.ExprContext,0)


        def EOF(self):
            return self.getToken(Ex3Parser.EOF, 0)

        def getRuleIndex(self):
            return Ex3Parser.RULE_program




    def program(self):

        localctx = Ex3Parser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 6
            self.expr(0)
            self.state = 7
            self.match(Ex3Parser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def first(self):
            return self.getTypedRuleContext(Ex3Parser.FirstContext,0)


        def expr(self):
            return self.getTypedRuleContext(Ex3Parser.ExprContext,0)


        def PLUS(self):
            return self.getToken(Ex3Parser.PLUS, 0)

        def LOWER(self):
            return self.getToken(Ex3Parser.LOWER, 0)

        def getRuleIndex(self):
            return Ex3Parser.RULE_expr



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = Ex3Parser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 2
        self.enterRecursionRule(localctx, 2, self.RULE_expr, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 10
            self.first()
            self._ctx.stop = self._input.LT(-1)
            self.state = 17
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,0,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = Ex3Parser.ExprContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                    self.state = 12
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 13
                    self.match(Ex3Parser.PLUS)
                    self.state = 14
                    self.match(Ex3Parser.LOWER) 
                self.state = 19
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,0,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class FirstContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CAP(self):
            return self.getToken(Ex3Parser.CAP, 0)

        def LOWER(self):
            return self.getToken(Ex3Parser.LOWER, 0)

        def getRuleIndex(self):
            return Ex3Parser.RULE_first




    def first(self):

        localctx = Ex3Parser.FirstContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_first)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 20
            _la = self._input.LA(1)
            if not(_la==Ex3Parser.CAP or _la==Ex3Parser.LOWER):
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



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[1] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 2)
         




