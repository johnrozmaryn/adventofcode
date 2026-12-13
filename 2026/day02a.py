import itertools

f = open("day02.in")
contents = (f.readlines())
inst = contents[0]


def pathdistance(inst):
    totdist = 0
    path = itertools.cycle('roygbv')
    next(path) # since we start at r, this is safe
    for item in inst:
        totdist += 1
        while next(path) != item:
            totdist +=1
    return totdist
#order will be r v b g y o
newinst = ''
newinst += ('r' * inst.count('r') )
newinst += ('v' * inst.count('v') )
newinst += ('b' * inst.count('b') )
newinst += ('g' * inst.count('g') )
newinst += ('y' * inst.count('y') )
newinst += ('o' * inst.count('o') )

print(pathdistance(newinst))

    
    
    


        
    


       

    
    
    

