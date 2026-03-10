from fastapi import FastAPI, HTTPException
from nltk.sentiment import SentimentIntensityAnalyzer
from pydantic import BaseModel
from loguru import logger


app = FastAPI()
sia = SentimentIntensityAnalyzer()

class Texte(BaseModel):
    texte: str
    
logger.add("logs/sentiment_api.log", rotation="500 MB", level="INFO")

@app.post("/analyser_sentiment/")
async def analyser_sentiment(texte_object: Texte):

    sentiment = sia.polarity_scores(texte_object.texte)
 
    result = {
            "neg": sentiment["neg"],
            "neu": sentiment["neu"],
            "pos": sentiment["pos"],
            "compound": sentiment["compound"],
        }
    
    logger.info(f"Résultats: {result}")
    return result



    
 




