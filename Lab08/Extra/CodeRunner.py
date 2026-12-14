from ASTUtils import *
#from functools import reduce

class CodeRunner():
    def __init__(self):
        self.env = {}           # variable name -> value

    def visitProgram(self, ctx:Prog):
        return "\n".join([str(expr.accept(self)) for expr in ctx.expr])

    def visitAssign(self, ctx:Assign):
        self.env[ctx.name] = ctx.value.accept(self)
        return ctx.name + " = " + str(self.env[ctx.name])

    def visitVar(self, ctx:Var):
        if ctx.name not in self.env:
            raise NameError("variable '" + ctx.name + "' is used before it is assigned")
        return self.env[ctx.name]

    def visitUnaryOp(self, ctx:UnaryOp):
        if ctx.op == "-":
            return -ctx.operand.accept(self)

    def visitBinaryOp(self, ctx:BinOp):
        left = ctx.left.accept(self)
        right = ctx.right.accept(self)
        if ctx.op == "+":
            return left + right
        elif ctx.op == "-":
            return left - right
        elif ctx.op == "*":
            return left * right
        elif ctx.op == "/":
            return left / right
        elif ctx.op == "^":
            return left ** right

    def visitInteger(self, node:Int):
        return node.value
