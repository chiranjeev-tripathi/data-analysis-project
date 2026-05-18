import streamlit as st
import pandas as pd
import numpy as np
import pickle

model = pickle.load(open(r"C:\Users\chira\Downloads\Diabetes prediction model-2\diabetes_model.pkl", "rb"))

st.title("Diabetes Prediction System")

pregnancies = st.number_input("Pregnancies")
glucose = st.number_input("Glucose")
bp = st.number_input("Blood Pressure")
skin = st.number_input("Skin Thickness")
insulin = st.number_input("Insulin")
bmi = st.number_input("BMI")
dpf = st.number_input("DPF")
age = st.number_input("Age")

if st.button("Predict"):

    data = np.array([[
        pregnancies,
        glucose,
        bp,
        skin,
        insulin,
        bmi,
        dpf,
        age
    ]])

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("Person is Diabetic")
    else:
        st.success("Person is Not Diabetic")