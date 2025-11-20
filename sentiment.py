FOLDER STRUCTURE:-

sentiment-analyzer/
│ app.py
│ requirements.txt
└── templates/
    └── index.html

PYTHON CODE APP.PY:-

from flask import Flask, render_template, request, jsonify
from transformers import pipeline

app = Flask(__name__)

sentiment = pipeline("sentiment-analysis")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    text = request.form.get("text")
    if not text:
        return jsonify({"error": "No text received"}), 400
    
    result = sentiment(text)[0]
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)

INDEX.HTML:-

<!DOCTYPE html>
<html>
<head>
  <title>AI Sentiment Analyzer</title>
</head>
<body style="text-align:center; font-family:Arial; margin-top:50px;">
  <h1>AI Sentiment Analyzer</h1>
  <form id="form">
    <textarea id="text" rows="6" cols="60" placeholder="Type something..."></textarea><br><br>
    <button type="submit">Analyze</button>
  </form>

  <h3 id="result"></h3>

  <script>
    document.getElementById("form").addEventListener("submit", async (e) => {
      e.preventDefault();
      const text = document.getElementById("text").value;
      const data = new FormData();
      data.append("text", text);

      const res = await fetch("/predict", { method: "POST", body: data });
      const json = await res.json();

      if (res.ok) {
        document.getElementById("result").innerText = 
          `Sentiment: ${json.label} | Score: ${json.score.toFixed(2)}`;
      } else {
        document.getElementById("result").innerText = json.error;
      }
    });
  </script>
</body>
</html>
