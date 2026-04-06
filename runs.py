from die_expression import Die_Expression
from get_int_str import get_int_str

class Runs:
	def __init__(self, expr):
		self.__expr = expr.strip().strip("+")
		self.isinfo = self.__expr.lower() == "info"
		if self.isinfo: return
		self.isexit = self.__expr.lower() == "exit"
		if self.isexit: return

		self.__parse()

	def __parse(self):
		self.__runs = 1

		runs, expr = get_int_str(self.__expr)
		if expr.strip()[0] == ":":
			expr = expr.strip()[1:].strip().strip("+")
			self.__runs = int(runs or "1")
		else: expr = self.__expr
		self.__expression = Die_Expression(expr)


	def eval(self):
		return [self.__expression.eval() for _ in range(self.__runs)]

	def get_expr(self):
		return self.__expr
