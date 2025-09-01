import streamlit as st
import re
import requests
from dotenv import dotenv_values    
config = dotenv_values(".env")



WEB_HOOK_URL = config["WEB_HOOK_URL"]


def is_email_valid(email):
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(email_pattern, email) is not None


def contact_form():
    with st.form("contact_form"):
        st.header("Contact Us")
        name = st.text_input("Your Name:")
        email = st.text_input("Your Email:")
        message = st.text_area("Your Message:")
    
        submitted = st.form_submit_button("Submit")
    
        if submitted:
            if not WEB_HOOK_URL:
                st.error("Webhook URL is not configured. Please contact the site administrator.")
                st.stop()
            if not name:
                st.error("Please enter your name.")
                st.stop()
            if not email:
                st.error("Please enter your email.")
                st.stop()
            if not is_email_valid(email):
                st.error("Please enter a valid email address.")
                st.stop()
            if not message:
                st.error("Please enter your message.")
                st.stop()
            data ={"email": email, "name": name, "message": message}
            response = requests.post(WEB_HOOK_URL, json=data)
            if response.status_code != 200:
                st.success("You message was sent successfully.")
            else:
                st.error("There was an error submitting the form. Please try again later.")
                st.stop()
            st.success("Thank you for reaching out! We will get back to you soon.")
        