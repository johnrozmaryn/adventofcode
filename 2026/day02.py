import itertools

f = open("day02.in")
contents = (f.readlines())


def pathdistance(inst):
    totdist = 0
    path = itertools.cycle('roygbv')
    next(path) # since we start at r, this is safe
    for item in inst:
        totdist += 1
        while next(path) != item:
            totdist +=1
    return totdist

print(pathdistance('obbvb'))
print(pathdistance('roygbv'))
print(pathdistance('vgbyor'))
print(pathdistance('vvvvvv'))
print(pathdistance(contents[0]))
        
    
    
    


        
    


       

    
    
    

