from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

# Load trained model
model = joblib.load("model.pkl")

@app.route("/", methods=["GET"])
def home():
    return """
    <h1>Welcome to my ML API!</h1>
    <p>Use <b>POST /predict</b> with JSON to get predictions.</p>
    <p>Or <a href='/predict'>click here</a> to use the web form.</p>
    """

@app.route("/predict", methods=["GET", "POST"])
def predict():
    if request.method == "GET":
        # Show simple HTML form for testing in browser
        return """
        <h2>Enter Features for Prediction</h2>
        <form method="post" action="/predict">
            <label>Features (comma-separated):</label><br>
            <input type="text" name="features" value="5.1, 3.5, 1.4, 0.2"><br><br>
            <input type="submit" value="Predict">
        </form>
        """

    elif request.method == "POST":
        try:
            if request.is_json:
                # Request from API client (Postman, curl, etc.)
                data = request.get_json()
                features = data["features"]
            else:
                # Request from browser form
                features = list(map(float, request.form["features"].split(",")))

            prediction = model.predict([features])
            return jsonify({"prediction": prediction.tolist()})
        except Exception as e:
            return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
