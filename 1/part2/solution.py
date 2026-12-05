from pathlib import Path
from math import prod
from collections import Counter

input_path = Path(__file__).parents[1] / 'input.txt'

def solution():
    count = Counter()

    with open(input_path, "r") as input:
        for line in input:
            value = line.strip("\n")
            count[value] += 1

    least_three = count.most_common()[:-4:-1]
    
    as_numbers = tuple(int(values[0]) for values in least_three)

    return prod(as_numbers)


if __name__ == "__main__":
    print(solution())
