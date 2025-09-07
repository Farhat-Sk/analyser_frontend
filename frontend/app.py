import streamlit as st
from components import form_page, pdf_page

st.set_page_config(page_title="Streamlit App", layout="wide")

tab1, tab2 = st.tabs(["📝 Form Page", "📄 PDF Upload Page"])

with tab1:
    form_page.render()

with tab2:
    pdf_page.render()
