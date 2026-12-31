def first_usable(values):
    for index, value in enumerate(values):
        try:
            int_value = int(value)
            if int_value >= 0 and int_value <= 5:
                return (index, int_value)
        except:
            continue



print(first_usable(["bad", "8", "0", "3"]))
# (2, 0)

print(first_usable(["05", "1"]))
# (0, 5)

print(first_usable(["", "-1", "2.5"]))
# None

print(first_usable([]))
# None