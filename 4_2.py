import numpy as np

data0 = np.loadtxt("../4_input.txt", dtype='str')

total = 0

go_on = True

data = []

for dat in data0:
    row = []
    for da in dat:
        row.append(str(da))
    data.append(row)

while go_on:
    go_on = False
    data_new = []
    for r in range(len(data)):
        for c in range(len(data[r])):
            if data[r][c] == '@':
                rolls = 0
                if (r == 0 or r == len(data)-1) and (c == 0 or c == len(data[r])-1):
                    rolls = 0
                elif r == 0:
                    if data[r][c-1] == '@':
                        rolls += 1        
                    if data[r][c+1] == '@':
                        rolls += 1      
                    for k in range(3):
                        if data[r+1][c+k-1] == '@':
                            rolls += 1   
                elif r == len(data)-1:
                    if data[r][c-1] == '@':
                        rolls += 1            
                    if data[r][c+1] == '@':
                        rolls += 1
                    for k in range(3):
                        if data[r-1][c+k-1] == '@':
                            rolls += 1
                elif c == 0:
                    if data[r-1][c] == '@':
                        rolls += 1            
                    if data[r+1][c] == '@':
                        rolls += 1
                    for k in range(3):
                        if data[r+k-1][c+1] == '@':
                            rolls += 1
                elif c == len(data[r])-1:
                    if data[r-1][c] == '@':
                        rolls += 1            
                    if data[r+1][c] == '@':
                        rolls += 1
                    for k in range(3):
                        if data[r+k-1][c-1] == '@':
                            rolls += 1
                else:
                    if data[r][c-1] == '@':
                        rolls += 1            
                    if data[r][c+1] == '@':
                        rolls += 1
                    for k in range(3):
                        if data[r-1][c+k-1] == '@':
                            rolls += 1
                        if data[r+1][c+k-1] == '@':
                            rolls += 1                                          
                
                if rolls < 4:
                    go_on = True
                    total += 1
                    data[r][c] = 9
            
print(total)