from collections import Counter
from pathlib import Path

input_path = Path(__file__).parents[1] / "input.txt"

colors = ("r", "v", "b", "g", "y", "o")

count = Counter()


def solution():
    with open(input_path, "r") as input:
        stops = input.read()
    for stop in stops:
        count[stop] += 1

    new_program = ""
    steps = 0

    for index, color in enumerate(colors):
        first_leap = 6 if index == 0 else 5
        times = count[color]
        new_program += color * times
        steps += first_leap + 6 * (times - 1)

    return new_program, steps


if __name__ == "__main__":
    print(solution())
