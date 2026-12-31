
def repeated_ids(ids):
    check_list = {}
    repeat_list = []
    for id in ids:
        if id in check_list and check_list[id] == 1:
            repeat_list.append(id)
            check_list[id] +=1
        elif id not in check_list:
            check_list[id] = 1
    return repeat_list


print(repeated_ids(["A", "B", "B", "C", "A", "B", "C"]))
# ["B", "A", "C"]

print(repeated_ids(["X", "X", "X"]))
# ["X"]

print(repeated_ids(["a", "A"]))
# []

print(repeated_ids([]))
# []