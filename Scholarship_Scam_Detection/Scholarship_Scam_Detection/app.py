import streamlit as st
import pickle
import pandas as pd


# Load trained model
model = pickle.load(open("fraud_model.pkl", "rb"))


# Streamlit Title
st.title("🎓 Scholarship Scam Detection System")

st.write("Enter scholarship details to check whether it is real or fake.")


# User Inputs

amount = st.number_input(
    "Scholarship Amount",
    min_value=0
)


application_fee = st.selectbox(
    "Application Fee",
    ["No", "Yes"]
)


website_security = st.selectbox(
    "Website Security",
    ["HTTPS", "HTTP"]
)


social_media = st.selectbox(
    "Official Social Media Presence",
    ["Yes", "No"]
)


# Prediction Button

if st.button("Check Scholarship"):

    # Convert input into numbers
    input_data = pd.DataFrame({
        "Scholarship_Amount": [amount],
        "Application_Fee": [
            0 if application_fee == "No" else 1
        ],
        "Website_Security": [
            1 if website_security == "HTTPS" else 0
        ],
        "Social_Media": [
            1 if social_media == "Yes" else 0
        ]
    })


    prediction = model.predict(input_data)


    if prediction[0] == 0:
        st.success("✅ Legitimate Scholarship")
        st.write("This scholarship appears to be safe.")
        
    else:
        st.error("❌ Fraudulent Scholarship Detected")
        st.write("This scholarship may be suspicious.")
        

# Footer
st.write("---")
st.write("Developed using Machine Learning & Streamlit")
st.write("Scholarship Fraud Detection System © 2026")