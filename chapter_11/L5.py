def count_vowels(text):
    all_vowel_set = {"a", "e", "i", "o", "u", "A", "E", "I", "O", "U"}

    unique_vowel_set = set()
    counter = 0

    for char in text:
        if char in all_vowel_set:
            unique_vowel_set.add(char)
            counter += 1

    return counter, unique_vowel_set
