import streamlit as st
from views.home_page import render_home
from views.workout_view import render_workout
from views.diet_view import render_diet
from controllers.app_controller import process_workout, process_diet

# Config Streamlit
st.set_page_config(page_title="Fitness App", layout="wide")

# Estado da sessão (para manter dados entre interações)
if "workout_data" not in st.session_state:
    st.session_state.workout_data = None
if "diet_data" not in st.session_state:
    st.session_state.diet_data = None

# Renderiza página home
forms = render_home()

# Processa treino se submetido
workout_params = forms["workout"]
if workout_params[4]:  # submit_workout
    st.session_state.workout_data = process_workout(*workout_params[:4])
    st.rerun()  # Atualiza página

# Processa dieta se submetida
diet_params = forms["diet"]
if diet_params[1]:  # submit_diet
    st.session_state.diet_data = process_diet(diet_params[0])
    st.rerun()

# Renderiza resultados se disponíveis
col1, col2 = st.columns(2)
with col1:
    if st.session_state.workout_data:
        render_workout(st.session_state.workout_data)
with col2:
    if st.session_state.diet_data:
        render_diet(st.session_state.diet_data)