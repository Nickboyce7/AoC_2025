# Day 2

with open("day2_input.txt",'r') as f:
    temp = f.read()

X = temp.split(',')
ID_codes = []
for numbers in X:
    Z = numbers.split('-')
    ID_codes.append((Z[0],Z[1])) # values are string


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