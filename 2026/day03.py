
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

numboxes = 0

currrow = 0
currcol = 0

for row in range(0,height-1):
    for col in range(0,width-1):
        if m[row][col] == '#':
            for n in range(1,min(height-row,width-col)):
                if m[row][col+n] == '#':
                    if m[row+n][col] == '#':
                        if m[row+n][col+n] == '#':
                            numboxes += 1


print(numboxes)

                        