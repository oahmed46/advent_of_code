from part1 import calculate_total_distance, pos_to_distance_dict, starting_position
from puzzle_input import puzzle_input

sequence = puzzle_input
rearranged_sequence = ""
pos = starting_position

for position, i in enumerate(sequence):

    next_index = 0
    next_pos = sequence[0]
    next_value = pos_to_distance_dict(pos)[sequence[0]]

    for x,y in enumerate(sequence):
        current_value = pos_to_distance_dict(pos)[y]
        if current_value > next_value:
            next_index = x
            next_pos = y
            next_value = current_value

    rearranged_sequence += next_pos
    sequence = sequence[:next_index] + sequence[next_index + 1:]

print(calculate_total_distance(rearranged_sequence))