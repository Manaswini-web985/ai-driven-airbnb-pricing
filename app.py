from flask import Flask, render_template, request
import joblib
import numpy as np
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from analysis import run_analysis

app = Flask(__name__)

# Load model
model = joblib.load("price_model.pkl")

try:
    nltk.data.find('sentiment/vader_lexicon.zip')
except LookupError:
    nltk.download('vader_lexicon')
sid = SentimentIntensityAnalyzer()

# Pages
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/problem")
def problem():
    return render_template("problem.html")

@app.route("/explanation")
def explanation():
    return render_template("explanation.html")

@app.route("/price_analysis")
def price_analysis():
    results = run_analysis()
    return render_template(
        "price_analysis.html",
        avg_price=results["avg_price"],
        top_features=results["top_features"],
        correlation_img="/static/plots/price_corr.png",
        piechart_img="/static/charts/price_pie.png"
    )

# Prediction
@app.route("/predict", methods=["POST"])
def predict():
    try:
        bathrooms = float(request.form['bathrooms'])
        beds = float(request.form['beds'])
        bedrooms = float(request.form['bedrooms'])
        guests = float(request.form['guests'])
        amenity_count = float(request.form['amenity_count'])
        rating = float(request.form['rating'])
        review_text = request.form['review']

        features = np.array([[bathrooms, beds, bedrooms, guests, amenity_count, rating]])
        prediction = model.predict(features)[0]

        low = prediction * 0.9
        high = prediction * 1.1

        # Sentiment
        score = sid.polarity_scores(review_text)['compound']
        if score > 0.5:
            sentiment = "Highly Positive 😍"
        elif score > 0:
            sentiment = "Positive 🙂"
        elif score < -0.5:
            sentiment = "Highly Negative 😡"
        elif score < 0:
            sentiment = "Negative 😞"
        else:
             sentiment = "Neutral 😐"

        if score < 0:
            insight = "Customer dissatisfaction detected. Improve service."
        else:
            insight = "Customers are generally satisfied."
        # Fraud
        fraud = "No Fraud ✅"

        if rating < 3 and prediction > 10000:
            fraud = "⚠️ High price with low rating"

        elif amenity_count < 3 and prediction > 8000:
            fraud = "⚠️ Overpriced with fewer amenities"

        elif score < -0.5 and prediction > 9000:
            fraud = "⚠️ Negative reviews but high price"

        return render_template(
            "result.html",
    price=int(prediction),
    low=int(low),
    high=int(high),
    sentiment=sentiment,
    insight=insight,
    fraud=fraud
)
        
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    app.run(debug=True)