from die import Die
from get_int_str import get_int_str

class Segment:
	def __init__(self, seg):
		self.__sign = 1
		if seg[0] == '+':
			self.__sign = 1
			seg = seg[1:]
		if seg[0] == '-':
			self.__sign = -1
			seg = seg[1:]
		count, type = get_int_str(seg)
		self.__count = int(count or "1")
		self.__type = Die(type)

	def eval(self):
		return self.__sign * sum(
			[self.__type.eval() for _ in range(self.__count)]
		)
