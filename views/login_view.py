import streamlit as st
from models.auth_model import hash_password, create_token
from utils.database import add_user, get_user

def render_login():
    st.title("🔐 Login / Cadastro")
    
    tab1, tab2 = st.tabs(["Login", "Cadastro"])
    
    with tab1:
        username = st.text_input("Usuário")
        password = st.text_input("Senha", type="password")
        if st.button("Entrar"):
            user = get_user(username)
            if user and user[3] == hash_password(password):  # user[3] = password_hash
                token = create_token(user[0])  # user[0] = id
                st.session_state['token'] = token
                st.session_state['user_id'] = user[0]
                st.session_state['username'] = user[1]
                st.success(f"Bem-vindo, {user[1]}!")
                st.rerun()
            else:
                st.error("Usuário ou senha inválidos.")
    
    with tab2:
        new_username = st.text_input("Novo Usuário")
        new_email = st.text_input("Email")
        new_password = st.text_input("Nova Senha", type="password")
        if st.button("Cadastrar"):
            user_id = add_user(new_username, new_email, hash_password(new_password))
            if user_id:
                token = create_token(user_id)
                st.session_state['token'] = token
                st.session_state['user_id'] = user_id
                st.session_state['username'] = new_username
                st.success(f"Cadastrado! Bem-vindo, {new_username}.")
                st.rerun()
            else:
                st.error("Usuário ou email já existe.")