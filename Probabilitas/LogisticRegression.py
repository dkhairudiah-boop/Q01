import numpy as np
from sklearn.linear_model import LogisticRegression
import matplotlib.pyplot as plt

# Data
X = np.array([1, 2, 3, 4, 5, 6]).reshape(-1, 1)
y = np.array([0, 0, 1, 1, 1, 1])

# Model
model = LogisticRegression()
model.fit(X, y)

# Hasil
print("Intercept (β0):", model.intercept_[0])
print("Koefisien (β1):", model.coef_[0][0])

# Prediksi
X_baru = np.array([[3.5], [7]])
proba = model.predict_proba(X_baru)[:, 1]
print("Probabilitas:", proba)