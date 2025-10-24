import streamlit as st
from models.workout_model import generate_workout
from models.nutrition_model import get_nutrients

def process_workout(target_muscle, fitness_level, equipment, location):
    with st.spinner("Gerando rotina..."):
        data = generate_workout(target_muscle, fitness_level, equipment, location)
        return data

def process_diet(food_query):
    with st.spinner("Analisando nutrientes..."):
        data = get_nutrients(food_query)
        return data