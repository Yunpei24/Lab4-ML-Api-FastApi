import os

from dotenv import load_dotenv

load_dotenv()

LOGISTIC_MODEL = os.getenv("LOGISTIC_MODEL")
RF_MODEL = os.getenv("RF_MODEL")
MODELS_DIR = os.getenv("MODELS_DIR")
API_KEY = os.getenv("X-API-Key")