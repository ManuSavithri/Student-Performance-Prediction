import streamlit as st
import pickle
import json
import numpy as np
import pandas as pd

import os
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

model_path = os.path.join(BASE_DIR, "models", "model.pkl")
config_path = os.path.join(BASE_DIR, "models", "config.json")

with open(model_path, "rb") as f:
    model = pickle.load(f)

with open(config_path, "r") as f:
    threshold = json.load(f)["threshold"]
# -----------------------------
# Load model and threshold
# -----------------------------

st.set_page_config(page_title="Student Performance Predictor")

st.title("🎓 Student Performance Predictor")
st.write("Predict whether a student is at risk of failing.")

# -----------------------------
# User Inputs
# -----------------------------
gender = st.selectbox("Gender", ["female", "male"])

race = st.selectbox(
    "Race/Ethnicity",
    ["group A", "group B", "group C", "group D", "group E"]
)

parent_edu = st.selectbox(
    "Parental Level of Education",
    [
        "some high school",
        "high school",
        "some college",
        "associate's degree",
        "bachelor's degree",
        "master's degree",
    ],
)

lunch = st.selectbox("Lunch Type", ["standard", "free/reduced"])

test_prep = st.selectbox(
    "Test Preparation Course",
    ["none", "completed"]
)

# -----------------------------
# Prediction
# -----------------------------
if st.button("Predict Risk"):

    input_df = pd.DataFrame([{
        "gender": gender,
        "race/ethnicity": race,
        "parental level of education": parent_edu,
        "lunch": lunch,
        "test preparation course": test_prep,
    }])

    prob_pass = model.predict_proba(input_df)[0][1]
    prob_fail = 1 - prob_pass

    prediction = int(prob_pass >= threshold)

    st.subheader("Result")

    if prediction == 1:
        st.success(f"✅ Likely to PASS (confidence: {prob_pass:.2f})")
    else:
        st.error(f"⚠️ At Risk of FAIL (confidence: {prob_fail:.2f})")

    st.write("**Model Threshold:**", threshold)