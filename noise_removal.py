import re
import re

text = """i love #python and #nlp!
visit [https://www.example.com](https://www.example.com)
this is an email.test@example.com
python is very useful@college."""

print("Original text")
print(text)

# Remove hashtags
text = re.sub(r'#\w+', '', text)

# Remove URLs
text = re.sub(r'https?://\S+|www\.\S+', '', text)

# Remove email addresses
text = re.sub(r'\S+@\S+', '', text)

# Remove @username
text = re.sub(r'@\w+', '', text)

# Remove extra spaces and newlines
text = re.sub(r'\s+', ' ', text).strip()

print("\nCleaned text")
print(text)