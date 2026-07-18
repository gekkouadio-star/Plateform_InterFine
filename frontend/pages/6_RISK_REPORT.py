import streamlit as st
import requests

st.title("📄 InterFine Risk Report")

if st.button("Générer le rapport"):

    response = requests.get(
        "http://127.0.0.1:8000/api/v1/risk-report/"
    )

    report = response.json()

    st.subheader(report["company"])

    st.metric(
        "Credit Score",
        report["credit_score"]
    )

    st.metric(
        "PD (%)",
        report["pd"]
    )

    st.metric(
        "Risque",
        report["risk"]
    )

    st.subheader(
        "Financeurs recommandés"
    )

    for lender in report[
        "recommended_lenders"
    ]:
        st.write(f"✅ {lender}")
