import numpy as np

data = str(np.loadtxt("../2_input.txt", dtype='str')).split(',')

total = 0

for dat in data:
    d = dat.split('-')
    
    a = d[0]
    b = d[1]
    
    a0 = int(a)
    b0 = int(b)
    
    checked = []
    
    for le in range(1,5+1):
        if len(a) % le == 0:
            repeat = int(len(a)/le)
            if repeat > 1:
                a_le = a[:le]
                b_le = b[:le]
                
                a_le0 = int(a_le)
                b_le0 = int(b_le)
                if b_le0 < a_le0:
                    b_le0 = 10**len(a_le)-1
                
                for c in range(a_le0,b_le0+1):
                    cc = int(repeat*str(c))
                    present = 0
                    if cc >= a0 and cc <= b0:
                        for ch in checked:
                            if cc == ch:
                                present = 1
                        if present == 0:
                            total += cc
                            checked.append(cc)
            
        
        if len(b) % le == 0:
            repeat = int(len(b)/le)
            if repeat > 1:
                a_le = a[:le]
                b_le = b[:le]
                
                a_le0 = int(a_le)
                b_le0 = int(b_le)
                if b_le0 < a_le0:
                    a_le0 = 10**(len(a_le)-1)
                
                for c in range(a_le0,b_le0+1):
                    cc = int(repeat*str(c))
                    present = 0
                    if cc >= a0 and cc <= b0:
                        for ch in checked:
                            if cc == ch:
                                present = 1
                        if present == 0:
                            total += cc
                            checked.append(cc)
                
print(total)