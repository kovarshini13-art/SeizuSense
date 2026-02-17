import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import pickle

np.random.seed(42)

# Generate larger synthetic dataset
heart_rates = np.random.randint(60, 180, 1000)
movements = np.random.randint(0, 15, 1000)

labels = []

for hr, mv in zip(heart_rates, movements):
    if hr > 130 and mv > 9:
        labels.append(1)
    else:
        labels.append(0)

df = pd.DataFrame({
    "heart_rate": heart_rates,
    "movement": movements,
    "seizure": labels
})

X = df[["heart_rate", "movement"]]
y = df["seizure"]

model = RandomForestClassifier(n_estimators=100)
model.fit(X, y)

with open("seizure_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Improved model trained and saved!")
