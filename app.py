import streamlit as st
import pickle

# Load saved model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# App title
st.title("AI Scam Message Detector")

st.write("Detect scam and phishing messages using Machine Learning.")

# User input
user_input = st.text_area("Enter a message")

# Predict button
if st.button("Check Message"):

    # Convert text
    transformed_text = vectorizer.transform([user_input])

    # Predict
    prediction = model.predict(transformed_text)

    # Output result
    if prediction[0] == 1:
        st.error("⚠️ Scam Message Detected")
    else:
        st.success("✅ Safe Message")