# Generated from Ex1.g4 by ANTLR 4.9.2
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
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\3\13")
        buf.write("$\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\3\2\3\2\3\2\3\3\3\3")
        buf.write("\3\3\3\3\3\4\3\4\3\5\3\5\3\5\3\5\3\5\3\5\3\5\6\5\33\n")
        buf.write("\5\r\5\16\5\34\3\5\3\5\3\5\5\5\"\n\5\3\5\2\2\6\2\4\6\b")
        buf.write("\2\3\3\2\4\5\2\"\2\n\3\2\2\2\4\r\3\2\2\2\6\21\3\2\2\2")
        buf.write("\b!\3\2\2\2\n\13\5\4\3\2\13\f\7\2\2\3\f\3\3\2\2\2\r\16")
        buf.write("\5\6\4\2\16\17\7\3\2\2\17\20\5\b\5\2\20\5\3\2\2\2\21\22")
        buf.write("\t\2\2\2\22\7\3\2\2\2\23\"\7\b\2\2\24\25\7\b\2\2\25\26")
        buf.write("\7\6\2\2\26\"\7\b\2\2\27\32\7\b\2\2\30\31\7\7\2\2\31\33")
        buf.write("\7\b\2\2\32\30\3\2\2\2\33\34\3\2\2\2\34\32\3\2\2\2\34")
        buf.write("\35\3\2\2\2\35\36\3\2\2\2\36\37\7\7\2\2\37 \7\6\2\2 \"")
        buf.write("\7\b\2\2!\23\3\2\2\2!\24\3\2\2\2!\27\3\2\2\2\"\t\3\2\2")
        buf.write("\2\4\34!")
        return buf.getvalue()


class Ex1Parser ( Parser ):

    grammarFileName = "Ex1.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'message to'", "'send'", "'recall'", 
                     "'and'", "','" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "NAME", "WORD", "WS", "ERROR_CHAR" ]

    RULE_program = 0
    RULE_command = 1
    RULE_action = 2
    RULE_receivers = 3

    ruleNames =  [ "program", "command", "action", "receivers" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    NAME=6
    WORD=7
    WS=8
    ERROR_CHAR=9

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

        def command(self):
            return self.getTypedRuleContext(Ex1Parser.CommandContext,0)


        def EOF(self):
            return self.getToken(Ex1Parser.EOF, 0)

        def getRuleIndex(self):
            return Ex1Parser.RULE_program




    def program(self):

        localctx = Ex1Parser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 8
            self.command()
            self.state = 9
            self.match(Ex1Parser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CommandContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def action(self):
            return self.getTypedRuleContext(Ex1Parser.ActionContext,0)


        def receivers(self):
            return self.getTypedRuleContext(Ex1Parser.ReceiversContext,0)


        def getRuleIndex(self):
            return Ex1Parser.RULE_command




    def command(self):

        localctx = Ex1Parser.CommandContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_command)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 11
            self.action()
            self.state = 12
            self.match(Ex1Parser.T__0)
            self.state = 13
            self.receivers()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ActionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return Ex1Parser.RULE_action




    def action(self):

        localctx = Ex1Parser.ActionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_action)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 15
            _la = self._input.LA(1)
            if not(_la==Ex1Parser.T__1 or _la==Ex1Parser.T__2):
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


    class ReceiversContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NAME(self, i:int=None):
            if i is None:
                return self.getTokens(Ex1Parser.NAME)
            else:
                return self.getToken(Ex1Parser.NAME, i)

        def getRuleIndex(self):
            return Ex1Parser.RULE_receivers




    def receivers(self):

        localctx = Ex1Parser.ReceiversContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_receivers)
        try:
            self.state = 31
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,1,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 17
                self.match(Ex1Parser.NAME)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 18
                self.match(Ex1Parser.NAME)
                self.state = 19
                self.match(Ex1Parser.T__3)
                self.state = 20
                self.match(Ex1Parser.NAME)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 21
                self.match(Ex1Parser.NAME)
                self.state = 24 
                self._errHandler.sync(self)
                _alt = 1
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt == 1:
                        self.state = 22
                        self.match(Ex1Parser.T__4)
                        self.state = 23
                        self.match(Ex1Parser.NAME)

                    else:
                        raise NoViableAltException(self)
                    self.state = 26 
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,0,self._ctx)

                self.state = 28
                self.match(Ex1Parser.T__4)
                self.state = 29
                self.match(Ex1Parser.T__3)
                self.state = 30
                self.match(Ex1Parser.NAME)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





