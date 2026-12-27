TEXT = "the cat sat on the mat and the cat ate the fish and the dog sat on the rug"
WORDS = TEXT.split()

TEST_WORDS = [
    ("the", "cat"),
    ("sat", "on"),
    ("and", "the"),
    ("dog", "sat"),
    ("pizza", "the"),
    ("cat", "ate"),
]

def build_bigrams(words):
    model = {}
    for current, following in zip(words, words[1:]):
        if current not in model:
            model[current] = {}

        if following not in model[current]:
            model[current][following] = 0

        model[current][following] += 1

    return model

BIGRAMS = build_bigrams(WORDS)
print("PART 1: Bigrams")
print(BIGRAMS.get("the"), BIGRAMS.get("pizza", "not found"))

def probabilities(word):
    result = {}
    counts = BIGRAMS.get(word, {})
    total = sum(counts.values())

    for next_word, count in counts.items():
        result[next_word] = count / total

    return result

print("\nPART 2: Probabilities")
print({w: round(p, 2) for w, p in probabilities("the").items()})

def predict(word):
    words = probabilities(word)
    if not words:
        return "the"
    else:
        return max(words, key=words.get)

print("\nPART 3: Predict")
print(predict("the"), "|", predict("pizza"))

print("\nPART 4: Test all words")
mistakes = 0

for word, wanted in TEST_WORDS:
    answer = predict(word)

    if answer != wanted:
        mistakes += 1

    print(word, "->", answer)

print(f"Mistakes: {mistakes} out of {len(TEST_WORDS)}")