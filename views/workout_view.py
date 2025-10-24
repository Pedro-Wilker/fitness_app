import streamlit as st

def render_workout(workout_data):
    if "error" in workout_data:
        st.error(workout_data["error"])
        return
    
    st.subheader("📋 Sua Rotina de Treino")
    for exercise in workout_data.get("exercises", []):
        st.write(f"**{exercise['name']}**: {exercise['sets']} sets de {exercise['reps']} reps")
    st.success(f"Duração total: {workout_data.get('total_duration', '30')} min")