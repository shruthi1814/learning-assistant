import streamlit as st
import requests

st.title("🧠 AI Learning Path - Send to n8n")

# ✉️ Email Input
email = st.text_input("Enter your email address")

# 🎯 Learning Inputs
topic = st.selectbox("Choose your topic:", ["Data Science", "UI/UX Design", "Python"])
skill_level = st.selectbox("Your skill level:", ["Beginner", "Intermediate", "Advanced"])
time_commitment = st.slider("How many hours per week?", 1, 40, 5)

# 🚀 On Submit
if st.button("Submit to n8n"):
    if not email:
        st.warning("📧 Please enter your email address before submitting.")
    else:
        # Replace with your actual n8n webhook URL
        webhook_url = "https://shruthii.app.n8n.cloud/webhook-test/learning"

        payload = {
            "email": email,
            "topic": topic,
            "skill_level": skill_level,
            "time_commitment": f"{time_commitment} hours/week"
        }

        try:
            res = requests.post(webhook_url, json=payload)
            if res.status_code == 200:
                st.success("🎉 Data sent to n8n successfully!")
            else:
                st.error(f"❌ Failed! Status Code: {res.status_code}")
        except Exception as e:
            st.error(f"Something went wrong: {e}")
