#######
#######
#######
#######
#######
#######
#######

# .#.
# #.#
# .#.

# ..#..
# ....#
# .#...
# ...#.
# .....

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

def inmap(x, y):
	# print ("inmap:", x, y)
	return 0 <= x < sizex and 0 <= y < sizey

def numsquares(x, y):
	sumsquares = 0
	for dx in range (1, sizex - x):
		for dy in range (0, sizey - y):
			# print ("x:", x, "y:", y, "dx:", dx, "dy:", dy)
			p1=(x+dx, y+dy)
			p2=(x+dx-dy, y+dy+dx)
			p3=(x-dy, y+dx)
			if inmap(*p1) and inmap(*p2) and inmap(*p3):
				if ((map[p1[1]][p1[0]] == '#') and (map[p2[1]][p2[0]] == '#') and (map[p3[1]][p3[0]] == '#')):
					# print ("Found square at:", x, y, "dx:", dx, "dy:", dy)
					sumsquares += 1
	return sumsquares

for y in range(len(map)):
	for x in range(len(map[y])):
		if (map[y][x] == '#'):
			sum += numsquares(x, y)

print("sum:", sum)
