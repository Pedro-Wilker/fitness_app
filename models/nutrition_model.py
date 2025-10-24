import requests
from utils.config import NUTRITIONIX_BASE_URL, NUTRITIONIX_APP_ID, NUTRITIONIX_APP_KEY

def get_nutrients(food_query):
    """
    Calcula nutrientes via Nutritionix (natural language).
    Ex: food_query = "1 banana + 200g frango grelhado".
    Retorna: Dict com totals (calorias, carbs, protein, fat).
    """
    url = NUTRITIONIX_BASE_URL
    headers = {
        "x-app-id": NUTRITIONIX_APP_ID,
        "x-app-key": NUTRITIONIX_APP_KEY,
        "Content-Type": "application/json"
    }
    data = {"query": food_query}  # POST body baseado na doc v2.0
    
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        result = response.json()
        return result["foods"][0]["nf_total"] if result["foods"] else {"error": "Nenhum alimento encontrado"}
    except requests.RequestException as e:
        return {"error": f"Erro na API de Nutrição: {str(e)}"}