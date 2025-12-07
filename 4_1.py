import numpy as np

data = np.loadtxt("../4_input.txt", dtype='str')

total = 0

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
                total += 1
            
print(total)