import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Load trained model
model_path = Path(__file__).resolve().parent.parent / "models" / "genetic_disorder_model.pkl"
model = joblib.load(model_path)

# Page settings
st.set_page_config(
    page_title="Genetic Disorder Prediction",
    page_icon="🧬",
    layout="centered"
)

st.title("🧬 Genetic Disorder Risk Prediction System")
st.subheader("Welcome to the Genetic Health Assistant!")

st.write("Enter the patient's details to predict the genetic disorder.")

st.divider()

# Patient details
st.header("👤 Patient Details")

age = st.number_input("Patient Age", min_value=0, max_value=120, value=18)

gender = st.selectbox(
    "Gender", ["Select Gender", "Male", "Female", "Other"]
)

st.divider()

# Genetic information
st.header("🧬 Genetic Information")

maternal_genes = st.selectbox(
    "Genes in Mother's Side", ["Select Option", "Yes", "No"]
)

inherited_father = st.selectbox(
    "Inherited from Father", ["Select Option", "Yes", "No"]
)

st.divider()

# Health information
st.header("🩺 Health Information")

blood_test = st.number_input(
    "Blood Cell Count (mcL)", min_value=0.0, value=5.0, step=0.1
)

symptoms = st.text_input(
    "Patient Symptoms (Optional)",
    placeholder="e.g., Muscle weakness"
)

st.divider()

# Prediction
if st.button("🔍 Predict Risk", use_container_width=True):

    if gender == "Select Gender" or maternal_genes == "Select Option" or inherited_father == "Select Option":
        st.warning("Please fill in all required fields.")

    else:
        input_data = pd.DataFrame([{
            "Patient Age": age,
            "Gender": gender,
            "Genes in mother's side": maternal_genes,
            "Inherited from father": inherited_father,
            "Blood cell count (mcL)": blood_test
        }])

        prediction = model.predict(input_data)[0]

        st.success("Prediction Completed!")

        st.subheader("Prediction Result")
        st.write("Predicted Genetic Disorder:")

        st.success(prediction)

        if hasattr(model, "predict_proba"):
            probabilities = model.predict_proba(input_data)[0]
            confidence = max(probabilities) * 100
            st.metric("Model Confidence", f"{confidence:.2f}%")

        st.info("Symptoms are recorded for reference and are not used in this model's prediction.")

st.caption(
    "This application is for educational purposes only and is not a medical diagnosis."
)