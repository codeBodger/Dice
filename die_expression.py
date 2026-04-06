from segment import Segment
from get_int_str import get_int_str
import re

class Die_Expression:
	def __init__(self, expr):
		self.__expr = expr
		self.__segments = [
			Segment(part.strip())
			for part in re.sub(r"([+-])", "\0\\1", self.__expr).split("\0")
		]

	def eval(self):
		return sum([segment.eval() for segment in self.__segments])
