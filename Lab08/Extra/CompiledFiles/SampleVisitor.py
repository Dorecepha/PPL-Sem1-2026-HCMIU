# Generated from Sample.g4 by ANTLR 4.9.2
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .SampleParser import SampleParser
else:
    from SampleParser import SampleParser

# This class defines a complete generic visitor for a parse tree produced by SampleParser.

class SampleVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by SampleParser#program.
    def visitProgram(self, ctx:SampleParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SampleParser#statement.
    def visitStatement(self, ctx:SampleParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SampleParser#expression.
    def visitExpression(self, ctx:SampleParser.ExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SampleParser#term.
    def visitTerm(self, ctx:SampleParser.TermContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SampleParser#unary.
    def visitUnary(self, ctx:SampleParser.UnaryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SampleParser#power.
    def visitPower(self, ctx:SampleParser.PowerContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SampleParser#factor.
    def visitFactor(self, ctx:SampleParser.FactorContext):
        return self.visitChildren(ctx)



del SampleParser