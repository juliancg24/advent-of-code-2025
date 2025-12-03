# read day1-1-input.txt into a list of strings
with open('day1-1-input.txt', 'r') as file:
    data = file.read()

# split data into lines
lines = data.split('\n')

# find the number of lines
print("The length of the list is:", len(lines))

pointer = 50

zero_counter = 0

print(lines[0:10])

for line in lines:

    line = line.strip().upper()

    if len(line) == 0:
        continue

    if line[0] == 'R':
        pointer += int(line[1:])
    elif line[0] == 'L':
        pointer -= int(line[1:])
    else:
        continue


    if pointer > 99 or pointer < 0:
        pointer = pointer % 100

    if pointer == 0:
        zero_counter += 1

password = zero_counter

print(password)