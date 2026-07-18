import streamlit as st
import plotly.graph_objects as go

st.title("📊 Dashboard InterFine")

credit_score = 645
pd = 9.5

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Credit Score", credit_score)

with col2:
    st.metric("PD (%)", pd)

with col3:
    st.metric("Risque", "HIGH")

fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=credit_score,
    title={"text": "Score Crédit"},
    gauge={
        "axis": {"range": [0, 1000]},
        "bar": {"color": "darkblue"},
        "steps": [
            {"range": [0, 500], "color": "red"},
            {"range": [500, 700], "color": "orange"},
            {"range": [700, 1000], "color": "green"}
        ]
    }
))

st.plotly_chart(fig, use_container_width=True)