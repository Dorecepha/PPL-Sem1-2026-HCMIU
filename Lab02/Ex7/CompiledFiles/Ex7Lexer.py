# Generated from Ex7.g4 by ANTLR 4.9.2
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
        buf.write("*\b\1\4\2\t\2\4\3\t\3\3\2\3\2\6\2\n\n\2\r\2\16\2\13\3")
        buf.write("\2\7\2\17\n\2\f\2\16\2\22\13\2\3\2\3\2\3\2\3\2\3\2\3\2")
        buf.write("\3\2\3\2\3\2\3\2\3\2\3\2\3\2\3\2\5\2\"\n\2\3\3\6\3%\n")
        buf.write("\3\r\3\16\3&\3\3\3\3\2\2\4\3\3\5\4\3\2\5\3\2c|\4\2\62")
        buf.write(";c|\5\2\13\f\17\17\"\"\2.\2\3\3\2\2\2\2\5\3\2\2\2\3\7")
        buf.write("\3\2\2\2\5$\3\2\2\2\7\t\t\2\2\2\b\n\t\2\2\2\t\b\3\2\2")
        buf.write("\2\n\13\3\2\2\2\13\t\3\2\2\2\13\f\3\2\2\2\f\20\3\2\2\2")
        buf.write("\r\17\t\3\2\2\16\r\3\2\2\2\17\22\3\2\2\2\20\16\3\2\2\2")
        buf.write("\20\21\3\2\2\2\21!\3\2\2\2\22\20\3\2\2\2\23\24\7a\2\2")
        buf.write("\24\25\7q\2\2\25\"\7m\2\2\26\27\7a\2\2\27\30\7h\2\2\30")
        buf.write("\31\7c\2\2\31\32\7k\2\2\32\"\7n\2\2\33\34\7a\2\2\34\35")
        buf.write("\7o\2\2\35\36\7c\2\2\36\37\7{\2\2\37 \7d\2\2 \"\7g\2\2")
        buf.write("!\23\3\2\2\2!\26\3\2\2\2!\33\3\2\2\2\"\4\3\2\2\2#%\t\4")
        buf.write("\2\2$#\3\2\2\2%&\3\2\2\2&$\3\2\2\2&\'\3\2\2\2\'(\3\2\2")
        buf.write("\2()\b\3\2\2)\6\3\2\2\2\7\2\13\20!&\3\b\2\2")
        return buf.getvalue()


class Ex7Lexer(Lexer):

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

    grammarFileName = "Ex7.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


