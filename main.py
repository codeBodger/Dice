from runs import Runs

SIMPLE_INSTRUCTIONS = "Enter die expressions (\"info\" for info):"

def main():
	print(SIMPLE_INSTRUCTIONS)
	last_input = ""
	while last_input := get_die_input(last_input):
		pass

def get_die_input(last_input):
	expr = Runs(input() or last_input)
	if expr.isinfo:
		info()
		return "info"
	if expr.isexit:
		return ""
	print(expr.eval())
	print()
	return expr.get_expr()

def info():
	print("Die expressions look like the following:")
	print("4d6 + 3d8 + 12")
	print("This would roll 4 6 sided dice, 3 8 sided dice,")
	print("  take the sum, and add 12, printing the result.")
	print("Spaces are optional.")
	print("A number followed by a colon (:) before the die")
	print("  expression, as follows, will run the entire")
	print("  expression that many times.")
	print("6: 1d20 + 3")
	print("This would roll 1 20 sided die 6 times, adding")
	print("  three and printing the result each time.")
	print("To exit, enter \"exit\".")
	print(SIMPLE_INSTRUCTIONS)

if __name__ == "__main__":
	main()
