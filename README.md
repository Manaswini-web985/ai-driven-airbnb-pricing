# 🏠 AI-Driven Smart Pricing, Review Intelligence & Fraud Detection System for Airbnb Listings

An AI-powered web application that helps Airbnb hosts and guests make better decisions by predicting listing prices, analyzing customer reviews, and identifying potentially fraudulent listings using Machine Learning.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web_App-black?logo=flask)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?logo=scikitlearn)
![License](https://img.shields.io/badge/License-Educational-green)

---

# 📌 Project Overview

The Airbnb market is highly competitive, making it difficult for hosts to determine optimal pricing and for guests to identify trustworthy listings.

This project leverages **Machine Learning** to provide intelligent insights through:

- 💰 Smart Price Prediction
- 😊 Customer Review Intelligence
- 🚨 Fraud Detection
- 📊 Interactive Data Visualization

The application is developed using **Python, Flask, Scikit-learn, HTML, CSS, Pandas, NumPy, and Matplotlib**.

---

# 🚀 Features

### 💰 Smart Price Prediction
Predict Airbnb listing prices using:

- Bathrooms
- Bedrooms
- Beds
- Guest Capacity
- Amenities Count
- Ratings

### 📊 Price Analysis Dashboard

Visualizes:

- Feature Correlation
- Feature Importance
- Average Airbnb Price
- Key Factors Affecting Price

### 😊 Review Intelligence

Analyzes customer reviews to provide useful insights into listing quality.

### 🚨 Fraud Detection

Assists in identifying suspicious Airbnb listings using machine learning techniques.

---

# 🛠️ Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- Joblib
- HTML5
- CSS3

---

# 📁 Dataset

The project uses a preprocessed Airbnb dataset containing listing information such as:

- Price
- Bathrooms
- Bedrooms
- Beds
- Guest Capacity
- Amenities
- Ratings

The dataset is cleaned and preprocessed before training the machine learning model.

---

# 📂 Project Structure

```
AI-Driven-Airbnb-Pricing/
│
├── static/
│   ├── charts/
│   ├── plots/
│   ├── Airbnb-1.jpg
│   ├── Airbnb2.jpeg
│   └── style.css
│
├── screenshots/
│   ├── home.png
│   ├── analysis.png
│   ├── problem.png
│   └── project_explanation.png
│
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── problem.html
│   ├── explanation.html
│   ├── price_analysis.html
│   └── result.html
│
├── app.py
├── analysis.py
├── train_model.py
├── price_model.pkl
├── final_airbnb_processed_data.csv
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Manaswini-web985/ai-driven-airbnb-pricing.git
```

Navigate to the project folder:

```bash
cd ai-driven-airbnb-pricing
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Flask application:

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000/
```

---

# 🌐 Demo

This project currently runs locally using the Flask development server.

After starting the application with:

```bash
python app.py
```

Visit:

```
http://127.0.0.1:5000/
```

---

# 🤖 Machine Learning Model

**Algorithm Used**

- Random Forest Regressor

**Input Features**

- Bathrooms
- Bedrooms
- Beds
- Guests
- Amenity Count
- Rating

**Output**

- Predicted Airbnb Listing Price

---

# 📊 Data Visualization

The application automatically generates:

- 📈 Feature Correlation Chart
- 🥧 Feature Importance Pie Chart
- 💵 Average Airbnb Price
- 📌 Top Factors Affecting Listing Prices

---

# 📷 Application Screenshots

### 🏠 Home Page

![Home](screenshots/home.png)

### ❓ Problem Statement

![Problem](screenshots/problem.png)

### 📖 Project Explanation

![Explanation](screenshots/project_explanation.png)

### 📊 Price Analysis

![Analysis](screenshots/analysis.png)

---

# 🎯 Future Enhancements

- Deep Learning Models
- NLP-based Sentiment Analysis
- Advanced Fraud Detection
- Interactive Dashboard
- Location-based Price Prediction
- Cloud Deployment
- Live Airbnb API Integration

---

# 👩‍💻 Author

**Manaswini M**

- GitHub: https://github.com/Manaswini-web985

---

# 📜 License

This project is developed for educational and learning purposes.