import streamlit as st

# ==================================================
# CONFIGURATION DE LA PAGE
# ==================================================

st.set_page_config(
    page_title="InterFine AI",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# STYLE GLOBAL
# ==================================================

st.markdown("""
<style>

.main-title {
    background-color: #0E1117;
    border: 3px solid #00C853;
    border-radius: 15px;
    padding: 20px;
    text-align: center;
    margin-bottom: 30px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.3);
}

.main-title h1 {
    color: white;
    font-size: 50px;
    font-weight: bold;
    margin-bottom: 10px;
}

.main-title p {
    color: #CCCCCC;
    font-size: 20px;
}

.section-title {
    border: 2px solid #00C853;
    border-radius: 10px;
    background-color: #0E1117;
    color: white;
    text-align: center;
    padding: 10px;
    margin-top: 20px;
    margin-bottom: 20px;
    font-size: 28px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# BANDEAU PRINCIPAL
# ==================================================

st.markdown("""
<div class="main-title">
    <h1>INTERFINE AI</h1>
    <p>
        Plateforme intelligente d'intermédiation financière
        pour les PME de l'UEMOA
    </p>
</div>
""", unsafe_allow_html=True)

st.success(
    "Bienvenue sur InterFine AI, votre assistant intelligent pour l'analyse du risque de crédit."
)

# ==================================================
# OBJECTIF
# ==================================================

st.markdown(
    '<div class="section-title">OBJECTIF</div>',
    unsafe_allow_html=True
)

st.markdown("""
InterFine AI aide les PME à :

- Obtenir une évaluation automatique du risque de crédit
- Analyser les états financiers
- Calculer un Credit Score
- Estimer la Probability of Default (PD)
- Détecter les anomalies financières
- Identifier les financeurs les plus adaptés
""")

# ==================================================
# MODULES DISPONIBLES
# ==================================================

st.markdown(
    '<div class="section-title">MODULES DISPONIBLES</div>',
    unsafe_allow_html=True
)

with st.expander("AFFICHER LES MODULES DE LA PLATEFORME"):

    col1, col2 = st.columns(2)

    with col1:
        st.success("✅ Authentification")
        st.success("✅ Gestion des PME")
        st.success("✅ Demandes de financement")
        st.success("✅ Upload de documents PDF")
        st.success("✅ Extraction des données financières")
        st.success("✅ Credit Scoring")

    with col2:
        st.success("✅ Probability of Default (PD)")
        st.success("✅ Détection de fraude")
        st.success("✅ Matching financeurs")
        st.success("✅ Analyse complète")
        st.success("✅ Dashboard")
        st.success("✅ Rapport de risque")

# ==================================================
# WORKFLOW INTERFINE
# ==================================================

st.markdown(
    '<div class="section-title">WORKFLOW INTERFINE</div>',
    unsafe_allow_html=True
)

with st.expander("AFFICHER LE WORKFLOW COMPLET"):

    workflow = [
        "Connexion",
        "Création PME",
        "Upload Bilan PDF",
        "Extraction Automatique",
        "Analyse Financière",
        "Credit Score",
        "Probability of Default (PD)",
        "Détection de Fraude",
        "Matching Financeurs",
        "Rapport de Risque"
    ]

    for i, step in enumerate(workflow, start=1):
        st.success(f"{i}. {step}")

# ==================================================
# INDICATEURS
# ==================================================

st.markdown(
    '<div class="section-title">INDICATEURS CLÉS</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Modules", "12")

with col2:
    st.metric("API", "FastAPI")

with col3:
    st.metric("Frontend", "Streamlit")

with col4:
    st.metric("Version", "2.0")

# ==================================================
# NAVIGATION
# ==================================================

st.markdown(
    '<div class="section-title">NAVIGATION</div>',
    unsafe_allow_html=True
)

st.info(
    "Utilisez le menu de gauche pour accéder aux modules : Login, Companies, Documents, Analysis, Dashboard et Risk Report."
)

# ==================================================
# PIED DE PAGE
# ==================================================

st.markdown("---")

st.caption(
    "InterFine AI v2.0 • Plateforme intelligente d'intermédiation financière pour les PME de l'UEMOA"
)