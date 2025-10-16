# ------------------------------------------------------------
# 🌼 Iris Flower Prediction Web App
# ------------------------------------------------------------

import streamlit as st
import pandas as pd
import joblib
from sklearn.datasets import load_iris

# Load trained model & scaler
model = joblib.load("iris_model.pkl")
scaler = joblib.load("scaler.pkl")
iris = load_iris()

# Streamlit UI
st.title("🌼 Iris Flower Prediction App")
st.write("Predict Iris Species using Machine Learning (Logistic Regression Model)")
st.markdown("Enter sepal and petal measurements to predict the Iris species.")

# Input fields
st.subheader("🔹 Enter Flower Measurements")
sepal_length = st.number_input("Sepal Length (cm)", min_value=0.0, max_value=10.0, value=5.1)
sepal_width  = st.number_input("Sepal Width (cm)", min_value=0.0, max_value=10.0, value=3.5)
petal_length = st.number_input("Petal Length (cm)", min_value=0.0, max_value=10.0, value=1.4)
petal_width  = st.number_input("Petal Width (cm)", min_value=0.0, max_value=10.0, value=0.2)

# Prepare input as DataFrame
input_data = pd.DataFrame([[sepal_length, sepal_width, petal_length, petal_width]],
                          columns=iris.feature_names)

# Predict button
if st.button("🔍 Predict"):
    # Scale input
    input_scaled = scaler.transform(input_data)
    # Predict species
    prediction = model.predict(input_scaled)
    predicted_class = iris.target_names[prediction[0]]

    # Display result
    st.success(f"The predicted Iris species is: **{predicted_class.capitalize()}** 🌸")

# Footer
st.markdown("---")
st.markdown("✅ Developed by **Saravana Sundaram S** — Streamlit Deployment Demo")
