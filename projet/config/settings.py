# config/settings.py
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY")
    
    # Paramètres de simulation
    AUDIENCE_VOTE_INTERVAL = 5  # Tous les 5 échanges
    SOUND_EFFECTS_PATH = "assets/sounds/"
    
    # Scripts d'arnaque disponibles
    SCAM_SCRIPTS = [
        "tech_support",
        "fake_bank_call", 
        "phishing_attempt",
        "lottery_scam"
    ]
