#Advent of Code Day 1

test = ['L68','L30','R48','L5','R60','L55','L1','L99','R14','L82']
with open('day1_input.txt','r') as f:
    data = f.read().splitlines()

Temp = []
for spin in data:
    Temp.append((spin[0],int(spin[1:])))

position = 50
count = 0

for spin in Temp:
    if spin[0] == 'L':
        i = 0
        while i < spin[1]:
            i = i + 1
            position = (position - 1) % 100
            if position == 0:
                count = count + 1

    if spin[0] == 'R':
        i = 0
        while i < spin[1]:
            i = i + 1
            position = (position + 1) % 100
            if position == 0:
                count = count + 1

print(count)