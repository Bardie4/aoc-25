input_data = open("ex.txt").read().splitlines()

def silver(data: list[str]):
    max_jolt = []
    for line in data:
        arr = list(int(i) for i in line)

        indexes = range(len(arr))

        # For each index, check all two-digit combinations
        options = []
        for i in indexes:
            for j in indexes:
                if i < j:
                    two_digit_number = arr[i] * 10 + arr[j]
                    options.append(two_digit_number)

        # print(f"All two-digit combinations for line {line}: {options}")
        max_jolt.append(max(options))

    # print(f"Maximum two-digit numbers for all lines: {max_jolt}")
    # print(f"Total output joltage: {sum(max_jolt)}")

def gold(data: list[str]):

    def max_with_index(lst: list[int]) -> tuple[int, int]:
        value = max(lst)
        index = lst.index(value)
        return index, value

    def find_max_jolt(line: list[int]) -> list[int]:
        LEN = 12
        win_start = 0
        win_stop = LEN

        # Collect 12 biggest values, at lowest index
        jolts = []
        for round in range(0, LEN):
            index, value = max_with_index(line[win_start:win_stop])
            jolts.append(value)
            win_stop = win_stop + (index - win_stop)
            win_start = index

        return jolts

    for line in data:
        _line = [int(char) for char in line]
        print(_line)

        max_jolt = find_max_jolt(_line)

        print(max_jolt)
           
 
    

silver(input_data)

gold(input_data)