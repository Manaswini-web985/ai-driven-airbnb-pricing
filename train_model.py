import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import joblib

# Load dataset
df = pd.read_csv("final_airbnb_processed_data.csv")

# Features
features = ['bathrooms', 'beds', 'bedrooms', 'guests', 'amenity_count', 'rating']
X = df[features]
y = df['price']

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = RandomForestRegressor(n_estimators=150, random_state=42)
model.fit(X_train, y_train)

# Save model (IMPORTANT)
joblib.dump(model, "price_model.pkl")

print("Model trained and saved successfully ✅")