import streamlit as st

home_page=st.Page(
    page="views/home.py",
    title="Home",
    icon="🏡",
    default=True,
)

doc_page=st.Page(
    page="views/doc.py",
    title="Doctors Page",
    icon="👨‍⚕️",
)    

pat_page=st.Page(
    page="views/patient.py",
    title="Patients Page",
    icon="🧑‍🤝‍🧑",
)

pharm_page=st.Page(
    page="views/pharm.py",
    title="Pharmacists Page",
    icon="💊",
)

pg=st.navigation(
    {
        "Hospital_Info":[home_page],
        "Hospital_Users":[doc_page, pat_page, pharm_page],
    }
)

st.logo("images/logo.jpeg")
st.sidebar.text("Your Health, Our Priority, 🤝")
pg.run()