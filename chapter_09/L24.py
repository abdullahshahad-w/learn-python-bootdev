def filter_messages(messages):
    removed_sentences = []
    dang_counter_list = []

    for message in messages:
        words = message.split()

        removed_words = []
        dang_counter = 0

        for word in words:
            if word != "dang":
                removed_words.append(word)
            else:
                dang_counter += 1

        removed_sentences.append(" ".join(removed_words))
        dang_counter_list.append(dang_counter)

    return removed_sentences, dang_counter_list