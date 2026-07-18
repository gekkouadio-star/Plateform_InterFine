import streamlit as st
import requests

st.title("REGISTER")

email = st.text_input("Email")

password = st.text_input(
    "Mot de passe",
    type="password"
)

role = st.selectbox(
    "Rôle",
    [
        "PME",
        "BANK",
        "INVESTOR",
        "ADMIN"
    ]
)

if st.button("CRÉER UN COMPTE"):

    try:

        response = requests.post(
            "http://127.0.0.1:8000/api/v1/auth/register",
            json={
                "email": email,
                "password": password,
                "role": role
            }
        )

        if response.status_code in [200, 201]:

            st.success(
                "✅ Compte créé avec succès"
            )

            st.json(response.json())

        else:

            st.error(
                f"Erreur : {response.text}"
            )

    except Exception as e:

        st.error(
            f"Impossible de joindre le serveur : {e}"
        )