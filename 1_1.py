import numpy as np

data = np.loadtxt("../1_input.txt", dtype='str')

number_now = 50
count = 0

for d in data:
    number = int(d[1:])
    if d[0] == 'L':
        number *= -1
    
    number_now = (number_now + number)%100
    
    if number_now == 0:
        count += 1
    
print(count)