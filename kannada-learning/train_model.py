import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer #Term Frequency–Inverse Document Frequency
from sklearn.linear_model import LogisticRegression       #text classification
import joblib        #save and load trained models and vectorizers

# Load dataset
df = pd.read_csv("exercises.csv")

# Features = Kannada words, Labels = English translations
X = df["kannada_word"]
y = df["english_translation"]

# Vectorize Kannada text
vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(X)

# Train classifier
model = LogisticRegression()
model.fit(X_vec, y)

# Save model + vectorizer
joblib.dump(model, "exercise_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")

print("✅ Model trained and saved!")
