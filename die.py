from random import randint

class Die:
	def __init__(self, type):
		d, sides = get_str_int(type)
		self.__sides = int(sides or "1")

	def eval(self):
		return randint(1, self.__sides)

def get_str_int(s):
	out = ""
	for c in reversed(s):
		if ord(c) >= ord('0') and ord(c) <= ord('9'):
			out = c + out
		else: break
	return s[:len(out)], out
