import numpy as np

with open('../5_input.txt', 'r') as data0:
    ranges0, ids0 = data0.read().split('\n\n')
    ranges1 = ranges0.split('\n')
    ids1 = ids0.strip().split('\n')
    
ranges0 = []
ids = []

for r in ranges1:
    r1, r2 = r.split('-')
    ranges0.append([int(r1),int(r2)])
    
for i in ids1:
    ids.append(int(i))
 
ranges = sorted(ranges0, key=lambda x: (x[0], x[1]))    

count = 0

max_now = 0

for r in range(len(ranges)):
    if r != 0:
        if ranges[r][0] > max_now:
            count += ranges[r][1]-ranges[r][0]+1
        elif ranges[r][1] <= max_now:
            check = 'yes'
        elif ranges[r][0] <= max_now:
            count += ranges[r][1]-max_now\
            
        else:
            print('bug!')
            print(ranges[r])
            print(ranges[r-1])
            
        if max_now < ranges[r][1]:
            max_now = ranges[r][1]
        
    else:
        count = ranges[r][1]-ranges[r][0]+1
        
# print(ranges)

print(count)