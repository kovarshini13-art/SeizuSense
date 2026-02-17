import requests
import matplotlib.pyplot as plt
from flask import Flask

app = Flask(__name__)

@app.route("/")
def dashboard():
    response = requests.get("http://127.0.0.1:5000/history")
    data = response.json()

    if len(data) == 0:
        return "<h2>No data yet. Refresh /status first.</h2>"

    ids = [item["id"] for item in data]
    probabilities = [item["probability"] for item in data]

    plt.figure()
    plt.plot(ids, probabilities)
    plt.xlabel("Record ID")
    plt.ylabel("Seizure Probability (%)")
    plt.title("Seizure Probability Trend")
    plt.savefig("static/graph.png")
    plt.close()

    return """
    <h1>SeizuSense Dashboard</h1>
    <img src="/static/graph.png">
    """

if __name__ == "__main__":
    app.run(port=8000, debug=True)
