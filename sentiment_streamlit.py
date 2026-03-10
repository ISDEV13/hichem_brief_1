import streamlit as st
import requests

from loguru import logger


logger.add("logs/sentiment_streamlit.log", rotation="500 MB", level="INFO")

st.title("Analyse de sentiment")

# Zone de texte
texte = st.text_input("Entrez votre texte ici:")

# Bouton pour analyser
if st.button("Analyser"):
    if texte:
        logger.info(f"Texte saisi: {texte}")
        try:
       
            response = requests.post(
                "http://127.0.0.1:9000/analyser_sentiment/",
                json={"texte": texte}
            )
            response.raise_for_status()
            sentiment = response.json()

         
            st.write("Résultats de l'analyse :")
            st.write(f"Polarité négative : {sentiment['neg']}")
            st.write(f"Polarité neutre : {sentiment['neu']}")
            st.write(f"Polarité positive : {sentiment['pos']}")
            st.write(f"Score composé : {sentiment['compound']}")

            # Interprétation
            if sentiment['compound'] >= 0.05:
                st.write("Sentiment global : Positif 😀")
            elif sentiment['compound'] <= -0.05:
                st.write("Sentiment global : Négatif 🙁")
            else:
                st.write("Sentiment global : Neutre 😐")

            
            logger.info(f"Résultats affichés: {sentiment}")

        except requests.exceptions.RequestException as e:
            st.error(f"Erreur de connexion à l'API : {e}")
            logger.error(f"Erreur de connexion à l'API : {e}")
        except Exception as e:
            st.error(f"Une erreur est survenue : {e}")
            logger.error(f"Erreur : {e}")
    else:
        st.write("Veuillez entrer un texte pour l'analyse.")