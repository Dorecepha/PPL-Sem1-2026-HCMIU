# Generated from Ex3.g4 by ANTLR 4.9.2
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO



def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\2\7")
        buf.write("$\b\1\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\3\2\3\2")
        buf.write("\3\3\3\3\7\3\22\n\3\f\3\16\3\25\13\3\3\4\6\4\30\n\4\r")
        buf.write("\4\16\4\31\3\5\6\5\35\n\5\r\5\16\5\36\3\5\3\5\3\6\3\6")
        buf.write("\2\2\7\3\3\5\4\7\5\t\6\13\7\3\2\5\3\2C\\\3\2c|\5\2\13")
        buf.write("\f\17\17\"\"\2&\2\3\3\2\2\2\2\5\3\2\2\2\2\7\3\2\2\2\2")
        buf.write("\t\3\2\2\2\2\13\3\2\2\2\3\r\3\2\2\2\5\17\3\2\2\2\7\27")
        buf.write("\3\2\2\2\t\34\3\2\2\2\13\"\3\2\2\2\r\16\7-\2\2\16\4\3")
        buf.write("\2\2\2\17\23\t\2\2\2\20\22\t\3\2\2\21\20\3\2\2\2\22\25")
        buf.write("\3\2\2\2\23\21\3\2\2\2\23\24\3\2\2\2\24\6\3\2\2\2\25\23")
        buf.write("\3\2\2\2\26\30\t\3\2\2\27\26\3\2\2\2\30\31\3\2\2\2\31")
        buf.write("\27\3\2\2\2\31\32\3\2\2\2\32\b\3\2\2\2\33\35\t\4\2\2\34")
        buf.write("\33\3\2\2\2\35\36\3\2\2\2\36\34\3\2\2\2\36\37\3\2\2\2")
        buf.write("\37 \3\2\2\2 !\b\5\2\2!\n\3\2\2\2\"#\13\2\2\2#\f\3\2\2")
        buf.write("\2\6\2\23\31\36\3\b\2\2")
        return buf.getvalue()


class Ex3Lexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    PLUS = 1
    CAP = 2
    LOWER = 3
    WS = 4
    ERROR_CHAR = 5

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'+'" ]

    symbolicNames = [ "<INVALID>",
            "PLUS", "CAP", "LOWER", "WS", "ERROR_CHAR" ]

    ruleNames = [ "PLUS", "CAP", "LOWER", "WS", "ERROR_CHAR" ]

    grammarFileName = "Ex3.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


