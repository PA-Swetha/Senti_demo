from flask import Flask, request, jsonify

app = Flask(__name__)

def simple_sentiment(text):
    text = text.lower()
    if any(word in text for word in ["good", "great", "awesome", "happy", "love"]):
        return "positive"
    elif any(word in text for word in ["bad", "sad", "hate", "terrible", "angry"]):
        return "negative"
    else:
        return "neutral"

@app.route("/", methods=["GET"])
def home():
    return "Sentiment API is running!"

@app.route("/sentiment", methods=["POST"])
def sentiment():
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error": "Please send JSON with 'text'"}), 400
    result = simple_sentiment(data["text"])
    return jsonify({"sentiment": result})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
