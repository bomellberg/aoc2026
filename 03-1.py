sum = 0

with open('03-1.txt', 'r') as file:
	map = [line.rstrip() for line in file]

sizex = len(map[0])
sizey = len(map)

def printmap(cx, cy):
	for y in range (len(map)):
		for x in range(len(map[y])):
			if x == cx and y == cy:
				print('X', end='')
			else:
				print(map[y][x], end='')
		print()

def issquare(x, y, n):
	if ((map[y][x+n] == '#') and (map[y+n][x] == '#') and (map[y+n][x+n] == '#')):
		return 1
	return 0

def getsquares(x, y):
	nbrsquares = 0
	nmax = min(sizex - x, sizey - y)
	for n in range(1, nmax):
		if issquare(x, y, n):
			nbrsquares += 1
	return nbrsquares

for y in range(len(map)):
	for x in range(len(map[y])):
		if (map[y][x] == '#'):
			sum += getsquares(x, y)

print("sum:", sum)
