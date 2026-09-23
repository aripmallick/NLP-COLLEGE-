import nltk 
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize
nltk.download
#input text
text="The students are studying and playing games."

#Tokenize
words=word_tokenize(text)
#Create stemmer
stemmer=PorterStemmer()
#Perform stemming
stemmed_words=[stemmer.stem(word) for word in words]
#Display results
print("Original Words: ")
print(words)
print("\nAfter Stemmed Words: ")
print(stemmed_words)
