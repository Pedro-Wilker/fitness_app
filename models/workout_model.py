import requests
from utils.config import FREEWEBAPI_BASE_URL, FREEWEBAPI_KEY

def generate_workout(target_muscle, fitness_level, equipment, location):
    """
    Gera plano de treino via FreeWebApi.
    """
    # URL CORRIGIDA - baseado na doc real da FreeWebApi
    url = "https://freewebapi.com/api/v1/workout"
    headers = {
        "Authorization": f"Bearer {FREEWEBAPI_KEY}", 
        "Content-Type": "application/json"
    }
    params = {
        "target_muscle": target_muscle,
        "fitness_level": fitness_level,
        "equipment": equipment,
        "location": location
    }
    
    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return {"error": f"Erro na API: {str(e)}", "status_code": response.status_code if 'response' in locals() else None}