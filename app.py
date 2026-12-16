import streamlit as st

st.set_page_config(
    page_title="Cinelovers",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Cinelovers")
st.subheader("Um espaço para quem ama histórias.")
st.write("Descubra filmes, registre suas opiniões e organize seu próprio diário cinematográfico!")
st.image("https://images.unsplash.com/photo-1489599849927-2ee91cede3ba", use_container_width=True)
st.page_link("pages/explorar.py", label="🍿 Explorar filmes")
st.page_link("pages/diario.py", label="📖 Meu diário")