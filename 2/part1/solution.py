from itertools import chain, cycle
from pathlib import Path

input_path = Path(__file__).parents[1] / "input.txt"

colors = cycle(("r", "o", "y", "g", "b", "v"))


def solution():
    with open(input_path, "r") as input:
        data = input.read()
        stops = chain(data)
        steps = 0
        current_location = next(colors)
        for stop in stops:
            while True:
                current_location = next(colors)
                steps += 1
                if current_location == stop:
                    break
        return steps


if __name__ == "__main__":
    print(solution())
