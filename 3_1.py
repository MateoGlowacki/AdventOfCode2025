import numpy as np

data = np.loadtxt("../3_input.txt", dtype='str')

total = 0

for dat in data:
    num1 = 0
    loc1 = 0
    num2 = 0
    length = len(dat)
    for l in range(length-1):
        if dat[l] == '9':
            num1 = 9
            loc1 = l
            break
        elif int(dat[l]) > num1:
            num1 = int(dat[l])
            loc1 = l
    for m in range(loc1+1,length):
        if dat[m] == '9':
            num2 = 9
            break
        elif int(dat[m]) > num2:
            num2 = int(dat[m])
    
    num_now = num1*10+num2
    total += num_now
        
print(total)