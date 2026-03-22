def check_ingredient_match(recipe, inventory):
    counter = 0
    missing = []
    for item in recipe:
        if item in inventory:
            counter += 1
        else:
            missing.append(item)

    percentage = (counter / len(recipe)) * 100

    return percentage, missing
