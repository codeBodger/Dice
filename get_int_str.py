def get_int_str(s):
	out = ""
	for c in s:
		if ord(c) >= ord('0') and ord(c) <= ord('9'):
			out += c
		else: break
	return out, s[len(out):]
