from CompiledFiles.SampleVisitor import SampleVisitor
from CompiledFiles.SampleParser import SampleParser
from ASTUtils import *
from functools import reduce

class ASTGeneration(SampleVisitor):
    def visitProgram(self, ctx:SampleParser.ProgramContext):
        return Prog([stmt.accept(self) for stmt in ctx.statement()])

    def visitStatement(self, ctx:SampleParser.StatementContext):
        if ctx.Assign():
            return Assign(ctx.Identifier().getText(), ctx.expression().accept(self))
        else:
            return ctx.expression().accept(self)

    def visitExpression(self, ctx:SampleParser.ExpressionContext):
        if ctx.expression():
            sign = ""
            if ctx.Add():
                sign = "+"
            elif ctx.Sub():
                sign = "-"
                            
            return BinOp(sign, ctx.expression().accept(self), ctx.term().accept(self))
        else:
            return ctx.term().accept(self)

    def visitTerm(self, ctx:SampleParser.TermContext):
        if ctx.term():
            sign = ""
            if ctx.Mul():
                sign = "*"
            elif ctx.Div():
                sign = "/"
            
            return BinOp(sign, ctx.term().accept(self), ctx.unary().accept(self))
        else:
            return ctx.unary().accept(self)

    def visitUnary(self, ctx:SampleParser.UnaryContext):
        if ctx.Sub():
            return UnaryOp("-", ctx.unary().accept(self))
        else:
            return ctx.power().accept(self)

    def visitPower(self, ctx:SampleParser.PowerContext):
        if ctx.Pow():
            return BinOp("^", ctx.factor().accept(self), ctx.unary().accept(self))
        else:
            return ctx.factor().accept(self)

    def visitFactor(self, ctx:SampleParser.FactorContext):
        if ctx.Integer():
            return self.visitInteger(ctx.Integer())
        else:
            return Var(ctx.Identifier().getText())

    def visitInteger(self, node:SampleParser.Integer):
        return Int(int(node.getText()))
