from puzzle_input import puzzle_input


def multipy_list_ints(input: list[int]) -> int:
    answer = 1
    for i in input:
        answer *= i
    return answer


def main():
    ids = [int(x) for x in puzzle_input.split()]

    common_dict = {}
    for id in ids:
        common_dict[id] = ids.count(id)

    most_common_three = (sorted(common_dict, key=common_dict.get, reverse=True)[:3])
    least_common_three = (sorted(common_dict, key=common_dict.get)[:3])

    print(f"""Three Most Common IDs multiplied = {multipy_list_ints(most_common_three)}\nThree Least Common IDs multiplied = {multipy_list_ints(least_common_three)}""")

main()   
  
