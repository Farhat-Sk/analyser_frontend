import streamlit as st
from utils.api import get_analysis
from components.results import show_results

def render():
    st.title("Form Page 📝")

    with st.form("user_form", clear_on_submit=True):
        headline = st.text_input("Headline")
        summary = st.text_area("Summary")
        skills = st.multiselect(
            "Skills",
            ["Python", "SQL", "Machine Learning", "Data Science",
             "JavaScript", "React", "Node.js", "Java", "C++", "Other"]
        )
        experiences = st.text_area("Experiences")
        projects = st.text_area("Projects")

        submitted = st.form_submit_button("Submit")

        if submitted:
            st.session_state.analysis = get_analysis()  # real or mock
            st.success("✅ Form Submitted & Analyzed!")

    show_results()
