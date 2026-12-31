import joblib
import pandas as pd
import streamlit as st

st.title("Crop Recommendation System")

try:
    model = joblib.load("crop_model.pkl")
except Exception as e:
    st.error(f"Could not load the model: {e}")
    st.stop()

values = {
    "N": st.number_input("Nitrogen (N)", 0, 140, 90),
    "P": st.number_input("Phosphorus (P)", 5, 145, 42),
    "K": st.number_input("Potassium (K)", 5, 205, 43),
    "temperature": st.number_input("Temperature (°C)", 8.0, 44.0, 20.9),
    "humidity": st.number_input("Humidity (%)", 14.0, 100.0, 82.0),
    "ph": st.number_input("Soil pH", 3.5, 10.0, 6.5),
    "rainfall": st.number_input("Rainfall (mm)", 20.0, 300.0, 202.9),
}

if st.button("Recommend Crop"):
    try:
        probs = model.predict_proba(pd.DataFrame([values]))[0]
        top = pd.Series(probs, index=model.classes_).nlargest(3)
        st.success(f"Recommended crop: {top.index[0]}")
        st.write("Top 3 suggestions")
        st.dataframe(top.rename("Probability"))
    except Exception as e:
        st.error(f"Prediction failed: {e}")

st.caption("For educational use only.")
