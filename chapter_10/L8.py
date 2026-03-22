def get_most_common_enemy(enemies_dict):
    max = 0
    max_name = ""

    for key in enemies_dict:
        if enemies_dict[key] > max:
            max = enemies_dict[key]
            max_name = key

    if max == 0:
        return None
    else:
        return max_name
