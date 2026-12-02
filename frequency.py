from sklearn.feature_extraction.text import TfidfVectorizer

Documents = [
    "I love natural language processing",
    "i love Machine Learning",
    "Natural language processing is interesting"]

vectorizer= TfidfVectorizer()
Tfidf_matrix=vectorizer.fit_transform(Documents)
words=vectorizer.get_feature_names_out()
print("words")
print(words)
print("\nTF-IDF Matrix: ")
print(Tfidf_matrix.toarray())