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
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\2\b")
        buf.write("S\b\1\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7")
        buf.write("\3\2\3\2\3\2\3\2\3\2\3\2\3\2\3\2\3\2\3\2\3\2\3\2\3\2\3")
        buf.write("\2\3\2\3\2\3\2\3\2\3\2\5\2#\n\2\3\3\3\3\3\3\3\3\3\3\3")
        buf.write("\3\3\3\3\3\3\3\3\3\3\3\5\3\60\n\3\3\4\3\4\3\4\3\4\3\4")
        buf.write("\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\5")
        buf.write("\4D\n\4\3\5\6\5G\n\5\r\5\16\5H\3\6\3\6\3\7\6\7N\n\7\r")
        buf.write("\7\16\7O\3\7\3\7\2\2\b\3\3\5\4\7\5\t\6\13\7\r\b\3\2\4")
        buf.write("\4\2C\\c|\5\2\13\f\17\17\"\"\2^\2\3\3\2\2\2\2\5\3\2\2")
        buf.write("\2\2\7\3\2\2\2\2\t\3\2\2\2\2\13\3\2\2\2\2\r\3\2\2\2\3")
        buf.write("\"\3\2\2\2\5/\3\2\2\2\7C\3\2\2\2\tF\3\2\2\2\13J\3\2\2")
        buf.write("\2\rM\3\2\2\2\17\20\7E\2\2\20\21\7c\2\2\21#\7p\2\2\22")
        buf.write("\23\7E\2\2\23\24\7q\2\2\24\25\7w\2\2\25\26\7n\2\2\26#")
        buf.write("\7f\2\2\27\30\7U\2\2\30\31\7j\2\2\31\32\7q\2\2\32\33\7")
        buf.write("w\2\2\33\34\7n\2\2\34#\7f\2\2\35\36\7Y\2\2\36\37\7q\2")
        buf.write("\2\37 \7w\2\2 !\7n\2\2!#\7f\2\2\"\17\3\2\2\2\"\22\3\2")
        buf.write("\2\2\"\27\3\2\2\2\"\35\3\2\2\2#\4\3\2\2\2$%\7j\2\2%\60")
        buf.write("\7g\2\2&\'\7u\2\2\'(\7j\2\2(\60\7g\2\2)*\7v\2\2*+\7j\2")
        buf.write("\2+,\7g\2\2,\60\7{\2\2-.\7y\2\2.\60\7g\2\2/$\3\2\2\2/")
        buf.write("&\3\2\2\2/)\3\2\2\2/-\3\2\2\2\60\6\3\2\2\2\61\62\7t\2")
        buf.write("\2\62\63\7w\2\2\63D\7p\2\2\64\65\7i\2\2\65D\7q\2\2\66")
        buf.write("\67\7r\2\2\678\7n\2\289\7c\2\29D\7{\2\2:;\7u\2\2;<\7v")
        buf.write("\2\2<=\7w\2\2=>\7f\2\2>D\7{\2\2?@\7y\2\2@A\7q\2\2AB\7")
        buf.write("t\2\2BD\7m\2\2C\61\3\2\2\2C\64\3\2\2\2C\66\3\2\2\2C:\3")
        buf.write("\2\2\2C?\3\2\2\2D\b\3\2\2\2EG\t\2\2\2FE\3\2\2\2GH\3\2")
        buf.write("\2\2HF\3\2\2\2HI\3\2\2\2I\n\3\2\2\2JK\7A\2\2K\f\3\2\2")
        buf.write("\2LN\t\3\2\2ML\3\2\2\2NO\3\2\2\2OM\3\2\2\2OP\3\2\2\2P")
        buf.write("Q\3\2\2\2QR\b\7\2\2R\16\3\2\2\2\b\2\"/CHO\3\b\2\2")
        return buf.getvalue()


class Ex3Lexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    KEY = 1
    PRONOUN = 2
    VERB = 3
    WORD = 4
    M = 5
    WS = 6

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'?'" ]

    symbolicNames = [ "<INVALID>",
            "KEY", "PRONOUN", "VERB", "WORD", "M", "WS" ]

    ruleNames = [ "KEY", "PRONOUN", "VERB", "WORD", "M", "WS" ]

    grammarFileName = "Ex3.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


