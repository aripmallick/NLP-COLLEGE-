
import nltk
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('punkt_tab')

# Step 1: Initialize Porter Stemmer
stemmer = PorterStemmer()

# Step 2: Input 
# sentence
text = "The boys are playing football and the girls are dancing."

# Step 3: Tokenization
words = word_tokenize(text)

# Step 4: Morphological analysis using stemming
print("Original Word\tRoot Word")

for word in words:
    #if word.isalpha():
        root = stemmer.stem(word)
        print(word, "--->", root)
