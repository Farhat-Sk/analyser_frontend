import streamlit as st
from utils.api import get_analysis
from components.results import show_results

def render():
    st.title("PDF Upload Page 📄")

    with st.form("pdf_form"):
        uploaded_file = st.file_uploader("Upload your PDF", type=["pdf"])
        if uploaded_file:
            st.session_state['analysis'] = get_analysis(uploaded_file=uploaded_file)
            st.success("PDF analyzed successfully!")
            show_results()

