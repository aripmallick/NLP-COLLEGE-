import spacy
nlp = spacy.load("en_core_web_sm")
text="The cats were running much faster than the dogs."
# Process the text

doc = nlp(text)
# Extract lemmatized words
lemmatized_words = [token.lemma_ for token in doc]
# Display results
print("Original Words: ",text)
print("lemmatized: ", ".".join(lemmatized_words))
