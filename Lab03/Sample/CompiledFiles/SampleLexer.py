# Generated from Sample.g4 by ANTLR 4.9.2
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
        buf.write("\60\b\1\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\3\2\3")
        buf.write("\2\3\3\3\3\3\3\3\3\3\3\5\3\25\n\3\3\4\3\4\3\4\3\4\3\4")
        buf.write("\3\4\3\4\3\4\3\4\3\4\3\4\3\4\5\4#\n\4\3\5\6\5&\n\5\r\5")
        buf.write("\16\5\'\3\6\6\6+\n\6\r\6\16\6,\3\6\3\6\2\2\7\3\3\5\4\7")
        buf.write("\5\t\6\13\7\3\2\4\3\2c|\5\2\13\f\17\17\"\"\2\64\2\3\3")
        buf.write("\2\2\2\2\5\3\2\2\2\2\7\3\2\2\2\2\t\3\2\2\2\2\13\3\2\2")
        buf.write("\2\3\r\3\2\2\2\5\24\3\2\2\2\7\"\3\2\2\2\t%\3\2\2\2\13")
        buf.write("*\3\2\2\2\r\16\7A\2\2\16\4\3\2\2\2\17\20\7C\2\2\20\21")
        buf.write("\7t\2\2\21\25\7g\2\2\22\23\7K\2\2\23\25\7u\2\2\24\17\3")
        buf.write("\2\2\2\24\22\3\2\2\2\25\6\3\2\2\2\26\27\7j\2\2\27\30\7")
        buf.write("c\2\2\30\31\7r\2\2\31\32\7r\2\2\32#\7{\2\2\33\34\7i\2")
        buf.write("\2\34\35\7q\2\2\35\36\7q\2\2\36#\7f\2\2\37 \7j\2\2 !\7")
        buf.write("q\2\2!#\7v\2\2\"\26\3\2\2\2\"\33\3\2\2\2\"\37\3\2\2\2")
        buf.write("#\b\3\2\2\2$&\t\2\2\2%$\3\2\2\2&\'\3\2\2\2\'%\3\2\2\2")
        buf.write("\'(\3\2\2\2(\n\3\2\2\2)+\t\3\2\2*)\3\2\2\2+,\3\2\2\2,")
        buf.write("*\3\2\2\2,-\3\2\2\2-.\3\2\2\2./\b\6\2\2/\f\3\2\2\2\7\2")
        buf.write("\24\"\',\3\b\2\2")
        return buf.getvalue()


class SampleLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    T__0 = 1
    ID1 = 2
    ID3 = 3
    ID2 = 4
    WS = 5

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'?'" ]

    symbolicNames = [ "<INVALID>",
            "ID1", "ID3", "ID2", "WS" ]

    ruleNames = [ "T__0", "ID1", "ID3", "ID2", "WS" ]

    grammarFileName = "Sample.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


