import streamlit as st

def render_diet(nutrients):
    if "error" in nutrients:
        st.error(nutrients["error"])
        return
    
    st.subheader("🍎 Análise Nutricional")
    col1, col2, col3, col4 = st.columns(4)
    with col1: st.metric("Calorias", f"{nutrients.get('calories', 0):.0f}")
    with col2: st.metric("Proteínas", f"{nutrients.get('protein', 0):.0f}g")
    with col3: st.metric("Carboidratos", f"{nutrients.get('carbohydrates_total', 0):.0f}g")
    with col4: st.metric("Gorduras", f"{nutrients.get('fat_total', 0):.0f}g")