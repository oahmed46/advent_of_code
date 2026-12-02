# run part 2 for complete answer

from puzzle_input import puzzle_input

starting_position = "r"

def calculate_total_distance(input):
    
    current_position = starting_position
    distance = 0

    for i in input:
        distance += pos_to_distance_dict(current_position)[i]
        current_position = i
    return distance

def calculate_distance_dict(input):
    new = input.copy()
    for current_position in new.keys():
        new[current_position] -= 1
        if new[current_position] == 0:
            new[current_position] = 6
    return new


def pos_to_distance_dict(input):
    if input == "r":
        return red
    if input == "o":
        return orange
    if input == "y":
        return yellow
    if input == "g":
        return green
    if input == "b":
        return blue
    if input == "v":
        return violet


red = {
    "r": 6,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

orange = calculate_distance_dict(red)
yellow = calculate_distance_dict(orange)
green = calculate_distance_dict(yellow)
blue = calculate_distance_dict(green)
violet = calculate_distance_dict(blue)


print(calculate_total_distance(puzzle_input))