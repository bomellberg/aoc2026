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

# Börja med 0 och tryck på alla knappar. Om en knapp genererar ett
# tillåtet tal, lägg in det i lista och kör tills det inte generaras
# fler tillåtna tal. Om ett tal har använts som bas, markera det som använt,
# så att det inte används igen.

# För varje tal i a markeras om det har nåtts och om det har använts som bas.
a = [[False, False] for _ in range(10000)]
a[0][0] = True # 0 har nåtts men har inte använts som bas ännu

sum = 0
nbrofnbrs = 0
oldnbrofnbrs = -1
while (True):
	for i in range(10000):
		if a[i][0] and not a[i][1]:
			a[i][1] = True
			for button in buttons:
				result = micro(str(i), button)
				if int(result) < 10000 and a[int(result)][0] == False:
					a[int(result)][0] = True
					sum += int(result)
					nbrofnbrs += 1
	if nbrofnbrs != oldnbrofnbrs:
		oldnbrofnbrs = nbrofnbrs
	else:
		break

print(sum, nbrofnbrs)