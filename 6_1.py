import numpy as np

with open('../6_input.txt', 'r') as data0:
    data1 = data0.read().split('\n')
    data = []
for d in range(len(data1)):
    dat = []
    if d == len(data1)-1:
        print('ok')
    elif d == len(data1)-2:        
        operators = data1[d].split()
    else:
        dat = data1[d].split()
        data.append(dat)
    

total = 0

for i in range(len(operators)):
    subtot = int(data[0][i])
    operator = operators[i]
    if operator == '+':
        for d in range(1,len(data)):
            subtot += int(data[d][i])
    elif operator == '*':
        for d in range(1,len(data)):
            subtot *= int(data[d][i])
            
    total += subtot
    
print(total)
                
            