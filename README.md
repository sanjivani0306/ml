# 🌿 ArvyaX ML Internship Assignment  
### From Understanding Humans → To Guiding Them

---

## 🧠 Overview

This project builds an **end-to-end emotional intelligence system** that goes beyond prediction.

It performs:

- Emotional understanding from messy human text
- Intensity estimation under uncertainty
- Decision-making (what to do + when to do)
- Uncertainty awareness
- (Bonus) Supportive human-like response

---

## 🚀 System Pipeline

User Input (Text + Metadata)  
→ Text Understanding (TF-IDF)  
→ Emotion Classification (Logistic Regression)  
→ Intensity Prediction (Random Forest)  
→ Decision Engine (Rule-based reasoning)  
→ Uncertainty Modeling  
→ Action + Timing + Response  

---

## 🧩 Key Features

### 1. Emotional Understanding
- Multi-class classification
- Handles noisy and short text inputs

### 2. Intensity Prediction
- Treated as regression (1–5 scale)
- Captures smooth variation in emotional strength

### 3. Decision Engine (Core Contribution)
Hybrid reasoning system:
- ML → perception
- Rules → decision-making

Outputs:
- **What to do** (breathing, rest, deep work, etc.)
- **When to do** (now, later, tonight, etc.)

---

### 4. Uncertainty Awareness
- Confidence score from model probabilities
- Uncertain flag for:
  - Low confidence
  - Very short text

---

### 5. Robustness
Handles:
- Short inputs ("ok", "fine")
- Missing values
- Conflicting signals

---

## ⚙️ Tech Stack

- Python
- Scikit-learn
- Pandas / NumPy
- Joblib

---

## 📁 Project Structure
arvya_ml_project/
│
├── data/
├── src/
│ ├── train.py
│ ├── predict.py
│ ├── preprocess.py
│ ├── decision.py
│
├── models/
├── outputs/
│
├── README.md
├── ERROR_ANALYSIS.md
├── EDGE_PLAN.md
├── requirements.txt


---

## 🛠️ Setup Instructions

```bash
pip install -r requirements.txt

▶️ Run the Project
Train Model
python src/train.py
Generate Predictions
python src/predict.py

📊 Output

Generated file:

outputs/predictions.csv

Columns:

id
predicted_state
predicted_intensity
confidence
uncertain_flag
what_to_do
when_to_do
message 

Feature Understanding
Text captures emotional nuance
Metadata stabilizes predictions under ambiguity
Best performance achieved using combined features

Ablation Study
Model	          Performance
Text Only	      Moderate
Text + Metadata	  Improved

Error Analysis

See ERROR_ANALYSIS.md

Key challenges:

Ambiguous text
Conflicting signals
Noisy labels


Edge Deployment

See EDGE_PLAN.md

Lightweight models
Fast inference (~50ms)
Privacy-friendly (on-device)

Key Insight

Building human-centric AI is not about perfect prediction,
but about handling uncertainty, ambiguity, and imperfect signals.

Future Improvements
Transformer-based embeddings (BERT)
Multi-label emotion detection
Personalized recommendations
Reinforcement learning for adaptive guidance

