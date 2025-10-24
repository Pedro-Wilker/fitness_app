import streamlit as st

def render_home():
    st.title("🏋️‍♂️ Fitness Routine & Diet Planner")
    st.write("Crie sua rotina de treino e plano de dieta saudável!")

    # Formulário de Treino
    with st.form("workout_form"):
        st.subheader("Rotina de Treino")
        target_muscle = st.selectbox("Grupo Muscular", ["chest", "back", "legs", "arms", "core"])
        fitness_level = st.selectbox("Nível de Fitness", ["beginner", "intermediate", "advanced"])
        equipment = st.selectbox("Equipamentos", ["bodyweight", "dumbbells", "barbell"])
        location = st.selectbox("Local", ["home", "gym"])
        submit_workout = st.form_submit_button("Gerar Rotina")

    # Formulário de Dieta
    with st.form("diet_form"):
        st.subheader("Plano de Dieta")
        food_query = st.text_input("Descreva sua refeição (ex: 1 banana + 200g frango)", "Café da manhã saudável")
        submit_diet = st.form_submit_button("Analisar Nutrientes")

    return {
        "workout": (target_muscle, fitness_level, equipment, location, submit_workout),
        "diet": (food_query, submit_diet)
    }