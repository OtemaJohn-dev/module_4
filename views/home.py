import streamlit as st
from contact import contact_form
st.title("Medical AI Agentic System")

st.write("Welcome to the Medical AI Agentic System. This platform is designed to assist doctors, patients, and pharmacists in managing medical information and providing AI-driven insights.")


st.write("\n")
st.header("For Assistance Contact:")


@st.dialog("Contact Me")
def show_contact_form():
    contact_form()
    

col1, col2 = st.columns(2, gap="medium", vertical_alignment="center")

with col1:
    st.image("images/doctor.jpeg")
    st.header("Doctor Otema John")
    
with col2:
    st.header("Contact Information")
    st.write("Feel free to talk to your senior doctors fro better health..........Am always here for you.")
    
    if st.button("Contact Doctor Otema John"):
        show_contact_form()
        
st.write("\n")
st.header("Services Offered:")
st.markdown("""
            We are dedicated to walking with you on your cancer journey, offering support, care, and guidance every step of the way:

- Personalized Medical Guidance;  Get clear, reliable answers to your health-related questions.

- Treatment Support;  Understand your treatment options, medications, and possible side effects.

- Nutrition & Lifestyle Advice; Learn about healthy diets and lifestyle tips that support recovery and wellbeing.

- Mental & Emotional Care; Access resources for stress management, counseling, and emotional support.

- Appointment & Medication Reminders; Stay on track with your treatment schedule.

- Community & Peer Support; Connect with other patients who share similar experiences.

- Educational Resources; Easy-to-understand information about cancer, treatments, and self-care.

- Confidential & Safe; Your health information is always private and protected.
            """)

st.write("\n")
st.success("Thank you for reaching out! ")
st.balloons()
    