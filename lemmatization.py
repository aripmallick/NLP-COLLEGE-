import nltk
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
import nltk
nltk.download('punkt_tab')
nltk.download('wordnet')
text="The students are studying and playing games."
#Tokenizations
words=word_tokenize(text)
#Create lemmatizer
lemmatizer=WordNetLemmatizer()
#Perform lemmatization
lemmatized_words=[lemmatizer.lemmatize(word) for word in words]
#Display results
print("Original Words: ")
print(words)
print("\nAfter Lemmatized Words: ")
print(lemmatized_words)