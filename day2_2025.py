# Day 2
########################
# Function
def isRepeated(X):
    trigger = 0
    sum = 0
    for j in range(len(X)+1):
        if trigger == 1:
            triger = 0
            break
        if len(X) % (j+1) == 0:
            block = int(len(X) // (j+1))  #how many sections the string is divided into
            cut = int(len(X) // block) # number of pieces per section
            temp = X[0:cut]

            if block == 1:
                return False
            
            for i in range(block):

                if X[i*cut:(i+1)*cut] != temp:
                    break
                if i == block - 1:
                    trigger = 1
                    return True
########################

with open("day2_input.txt",'r') as f:
    temp = f.read()

X = temp.split(',')
ID_codes = []
for numbers in X:
    Z = numbers.split('-')
    ID_codes.append((Z[0],Z[1])) # values are string

# part 1
"""
sum = 0
for code in ID_codes:

    for i in range(int(code[0]),int(code[1])+1):
        if len(str(i)) % 2 == 1:
            continue
        else:
            half = int(len(str(i))/2)
            if str(i)[0:half]==str(i)[half:]:
                sum = sum + i

print(sum)
"""

# part 2
ID_codes = []
for numbers in X:
    Z = numbers.split('-')
    ID_codes.append((Z[0],Z[1])) # values are string

sum = 0
for interval in ID_codes:
    start = int(interval[0])
    stop = int(interval[1]) + 1 # to include endpoint
    for j in range(start, stop):
        if isRepeated(str(j))==True:
            sum = sum + j
print(sum)