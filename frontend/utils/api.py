import requests
import streamlit as st

BACKEND_URL = "http://localhost:8000"  # FastAPI backend

def get_analysis(profile_data=None, uploaded_file=None):
    """
    Calls backend API to get LinkedIn profile analysis.
    Either provide profile_data (JSON) or uploaded_file (PDF).
    """
    if uploaded_file:
        # Call /upload-pdf
        try:
            files = {"file": (uploaded_file.name, uploaded_file, "application/pdf")}
            response = requests.post(f"{BACKEND_URL}/upload-pdf", files=files)
            response.raise_for_status()
            result = response.json()
            print("Backend PDF analysis:", result)
            return result
        except requests.RequestException as e:
            st.error(f"Error calling /upload-pdf: {e}")
            print("RequestException:", e)
            return {}

    elif profile_data:
        # Call /analyze
        try:
            response = requests.post(f"{BACKEND_URL}/analyze", json=profile_data)
            response.raise_for_status()
            result = response.json()
            print("Backend JSON analysis:", result)
            return result
        except requests.RequestException as e:
            st.error(f"Error calling /analyze: {e}")
            print("RequestException:", e)
            return {}

    else:
        st.error("No data provided for analysis.")
        return {}
