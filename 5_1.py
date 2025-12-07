import numpy as np

with open('../5_input.txt', 'r') as data0:
    ranges0, ids0 = data0.read().split('\n\n')
    ranges1 = ranges0.split('\n')
    ids1 = ids0.strip().split('\n')
    
ranges =  []
ids = []

for r in ranges1:
    r1, r2 = r.split('-')
    ranges.append([int(r1),int(r2)])
    
for i in ids1:
    ids.append(int(i))
 
count = 0    
 
for i in range(len(ids)):
    for r in range(len(ranges)):
        if ids[i] >= ranges[r][0] and ids[i] <= ranges[r][1]:
            count += 1
            break

print(count)