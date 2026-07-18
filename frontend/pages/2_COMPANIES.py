import streamlit as st
import requests

st.title("🏢 Création PME")

company_name = st.text_input(
    "Nom de l'entreprise"
)

rccm = st.text_input(
    "RCCM"
)

sector = st.text_input(
    "Secteur"
)

city = st.text_input(
    "Ville"
)

if st.button("Créer PME"):

    response = requests.post(
        "http://127.0.0.1:8000/api/v1/companies/",
        json={
            "company_name": company_name,
            "rccm": rccm,
            "sector": sector,
            "city": city
        }
    )

    st.json(response.json())