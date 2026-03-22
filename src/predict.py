import pandas as pd
import joblib

from preprocess import load_data, preprocess
from decision import decide_action, decide_time

from scipy.sparse import hstack

# Load models
model_state = joblib.load("models/state_model.pkl")
model_intensity = joblib.load("models/intensity_model.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")

# Load test data
df = load_data("data/test.csv")
df = preprocess(df)

# Features
X_text = vectorizer.transform(df['journal_text'])
meta_cols = ['sleep_hours', 'energy_level', 'stress_level']
X_meta = df[meta_cols].values

X = hstack([X_text, X_meta])

# Predictions
state_pred = model_state.predict(X)
probs = model_state.predict_proba(X)
confidence = probs.max(axis=1)

intensity_pred = model_intensity.predict(X.toarray())
intensity_pred = intensity_pred.round().clip(1, 5)

# Decision
actions = []
times = []
uncertain = []

for i in range(len(df)):
    action = decide_action(
        state_pred[i],
        intensity_pred[i],
        df['stress_level'].iloc[i],
        df['energy_level'].iloc[i]
    )

    time = decide_time(
        state_pred[i],
        intensity_pred[i],
        df['time_of_day'].iloc[i]
    )

    actions.append(action)
    times.append(time)

    text_len = len(df['journal_text'].iloc[i].split())

if confidence[i] < 0.6 or text_len < 3:
    uncertain.append(1)
else:
    uncertain.append(0)
    
def generate_message(state, action):
    return f"You seem {state}. Try {action} to feel better."

messages = []

for i in range(len(df)):
    msg = generate_message(state_pred[i], actions[i])
    messages.append(msg)
    
    

# Output
output = pd.DataFrame({
    "id": df['id'],
    "predicted_state": state_pred,
    "predicted_intensity": intensity_pred,
    "confidence": confidence,
    "uncertain_flag": uncertain,
    "message": messages,
    "what_to_do": actions,
    "when_to_do": times
})

output.to_csv("outputs/predictions.csv", index=False)

print("✅ Predictions saved!")