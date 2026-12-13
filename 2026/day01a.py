f = open("day01.in")
contents = (f.readlines())

countdict = {}
for l in contents:
    s = l.strip()
    if s not in countdict:
        countdict[s] = 1
    else:
        countdict[s] = countdict[s] + 1 
        
print(countdict)
sd = dict(sorted(countdict.items(), key=lambda x: x[1], reverse=True))
print(sd)

kl = []
for item in sd:
    kl.append(int(item))
    
print(kl)
print(kl[-1]*kl[-2]*kl[-3])

        
    


       

    
    
    

