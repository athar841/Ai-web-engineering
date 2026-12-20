def word_count(sentence):
    split_sentence = sentence.lower().split(" ")

    counts = {}

    for item in split_sentence:
        if item in counts:
            counts[item] += 1
        else:
            counts[item] = 1

    return counts


print(word_count("the cat and the dog and the bird"))
