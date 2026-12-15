
f = open("day03.in")
contents = (f.readlines())

m = []

for l in contents:
    sl = []
    for i in range(len(l.strip())):
        sl.append(l[i])
    m.append(sl)
    
height = len(m)
width = len(m[0])

def inspace(r,c):
    if r in range(0,height):
        if c in range(0,width):
            return True
    
numboxes = 0

currrow = 0
currcol = 0

for row in range(0,height-1):
    for col in range(0,width-1):
        if m[row][col] == '#':
            distx = width-col
            disty = height-row
            for x in range(1,distx):
                for y in range(0,disty):
                    if inspace(row+y,col+x):
                        if m[row+y][col+x] == '#':
                            if inspace(row+x,col-y):
                                if m[row+x][col-y] == '#':
                                    if inspace(row+x+y,col+x-y):
                                        if m[row+x+y][col+x-y] == '#':
                                            numboxes += 1

print(numboxes)

                        