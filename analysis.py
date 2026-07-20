import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import os
import numpy as np


def run_analysis():
    df = pd.read_csv("final_airbnb_processed_data.csv")

    #  Keep only numeric columns
    df = df.select_dtypes(include=["number"])

    #  Handle missing values
    df = df.fillna(0)

    #  Ensure 'price' exists
    if "price" not in df.columns:
        return {
            "avg_price": 0,
            "top_features": []
        }

    #  Correlation (safe)
    corr = df.corr()["price"].dropna()

    #  Remove self-correlation (price with price = 1)
    if "price" in corr.index:
        corr = corr.drop("price")

    #  Remove zero or invalid values
    corr = corr[corr != 0]

    #  If still empty → avoid crash
    if len(corr) == 0:
        corr = pd.Series([1], index=["No Data"])

    #  Create folders safely
    os.makedirs("static/plots", exist_ok=True)
    os.makedirs("static/charts", exist_ok=True)

    # BAR CHART
    plt.figure(figsize=(8, 6))
    corr.sort_values().plot(kind="barh")
    plt.title("Factors Affecting Airbnb Price")
    plt.savefig("static/plots/price_corr.png", bbox_inches="tight")
    plt.close()

    #  PIE CHART (SAFE)
    plt.figure(figsize=(8, 8))
    plt.pie(corr.abs(), labels=corr.index, autopct='%1.1f%%')
    plt.title("Feature Importance")
    plt.savefig("static/charts/price_pie.png", bbox_inches="tight")
    plt.close()

    #  Average price safe
    avg_price = df["price"].mean()
    if np.isnan(avg_price):
        avg_price = 0

    #  Top features safe
    top_features = list(corr.abs().sort_values(ascending=False).head(3).index)

    return {
        "avg_price": round(avg_price, 2),
        "top_features": top_features
    }