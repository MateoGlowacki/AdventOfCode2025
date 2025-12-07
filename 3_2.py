import numpy as np

data = np.loadtxt("../3_input.txt", dtype='str')

total = 0

for dat in data:
    loc = 0
    num_total = 0
    length = len(dat)
    for k in range(12):
        num_now = 0
        for l in range(loc,length-(11-k)):
            if dat[l] == '9':
                num_now = 9
                loc = l+1
                break
            elif int(dat[l]) > num_now:
                num_now = int(dat[l])
                loc = l+1
        num_total = num_total*10 + num_now
    
    total += num_total
        
print(total)