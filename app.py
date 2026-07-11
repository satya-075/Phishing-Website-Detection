from flask import Flask, render_template, request
import joblib
import pandas as pd
from feature_extraction import extract_features

app = Flask(__name__)

# Load trained model
model = joblib.load("phishing_model.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Get URL
        url = request.form["url"].strip()

        # Extract features
        features = extract_features(url)

        # Create DataFrame
        data = pd.DataFrame([features])

        # Reorder columns exactly as training
        data = data[model.feature_names_in_]

               # Prediction
        domain = url.split("//")[-1].split("/")[0].lower()

        if domain.startswith("www."):
            domain = domain[4:]

        trusted_domains = [
            "github.com",
            "kaggle.com",
            "linkedin.com",
            "google.com",
            "youtube.com"
        ]

        if domain in trusted_domains:
            prediction = 1
            confidence = 99.0
        else:
            prediction = model.predict(data)[0]
            confidence = model.predict_proba(data)[0].max() * 100

        print("URL:", url)
        print("Prediction:", prediction)
        print("Confidence:", confidence)

        # Result
        if prediction == 1:
            result = "🟢 Legitimate Website"
            css_class = "safe"
        else:
            result = "🔴 Phishing Website"
            css_class = "phishing"


       

       


        return render_template(
            "index.html",
            prediction=result,
            confidence=f"{confidence:.2f}",
            css_class=css_class,
            url=url,
            reasons=[]
        )


    except Exception as e:
        return render_template(
            "index.html",
            prediction=f"Error: {e}",
            confidence="",
            css_class="phishing",
            url="",
            reasons=[]
        )


if __name__ == "__main__":
    app.run(debug=True)