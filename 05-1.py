origbuttons = open("05-1.txt").read().split(" ")

buttons = [b.strip('[]') for b in origbuttons]
print(buttons)

def micro(current, button):
	# current is always a string, and so is the return value
	if button[0] == '*':
		return str(int(current) * int(button[1:]))
	elif button[0] == '/':
		return str(int(current) // int(button[1:]))
	elif button == 'oct':
		return oct(int(current))[2:]
	elif button == 'bksp':
		return current[:-1] or '0'
	elif button.isdigit():
		return str(int(current + button))
	elif '->' in button:
		a, b = button.split('->')
		return current.replace(a, b)
	return current

a = []

def add_to_dict(result):
	result = int(result)
	if result not in a:
		a.append(result)

for button1 in buttons:
	result1 = micro('0', button1)
	add_to_dict(result1)
	for button2 in buttons:
		result2 = micro(result1, button2)
		add_to_dict(result2)
		for button3 in buttons:
			result3 = micro(result2, button3)
			add_to_dict(result3)

print(sum(a))