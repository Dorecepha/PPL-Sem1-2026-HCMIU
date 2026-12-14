# Generated from Ex4.g4 by ANTLR 4.9.2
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
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\3\t")
        buf.write("\20\4\2\t\2\4\3\t\3\3\2\3\2\3\3\3\3\5\3\13\n\3\3\3\3\3")
        buf.write("\3\3\3\3\2\2\4\2\4\2\3\3\2\5\6\2\16\2\6\3\2\2\2\4\b\3")
        buf.write("\2\2\2\6\7\5\4\3\2\7\3\3\2\2\2\b\n\7\3\2\2\t\13\7\4\2")
        buf.write("\2\n\t\3\2\2\2\n\13\3\2\2\2\13\f\3\2\2\2\f\r\t\2\2\2\r")
        buf.write("\16\7\b\2\2\16\5\3\2\2\2\3\n")
        return buf.getvalue()


class Ex4Parser ( Parser ):

    grammarFileName = "Ex4.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "'?'" ]

    symbolicNames = [ "<INVALID>", "KEY", "PRONOUN", "PHRASE", "VERB", "WORD", 
                      "M", "WS" ]

    RULE_program = 0
    RULE_sentence = 1

    ruleNames =  [ "program", "sentence" ]

    EOF = Token.EOF
    KEY=1
    PRONOUN=2
    PHRASE=3
    VERB=4
    WORD=5
    M=6
    WS=7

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

        def sentence(self):
            return self.getTypedRuleContext(Ex4Parser.SentenceContext,0)


        def getRuleIndex(self):
            return Ex4Parser.RULE_program




    def program(self):

        localctx = Ex4Parser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 4
            self.sentence()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentenceContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def KEY(self):
            return self.getToken(Ex4Parser.KEY, 0)

        def M(self):
            return self.getToken(Ex4Parser.M, 0)

        def PHRASE(self):
            return self.getToken(Ex4Parser.PHRASE, 0)

        def VERB(self):
            return self.getToken(Ex4Parser.VERB, 0)

        def PRONOUN(self):
            return self.getToken(Ex4Parser.PRONOUN, 0)

        def getRuleIndex(self):
            return Ex4Parser.RULE_sentence




    def sentence(self):

        localctx = Ex4Parser.SentenceContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_sentence)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 6
            self.match(Ex4Parser.KEY)
            self.state = 8
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==Ex4Parser.PRONOUN:
                self.state = 7
                self.match(Ex4Parser.PRONOUN)


            self.state = 10
            _la = self._input.LA(1)
            if not(_la==Ex4Parser.PHRASE or _la==Ex4Parser.VERB):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 11
            self.match(Ex4Parser.M)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





