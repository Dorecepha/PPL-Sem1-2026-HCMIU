# Generated from Ex1.g4 by ANTLR 4.9.2
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO



def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\2\13")
        buf.write("F\b\1\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7")
        buf.write("\4\b\t\b\4\t\t\t\4\n\t\n\3\2\3\2\3\2\3\2\3\2\3\2\3\2\3")
        buf.write("\2\3\2\3\2\3\2\3\3\3\3\3\3\3\3\3\3\3\4\3\4\3\4\3\4\3\4")
        buf.write("\3\4\3\4\3\5\3\5\3\5\3\5\3\6\3\6\3\7\3\7\6\7\65\n\7\r")
        buf.write("\7\16\7\66\3\b\6\b:\n\b\r\b\16\b;\3\t\6\t?\n\t\r\t\16")
        buf.write("\t@\3\t\3\t\3\n\3\n\2\2\13\3\3\5\4\7\5\t\6\13\7\r\b\17")
        buf.write("\t\21\n\23\13\3\2\6\3\2C\\\3\2c|\4\2C\\c|\5\2\13\f\17")
        buf.write("\17\"\"\2H\2\3\3\2\2\2\2\5\3\2\2\2\2\7\3\2\2\2\2\t\3\2")
        buf.write("\2\2\2\13\3\2\2\2\2\r\3\2\2\2\2\17\3\2\2\2\2\21\3\2\2")
        buf.write("\2\2\23\3\2\2\2\3\25\3\2\2\2\5 \3\2\2\2\7%\3\2\2\2\t,")
        buf.write("\3\2\2\2\13\60\3\2\2\2\r\62\3\2\2\2\179\3\2\2\2\21>\3")
        buf.write("\2\2\2\23D\3\2\2\2\25\26\7o\2\2\26\27\7g\2\2\27\30\7u")
        buf.write("\2\2\30\31\7u\2\2\31\32\7c\2\2\32\33\7i\2\2\33\34\7g\2")
        buf.write("\2\34\35\7\"\2\2\35\36\7v\2\2\36\37\7q\2\2\37\4\3\2\2")
        buf.write("\2 !\7u\2\2!\"\7g\2\2\"#\7p\2\2#$\7f\2\2$\6\3\2\2\2%&")
        buf.write("\7t\2\2&\'\7g\2\2\'(\7e\2\2()\7c\2\2)*\7n\2\2*+\7n\2\2")
        buf.write("+\b\3\2\2\2,-\7c\2\2-.\7p\2\2./\7f\2\2/\n\3\2\2\2\60\61")
        buf.write("\7.\2\2\61\f\3\2\2\2\62\64\t\2\2\2\63\65\t\3\2\2\64\63")
        buf.write("\3\2\2\2\65\66\3\2\2\2\66\64\3\2\2\2\66\67\3\2\2\2\67")
        buf.write("\16\3\2\2\28:\t\4\2\298\3\2\2\2:;\3\2\2\2;9\3\2\2\2;<")
        buf.write("\3\2\2\2<\20\3\2\2\2=?\t\5\2\2>=\3\2\2\2?@\3\2\2\2@>\3")
        buf.write("\2\2\2@A\3\2\2\2AB\3\2\2\2BC\b\t\2\2C\22\3\2\2\2DE\13")
        buf.write("\2\2\2E\24\3\2\2\2\6\2\66;@\3\b\2\2")
        return buf.getvalue()


class Ex1Lexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    T__0 = 1
    T__1 = 2
    T__2 = 3
    T__3 = 4
    T__4 = 5
    NAME = 6
    WORD = 7
    WS = 8
    ERROR_CHAR = 9

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'message to'", "'send'", "'recall'", "'and'", "','" ]

    symbolicNames = [ "<INVALID>",
            "NAME", "WORD", "WS", "ERROR_CHAR" ]

    ruleNames = [ "T__0", "T__1", "T__2", "T__3", "T__4", "NAME", "WORD", 
                  "WS", "ERROR_CHAR" ]

    grammarFileName = "Ex1.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


