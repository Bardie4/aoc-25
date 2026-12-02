inputfile = "in.txt"

with open(inputfile) as f:
    input = f.read().strip().split("\n")

# input = """
# L68
# L30
# R48
# L5
# R60
# L55
# L1
# L99
# R14
# L82
# """

# input = input.strip().split("\n")

cursor = 50
target = 50
nils = 0
for line in input:
    command, value = line[0], int(line[1:])
    # print(command, value)

    if command == "L":
        target = cursor - value
    elif command == "R":
        target = cursor + value

    while cursor != target:
        if cursor < target:
            cursor += 1
        elif cursor > target:
            cursor -= 1

        if cursor % 100 == 0 or cursor == 0:
            nils += 1

print("nils:", nils)