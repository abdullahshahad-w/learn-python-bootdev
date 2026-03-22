def remove_duplicates(spells):
    spell_set = set()
    unique_list = []
    for spell in spells:
        spell_set.add(spell)

    for spell in spell_set:
        unique_list.append(spell)

    return unique_list
