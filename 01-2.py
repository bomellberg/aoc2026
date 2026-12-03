a = dict()
with open('01-1.txt', 'r') as file:
	for line in file:
		nbr = int(line.strip())
		if (nbr in a):
			a[nbr] += 1
		else:
			a[nbr] = 1
b = dict(sorted(a.items(), key=lambda item: item[1], reverse=False))

prod = 1
for n in range(0, 3):
	prod *= list(b.keys())[n]
print(prod)