import streamlit as st
import requests

st.title("📊 Analyse Complète")

if st.button("Lancer l'analyse"):

    response = requests.post(
        "http://127.0.0.1:8000/api/v1/full-analysis"
    )

    result = response.json()

    st.subheader("Résultat")

    st.metric(
        "Credit Score",
        result["credit_score"]
    )

    st.metric(
        "PD (%)",
        result["pd"]
    )

    st.metric(
        "Risque",
        result["risk"]
    )

    st.subheader(
        "Financeurs recommandés"
    )

    for lender in result[
        "recommended_lenders"
    ]:

        st.write(
            f"✅ {lender['name']} "
            f"({lender['compatibility']}%)"
        )

    st.subheader(
        "Données financières"
    )

    st.json(
        result["financials"]
    )