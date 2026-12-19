
from collections import Counter

# Training sentences
sentences = [
    "I study NLP",
    "I study Python",
    "I like NLP"
]

# Combine all sentences
words = " ".join(sentences).lower().split()

# Count each word (unigram count)
word_counts = Counter(words)

# Create bigrams
bigrams = []

for sentence in sentences:
    sentence_words = sentence.lower().split()

    for i in range(len(sentence_words) - 1):
        bigrams.append((sentence_words[i], sentence_words[i + 1]))

# Count each bigram
bigram_counts = Counter(bigrams)

# Calculate bigram probabilities
bigram_prob = {}

for bigram, count in bigram_counts.items():
    first_word = bigram[0]
    bigram_prob[bigram] = count / word_counts[first_word]

print("Bigram Probabilities:")

for bigram, probability in bigram_prob.items():
    print(bigram, "=", probability)

# Calculate probability of each sentence
print("\nSentence Probabilities:")

for sentence in sentences:
    sentence_words = sentence.lower().split()
    probability = 1

    for i in range(len(sentence_words) - 1):
        bigram = (sentence_words[i], sentence_words[i + 1])
        probability *= bigram_prob.get(bigram, 0)

    print(sentence, "=", probability)