# Generated from Ex4.g4 by ANTLR 4.9.2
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
        buf.write("\30\b\1\4\2\t\2\4\3\t\3\3\2\3\2\3\2\3\2\3\2\7\2\r\n\2")
        buf.write("\f\2\16\2\20\13\2\3\3\6\3\23\n\3\r\3\16\3\24\3\3\3\3\2")
        buf.write("\2\4\3\3\5\4\3\2\4\5\2cdfg||\5\2\13\f\17\17\"\"\2\31\2")
        buf.write("\3\3\2\2\2\2\5\3\2\2\2\3\7\3\2\2\2\5\22\3\2\2\2\7\b\7")
        buf.write("c\2\2\b\t\7d\2\2\t\n\7e\2\2\n\16\3\2\2\2\13\r\t\2\2\2")
        buf.write("\f\13\3\2\2\2\r\20\3\2\2\2\16\f\3\2\2\2\16\17\3\2\2\2")
        buf.write("\17\4\3\2\2\2\20\16\3\2\2\2\21\23\t\3\2\2\22\21\3\2\2")
        buf.write("\2\23\24\3\2\2\2\24\22\3\2\2\2\24\25\3\2\2\2\25\26\3\2")
        buf.write("\2\2\26\27\b\3\2\2\27\6\3\2\2\2\5\2\16\24\3\b\2\2")
        return buf.getvalue()


class Ex4Lexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    ID = 1
    WS = 2

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
 ]

    symbolicNames = [ "<INVALID>",
            "ID", "WS" ]

    ruleNames = [ "ID", "WS" ]

    grammarFileName = "Ex4.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


