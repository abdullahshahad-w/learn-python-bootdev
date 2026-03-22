def join_strings(strings):
    joined_string = ""

    for i in range(0, len(strings)):
        if i == len(strings) - 1:
            joined_string += strings[i]
            break

        joined_string += strings[i] + ","

    return joined_string
