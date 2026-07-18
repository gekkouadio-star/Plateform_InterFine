import streamlit as st
import requests

st.title("📄 Documents")

uploaded_file = st.file_uploader(
    "Télécharger un bilan PDF",
    type=["pdf"]
)

if uploaded_file:

    if st.button("Uploader"):

        files = {
            "file": (
                uploaded_file.name,
                uploaded_file,
                "application/pdf"
            )
        }

        response = requests.post(
            "http://127.0.0.1:8000/api/v1/documents/upload",
            files=files
        )

        st.json(response.json())
