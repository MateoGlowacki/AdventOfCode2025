import numpy as np

l_number = 4
#test = 3, input = 4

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
        dat = data1[d]
        line = []
        num = ''
        count = 0
        for d in dat:
            if count != l_number:
                num += d
                count += 1
            else:
                line.append(num)
                num = ''
                count = 0
                
        num += (l_number-count) * ' '
        line.append(num)
        
        data.append(line)

total = 0

print(operators)
print(len(operators))
print(len(data[1]))

for i in range(len(operators)):
    
    subtot = 0    
    operator = operators[i]    
    numbs = l_number * ['0']
    
    for d in range(len(data)):
        for n in range(len(data[d][0])):
            # print(d,i,n)
            if data[d][i][n] != ' ':
                numbs[n] += data[d][i][n]
    
    subtot = int(numbs[0])
    
    if operator == '+':
        for d in range(1,len(numbs)):
            subtot += int(numbs[d])
    elif operator == '*':
        for d in range(1,len(numbs)):
            subtot *= int(numbs[d])
    
    
    total += subtot
    
print(total)
                
            