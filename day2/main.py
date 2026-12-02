TEST = False

inputfile = "in.txt"

with open(inputfile) as f:
    input = f.read().strip().split(",")

if TEST:
    input = """11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
    1698522-1698528,446443-446449,38593856-38593862,565653-565659,
    824824821-824824827,2121212118-2121212124"""

    input = input.strip().split(",")

def silver(input: list[str]) -> list[int]:
    bucket = []
    for value in input:
        start, end = map(int, value.split("-"))

        for i in range(start, end + 1):
            i_len = len(str(i))
            if i_len % 2 == 0:
                # first half of integer
                first_half = str(i)[:i_len // 2]
                second_half = str(i)[i_len // 2:]
                if first_half == second_half:
                    bucket.append(i)

    return bucket

def gold(input: list[str]) -> list[int]:
    bucket = []
    for value in input:
        start, end = map(int, value.split("-"))

        for i in range(start, end + 1):
            i_len = len(str(i))
            # grab an increasing window up to the middle
            for j in range(i_len // 2):
                window = str(i)[:j+1]
                rest = str(i)[j+1:]
                # check if the rest of the string is a repeating pattern of the window
                if rest == window * (len(rest) // len(window)):
                    bucket.append(i)
                    break

    return bucket

# bucket = silver(input)
# print(sum(bucket))

bucket = gold(input)
print(bucket)
print(sum(bucket))