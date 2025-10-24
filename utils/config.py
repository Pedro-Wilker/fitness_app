import os
from dotenv import load_dotenv

load_dotenv()  # Carrega variáveis de .env

# Configs das APIs
FREEWEBAPI_BASE_URL = "https://api.freewebapi.com/v1/workout"  # Baseado na doc; ajuste se necessário
NUTRITIONIX_BASE_URL = "https://trackapi.nutritionix.com/v2/natural/nutrients"

FREEWEBAPI_KEY = os.getenv("FREEWEBAPI_KEY")
NUTRITIONIX_APP_ID = os.getenv("NUTRITIONIX_APP_ID")
NUTRITIONIX_APP_KEY = os.getenv("NUTRITIONIX_APP_KEY")

if not all([FREEWEBAPI_KEY, NUTRITIONIX_APP_ID, NUTRITIONIX_APP_KEY]):
    raise ValueError("Chaves de API ausentes no .env! Cadastre-se nas APIs.")