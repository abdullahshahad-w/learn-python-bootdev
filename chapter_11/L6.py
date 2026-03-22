def find_missing_ids(first_ids, second_ids):
    set1 = set()
    set2 = set()

    for id in first_ids:
        set1.add(id)

    for id in second_ids:
        set2.add(id)

    return set1 - set2
