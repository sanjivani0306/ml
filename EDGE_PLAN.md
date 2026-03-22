# Edge Deployment Plan — ArvyaX System

## Objective
Deploy the emotional intelligence system on-device (mobile) with low latency and high reliability.

---

## Model Choices

| Component | Model |
|----------|------|
| Text | TF-IDF |
| Emotion | Logistic Regression |
| Intensity | Random Forest |

---

## Why Lightweight Models?

- Fast inference (<100ms)
- Small size (<10MB)
- No internet required
- Easy to interpret

---

## Deployment Pipeline

1. Convert models to ONNX format
2. Load models in mobile app
3. Run inference locally
4. Apply decision engine rules

---

## Latency Considerations

| Step | Time |
|------|-----|
| Text vectorization | ~10ms |
| Prediction | ~20ms |
| Decision logic | ~1ms |

Total: ~30–50ms

---

## Tradeoffs

| Factor | Choice |
|-------|-------|
| Accuracy | Medium |
| Speed | High |
| Privacy | High |

---

## Handling Edge Cases

### 1. Short Text
→ Use metadata fallback

### 2. Missing Values
→ Default values (mean / median)

### 3. Contradictory Inputs
→ Lower confidence score

---

## Future Improvements

- DistilBERT for better text understanding
- Quantization for smaller models
- On-device learning

---

## Key Insight

> Edge systems must prioritize reliability, speed, and privacy  
> over raw model complexity.