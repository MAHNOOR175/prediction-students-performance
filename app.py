import streamlit as st
import pandas as pd
import joblib
import os

st.title("🎓 Student Performance Prediction")
st.write("Decision Tree-based Pass / Fail Prediction")

MODEL_PATH = "student_performance_model.joblib"

if not os.path.exists(MODEL_PATH):
    st.error("❌ Model file not found")
else:
    model = joblib.load(MODEL_PATH)

    math = st.slider("Math Score", 0, 100, 50)
    english = st.slider("English Score", 0, 100, 50)
    urdu = st.slider("Urdu Score", 0, 100, 50)
    science = st.slider("Science Score", 0, 100, 50)
    reading = st.slider("Reading Score", 0, 100, 50)

    if st.button("Predict"):
        df = pd.DataFrame(
            [[math, english, urdu, science, reading]],
            columns=[
                "math score",
                "english score",
                "urdu score",
                "science score",
                "reading score",
            ],
        )

        prediction = model.predict(df)[0]

        if prediction == 1:
            st.success("✅ Student will PASS")
        else:
            st.error("❌ Student will FAIL")
