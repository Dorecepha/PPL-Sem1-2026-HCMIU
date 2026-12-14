# Generated from Ex5.g4 by ANTLR 4.9.2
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
        buf.write("\33\b\1\4\2\t\2\4\3\t\3\3\2\3\2\3\2\3\2\3\2\3\2\3\2\6")
        buf.write("\2\17\n\2\r\2\16\2\20\3\2\3\2\3\3\6\3\26\n\3\r\3\16\3")
        buf.write("\27\3\3\3\3\2\2\4\3\3\5\4\3\2\4\3\2c|\5\2\13\f\17\17\"")
        buf.write("\"\2\34\2\3\3\2\2\2\2\5\3\2\2\2\3\7\3\2\2\2\5\25\3\2\2")
        buf.write("\2\7\b\7j\2\2\b\t\7g\2\2\t\n\7n\2\2\n\13\7n\2\2\13\f\7")
        buf.write("q\2\2\f\16\3\2\2\2\r\17\t\2\2\2\16\r\3\2\2\2\17\20\3\2")
        buf.write("\2\2\20\16\3\2\2\2\20\21\3\2\2\2\21\22\3\2\2\2\22\23\7")
        buf.write("#\2\2\23\4\3\2\2\2\24\26\t\3\2\2\25\24\3\2\2\2\26\27\3")
        buf.write("\2\2\2\27\25\3\2\2\2\27\30\3\2\2\2\30\31\3\2\2\2\31\32")
        buf.write("\b\3\2\2\32\6\3\2\2\2\5\2\20\27\3\b\2\2")
        return buf.getvalue()


class Ex5Lexer(Lexer):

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

    grammarFileName = "Ex5.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


