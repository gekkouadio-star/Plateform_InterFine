# 💰 InterFine AI

## Plateforme intelligente d'intermédiation financière pour les PME de l'UEMOA

InterFine AI est une plateforme d'analyse financière intelligente conçue pour faciliter l'accès au financement des PME en automatisant l'évaluation du risque de crédit.

La plateforme permet d'analyser les documents financiers d'une entreprise, de calculer un score de crédit, d'estimer la probabilité de défaut (PD) et de recommander les financeurs les plus adaptés.

---

# Objectifs

InterFine AI vise à :

- Faciliter l'accès au financement des PME
- Réduire le temps d'analyse des dossiers de financement
- Automatiser l'évaluation du risque crédit
- Aider les institutions financières à prendre des décisions plus rapidement
- Favoriser l'inclusion financière dans l'espace UEMOA

---

# Fonctionnalités

## Authentification

- Création de compte
- Connexion JWT
- Gestion des utilisateurs

## Gestion des PME

- Création d'entreprise
- Consultation des entreprises

## Demandes de financement

- Création de demandes
- Suivi des demandes

## Gestion documentaire

- Upload de documents PDF
- Stockage des documents

## Analyse documentaire

- Extraction de texte depuis les PDF
- Analyse des données financières

## Credit Scoring

- Calcul automatique du score de crédit

## Probability of Default (PD)

- Estimation du risque de défaut

## Détection de fraude

- Détection d'incohérences financières

## Matching Financeurs

- Recommandation automatique de financeurs

## Rapport de risque

- Génération d'un rapport synthétique

---

# Workflow InterFine

```text
Création de compte
        ↓
Connexion
        ↓
Création PME
        ↓
Upload Bilan PDF
        ↓
Extraction Automatique
        ↓
Analyse Financière
        ↓
Credit Score
        ↓
Probability of Default
        ↓
Détection de Fraude
        ↓
Matching Financeurs
        ↓
Rapport de Risque

## Lancement ou exécution

python -m uvicorn backend.app.main:app --reload

streamlit run frontend/app.py