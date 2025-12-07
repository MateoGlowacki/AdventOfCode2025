import numpy as np

data = str(np.loadtxt("../2_input.txt", dtype='str')).split(',')

total = 0

for dat in data:
    d = dat.split('-')
    
    a = d[0]
    b = d[1]
    
    if len(a) % 2 != 0:
        a = str(10**len(a))
        
    if len(b) % 2 != 0:
        b = str(10**(len(b)-1) - 1)
        
    a0 = int(a)
    b0 = int(b)
    
    if a0 <= b0:
        half = int(len(a)/2)
        a_half = a[:half]
        b_half = b[:half]            
        doubler = 1+10**(half)
        
        for c in range(int(a_half),int(b_half)+1):
            cc = c*doubler
            if cc >= a0 and cc <= b0:
                total += cc
        
print(total)