import streamlit as st
from pathlib import Path

pasta_atual = Path(__file__).parent

st.title("🍿 Explore o mundo do cinema")
st.write("Encontre histórias, conheça filmes e descubra sua próxima paixão cinematográfica!")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("A Sociedade dos Poetas Mortos")
    st.write("Um professor inspira seus alunos a questionarem padrões e descobrirem uma nova maneira de enxergar a vida.")
    st.image("https://www.posterpalace.com/cdn/shop/products/dead-poets-society-us-one-sheet-1989-original-release-posterpalacecom-962776.jpg?v=1671387718", caption="A Sociedade dos Poetas Mortos", use_container_width=True)
    st.write("📅 Ano: 1989")
    st.write("🎭 Gênero: Drama")
    st.caption("“Carpe diem” — aproveite o dia.")
    st.link_button("▶ Assistir ao trailer", "https://www.youtube.com/results?search_query=A+Sociedade+dos+Poetas+Mortos+trailer")

with col2:
    st.subheader("As Vantagens de Ser Invisível")
    st.write("Um adolescente encontra amizade, acolhimento e novas experiências ao conhecer um grupo de amigos.")
    st.image(pasta_atual / "poster.avdsi.jpg", caption="As Vantagens de Ser Invisível", use_container_width=True)
    st.write("📅 Ano: 2012")
    st.write("🎭 Gênero: Drama")
    st.caption("Nós aceitamos o amor que achamos que merecemos.")
    st.link_button("▶ Assistir ao trailer", "https://www.youtube.com/results?search_query=As+Vantagens+de+Ser+Invisivel+trailer")

with col3:
    st.subheader("Adoráveis Mulheres")
    st.write("Acompanhe a história de quatro irmãs que crescem, descobrem seus sonhos e enfrentam os desafios da vida juntas.")
    st.image(pasta_atual / "poster.litwom.jpg", caption="Adoráveis Mulheres", use_container_width=True)
    st.write("📅 Ano: 2019")
    st.write("🎭 Gênero: Drama / Romance")
    st.caption("Estou tão cansada de as pessoas dizerem que o amor é a única coisa para a qual uma mulher serve.")
    st.link_button("▶ Assistir ao trailer", "https://www.youtube.com/results?search_query=Adoraveis+Mulheres+2019+trailer")
