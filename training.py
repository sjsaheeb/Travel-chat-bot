import json
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

from nlp import preprocess

# Load intents
with open("intents.json", "r", encoding='utf-8') as file:
    data = json.load(file)

patterns = []
tags = []

# Extract patterns and tags
for intent in data["intents"]:
    for pattern in intent["patterns"]:

        cleaned_pattern = preprocess(pattern)

        patterns.append(cleaned_pattern)
        tags.append(intent["tag"])

# TF-IDF Vectorization
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(patterns)

# Train model
model = MultinomialNB()

model.fit(X, tags)

# Save trained model
pickle.dump(model, open("models/model.pkl", "wb"))

# Save vectorizer
pickle.dump(vectorizer, open("models/vectorizer.pkl", "wb"))

print("Model trained successfully!")