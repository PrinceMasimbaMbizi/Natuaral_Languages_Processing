# Import libraries
import nltk
import spacy

# Download tokenizer resources
nltk.download('punkt')
nltk.download('punkt_tab')

from nltk.tokenize import sent_tokenize, word_tokenize

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Read text file
with open("sample.txt", "r") as file:
    text = file.read()

print("Original Text:\n")
print(text)

# Sentence Tokenization
print("\n==============================")
print("Sentence Tokenization")
print("==============================")

sentences = sent_tokenize(text)

for sentence in sentences:
    print(sentence)

# Word Tokenization
print("\n==============================")
print("Word Tokenization")
print("==============================")

words = word_tokenize(text)

print(words)

# spaCy Tokenization
print("\n==============================")
print("spaCy Tokenization")
print("==============================")

doc = nlp(text)

for token in doc:
    print(token.text)