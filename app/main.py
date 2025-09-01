import streamlit as st

home_page=st.Page(
    page="views/home.py",
    title="Home",
    icon="🏠",
    default=True,
)

doc_page=st.Page(
    page="views/doc.py",
    title="Doctors Page",
    icon="👨‍⚕️",
)    

pat_page=st.Page(
    page="views/pat.py",
    title="Patients Page",
    icon="🧑‍🤝‍🧑",
)

pharm_page=st.Page(
    page="views/pharm.py",
    title="Pharmacists Page",
    icon="💊",
)

pg=st.navigation(
    pages=[home_page, doc_page, pat_page, pharm_page]
)
pg.run()