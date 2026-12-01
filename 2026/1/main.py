from puzzle_input import example, puzzle_input

def string_to_int_list(input: str) -> list[int]:
    return [int(x) for x in input.split()]


def multipy_list_ints(input: list[int]) -> int:
    answer = 1
    for i in input:
        answer *= i
    return answer


def main():
    
    try:
        puzzle = int(input("Hi there, type 0 to try the example and 1 to try the puzzle input! "))
    except ValueError:
        print("Invalid input! Run the file again and retry.")
        return
    except:
        print("Something went wrong.")
        return
    
    if puzzle == 0:
        ids = string_to_int_list(example)
    if puzzle == 1:
        ids = string_to_int_list(puzzle_input)

    common_dict = {}
    for id in ids:
        common_dict[id] = ids.count(id)

    most_common_three = (sorted(common_dict, key=common_dict.get, reverse=True)[:3])
    least_common_three = (sorted(common_dict, key=common_dict.get)[:3])

    print(f"""Three Most Common IDs multiplied = {multipy_list_ints(most_common_three)}\nThree Least Common IDs multiplied = {multipy_list_ints(least_common_three)}""")

main()   
    