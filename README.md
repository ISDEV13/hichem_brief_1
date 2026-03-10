# Analyse de Sentiment - FastAPI + Streamlit
---

## Description

Cette application permet d'analyser le sentiment d’un texte en anglais en utilisant le modèle **VADER** de NLTK.  

Elle est composée de deux parties :  

1. **API FastAPI** : reçoit un texte via une requête POST et renvoie les scores de sentiment :  

   - `neg` : proportion de mots négatifs  
   - `neu` : proportion de mots neutres  
   - `pos` : proportion de mots positifs  
   - `compound` : score global du sentiment (de -1 à 1)  

2. **Interface Streamlit** : permet à l’utilisateur de saisir un texte, d’envoyer la requête à l’API et d’afficher les résultats de manière interactive.

---

## Fonctionnalités

- Analyse de sentiment avec VADER
- Validation automatique des données via **Pydantic**
- Journalisation complète avec **Loguru** (API + Streamlit)
- Interface utilisateur simple et interactive
- Gestion des erreurs côté API et Streamlit

---

## Prérequis

- Python 3.10+  
- Git (optionnel)  

---

## Installation

1. **Cloner le projet :**

```bash
git clone https://github.com/ISDEV13/hichem_brief_1.git
cd sentiment