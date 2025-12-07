import numpy as np

data = np.loadtxt("../1_input.txt", dtype='str')

number_now = 50
count = 0
checker = 0

for d in data:
    number = int(d[1:])
    if d[0] == 'L':
        number *= -1
        if number_now == 0:
            count -= 1
            
    number_now += number
    
    if number_now == 0:
        count += 1
        
    elif number < 0:
        count += 1
        if number % 100 == 0:
            count -= int(number/100)
        else:
            count -= int(np.ceil(number_now/100))
            
    else:
        if number % 100 == 0:
            count += int(number/100)
        else:
            count += int(np.floor(number_now/100))
    
    number_now = number_now%100
    
print(count)