#Advent of Code Day 1

test = ['L68','L30','R48','L5','R60','L55','L1','L99','R14','L82']
test2 = ['L50','L200','R5','R300']
with open('day1_input.txt','r') as f:
    data = f.read().splitlines()

Temp = []
for spin in data:
    Temp.append((spin[0],int(spin[1:])))

""" position = 50
count = 0
# COUNT Counter
for spin in Temp:
    if spin[0]=="L":
        position = (position - spin[1]) % 100
        
    else:
        position = (position + spin[1]) % 100

    if position == 0:
        count = count + 1


print(count)

# Click Counter
position = 50
click = 0
for spin in Temp:
    if position == 0 and spin[1]<99:
        click = click - 1
    if spin[0]=="L":
        if position - spin[1] < 0:
            click = click + abs(position-spin[1]) // 100 + 1
        position = (position - spin[1]) % 100
        
    else:
        if position + spin[1] > 100:
            click = click + abs(position+spin[1]) // 100 + 1
        position = (position + spin[1]) % 100

print(click)
print(click + count) """

# New approach, probably a lot longer runtime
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