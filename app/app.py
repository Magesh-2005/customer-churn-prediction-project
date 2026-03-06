import streamlit as st
import pandas as pd
import joblib
import os
import matplotlib.pyplot as plt

# Page settings
st.set_page_config(page_title="Customer Churn Prediction", layout="centered")

# Get current file directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Model paths
model_path = os.path.join(BASE_DIR, "..", "models", "churn_model.pkl")
columns_path = os.path.join(BASE_DIR, "..", "models", "model_columns.pkl")

# Load model
model = joblib.load(model_path)

# Load feature columns
model_columns = joblib.load(columns_path)

# Title
st.title("📊 Customer Churn Prediction")

st.write("Enter customer details to predict churn")

st.divider()

# Input layout
col1, col2 = st.columns(2)

with col1:
    tenure = st.slider("Tenure (months)", 0, 72)

with col2:
    monthly_charges = st.number_input("Monthly Charges", 0.0, 200.0)

st.divider()

# Predict button
if st.button("Predict", use_container_width=True):

    input_data = pd.DataFrame({
        "tenure": [tenure],
        "MonthlyCharges": [monthly_charges]
    })

    # Add missing columns
    for col in model_columns:
        if col not in input_data:
            input_data[col] = 0

    # Reorder columns
    input_data = input_data[model_columns]

    # Prediction
    prediction = model.predict(input_data)[0]

    # Probability
    probability = model.predict_proba(input_data)[0][1]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.error("⚠ Customer is likely to churn")
    else:
        st.success("✅ Customer will stay")

    st.write(f"**Churn Probability:** {round(probability*100,2)} %")

st.divider()

# Feature Importance
if hasattr(model, "feature_importances_"):

    st.subheader("Feature Importance")

    importances = model.feature_importances_

    feature_df = pd.DataFrame({
        "Feature": model_columns,
        "Importance": importances
    })

    feature_df = feature_df.sort_values(by="Importance", ascending=False)

    st.bar_chart(feature_df.set_index("Feature"))
