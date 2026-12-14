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
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\3\21")
        buf.write("\31\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\3\2\3\2\3\2\3\3\3")
        buf.write("\3\3\3\3\3\3\3\3\3\3\3\3\4\3\4\3\5\3\5\3\5\2\2\6\2\4\6")
        buf.write("\b\2\4\3\2\5\7\3\2\b\13\2\24\2\n\3\2\2\2\4\r\3\2\2\2\6")
        buf.write("\24\3\2\2\2\b\26\3\2\2\2\n\13\5\4\3\2\13\f\7\2\2\3\f\3")
        buf.write("\3\2\2\2\r\16\7\f\2\2\16\17\5\6\4\2\17\20\7\3\2\2\20\21")
        buf.write("\7\r\2\2\21\22\7\4\2\2\22\23\5\b\5\2\23\5\3\2\2\2\24\25")
        buf.write("\t\2\2\2\25\7\3\2\2\2\26\27\t\3\2\2\27\t\3\2\2\2\2")
        return buf.getvalue()


class Ex3Parser ( Parser ):

    grammarFileName = "Ex3.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'task'", "'to'", "'updated'", "'changed'", 
                     "'modified'", "'completed'", "'in-progress'", "'pending'", 
                     "'canceled'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "SENDER", "TASK_ID", "NUMBER", 
                      "WORD", "WS", "ERROR_CHAR" ]

    RULE_program = 0
    RULE_command = 1
    RULE_action = 2
    RULE_status = 3

    ruleNames =  [ "program", "command", "action", "status" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    SENDER=10
    TASK_ID=11
    NUMBER=12
    WORD=13
    WS=14
    ERROR_CHAR=15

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
            return self.getTypedRuleContext(Ex3Parser.CommandContext,0)


        def EOF(self):
            return self.getToken(Ex3Parser.EOF, 0)

        def getRuleIndex(self):
            return Ex3Parser.RULE_program




    def program(self):

        localctx = Ex3Parser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 8
            self.command()
            self.state = 9
            self.match(Ex3Parser.EOF)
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

        def SENDER(self):
            return self.getToken(Ex3Parser.SENDER, 0)

        def action(self):
            return self.getTypedRuleContext(Ex3Parser.ActionContext,0)


        def TASK_ID(self):
            return self.getToken(Ex3Parser.TASK_ID, 0)

        def status(self):
            return self.getTypedRuleContext(Ex3Parser.StatusContext,0)


        def getRuleIndex(self):
            return Ex3Parser.RULE_command




    def command(self):

        localctx = Ex3Parser.CommandContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_command)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 11
            self.match(Ex3Parser.SENDER)
            self.state = 12
            self.action()
            self.state = 13
            self.match(Ex3Parser.T__0)
            self.state = 14
            self.match(Ex3Parser.TASK_ID)
            self.state = 15
            self.match(Ex3Parser.T__1)
            self.state = 16
            self.status()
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
            return Ex3Parser.RULE_action




    def action(self):

        localctx = Ex3Parser.ActionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_action)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 18
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << Ex3Parser.T__2) | (1 << Ex3Parser.T__3) | (1 << Ex3Parser.T__4))) != 0)):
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


    class StatusContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return Ex3Parser.RULE_status




    def status(self):

        localctx = Ex3Parser.StatusContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_status)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 20
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << Ex3Parser.T__5) | (1 << Ex3Parser.T__6) | (1 << Ex3Parser.T__7) | (1 << Ex3Parser.T__8))) != 0)):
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





