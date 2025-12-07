# Day 3

FILE = 'day3_input.txt'

with open(FILE, 'r') as f:
    warehouse = f.read().splitlines()

size = len(warehouse[0])
# trying single bank in warehouse
sum = 0
for n in range(len(warehouse)):
    best_jolt = int(warehouse[n][0] + warehouse[n][1])

    for i in range(size):
        for j in range(size - 1):
            if i > j:
                continue
            if (int(warehouse[n][j+1])) > (int(str(best_jolt)[0])) and (j+2 < size):
                best_jolt = int(warehouse[n][j+1] + warehouse[n][j+2])
                
            if int(warehouse[n][i] + warehouse[n][j+1]) > best_jolt:
                best_jolt = int(warehouse[n][i] + warehouse[n][j+1])

    sum = sum + best_jolt

print(sum)