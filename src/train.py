import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestRegressor

from preprocess import load_data, preprocess

# Load data
df = load_data("data/train.csv")
df = preprocess(df)

# Text vectorization
vectorizer = TfidfVectorizer(max_features=5000)
X_text = vectorizer.fit_transform(df['journal_text'])

# Metadata features
meta_cols = ['sleep_hours', 'energy_level', 'stress_level']
X_meta = df[meta_cols].values

# Combine features
from scipy.sparse import hstack
X = hstack([X_text, X_meta])

# Emotion model
model_state = LogisticRegression(max_iter=200)
model_state.fit(X, df['emotional_state'])

# Intensity model
model_intensity = RandomForestRegressor()
model_intensity.fit(X.toarray(), df['intensity'])

# Save models
joblib.dump(model_state, "models/state_model.pkl")
joblib.dump(model_intensity, "models/intensity_model.pkl")
joblib.dump(vectorizer, "models/vectorizer.pkl")

print("✅ Training completed!")