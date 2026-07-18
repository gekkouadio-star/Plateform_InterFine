import streamlit as st
import requests

# ==================================================
# LOGIN
# ==================================================

st.title("LOGIN")

# Vérifier si l'utilisateur est déjà connecté
if "token" in st.session_state:
    st.success("Utilisateur déjà connecté")

email = st.text_input(
    "Email"
)

password = st.text_input(
    "Mot de passe",
    type="password"
)

if st.button("SE CONNECTER"):

    try:

        response = requests.post(
            "http://127.0.0.1:8000/api/v1/auth/login",
            json={
                "email": email,
                "password": password
            }
        )

        if response.status_code == 200:

            data = response.json()

            st.session_state["token"] = data["access_token"]

            st.success("Connexion réussie")

        else:

            st.error(
                "❌ Email ou mot de passe invalide"
            )

    except Exception as e:

        st.error(
            f"Erreur de connexion au serveur : {e}"
        )

# ==================================================
# PROFIL UTILISATEUR
# ==================================================

if "token" in st.session_state:

    st.markdown("---")

    st.subheader("UTILISATEUR CONNECTÉ")

    try:

        headers = {
            "Authorization":
            f"Bearer {st.session_state['token']}"
        }

        response = requests.get(
            "http://127.0.0.1:8000/api/v1/auth/me",
            headers=headers
        )

        if response.status_code == 200:

            user = response.json()

            st.success("Profil récupéré")

            st.json(user)

        else:

            st.warning(
                "Impossible de récupérer le profil."
            )

    except Exception as e:

        st.error(
            f"Erreur : {e}"
        )

# ==================================================
# DÉCONNEXION
# ==================================================

if "token" in st.session_state:

    st.markdown("---")

    if st.button("DÉCONNEXION"):

        del st.session_state["token"]

        st.success(
            "Déconnexion réussie"
        )

        st.rerun()