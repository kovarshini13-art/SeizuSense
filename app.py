from flask import Flask, jsonify
import pickle
import random
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Load trained model
with open("seizure_model.pkl", "rb") as f:
    model = pickle.load(f)

# Connect to SQLite database
conn = sqlite3.connect("data.db", check_same_thread=False)
cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    heart_rate INTEGER,
    movement REAL,
    probability REAL,
    timestamp TEXT
)
""")
conn.commit()

# Dummy sensor data (replace later with wearable)
def get_sensor_data():
    heart_rate = random.randint(60, 150)
    movement = random.uniform(0, 10)
    return heart_rate, movement

@app.route("/status")
def status():
    heart_rate, movement = get_sensor_data()

    probability = model.predict_proba([[heart_rate, movement]])[0][1]
    seizure = probability > 0.5
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Store in database
    cursor.execute(
        "INSERT INTO records (heart_rate, movement, probability, timestamp) VALUES (?, ?, ?, ?)",
        (heart_rate, movement, probability, timestamp)
    )
    conn.commit()

    return jsonify({
        "heart_rate": heart_rate,
        "movement": movement,
        "seizure_detected": int(seizure),
        "probability": round(probability * 100, 2),
        "timestamp": timestamp
    })

@app.route("/history")
def history():
    cursor.execute("SELECT id, probability FROM records")
    rows = cursor.fetchall()

    data = []
    for row in rows:
        data.append({
            "id": row[0],
            "probability": round(row[1] * 100, 2)
        })

    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
