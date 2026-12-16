import streamlit as st
import csv
from pathlib import Path
import html

pasta_atual = Path(__file__).parent
arquivo = pasta_atual / "registros.csv"

st.title("📖 Meu Diário Cinematográfico")
st.write("Registre os filmes que você assistiu e guarde suas impressões sobre cada história.")

with st.form("formulario_diario", clear_on_submit=True):

    nome_filme = st.text_input("Qual filme você assistiu?")
    data_filme = st.date_input("Quando você assistiu?")

    genero_filme = st.selectbox(
        "Qual é o gênero do filme?",
        ["Drama", "Romance", "Comédia", "Aventura", "Terror", "Outro"]
    )

    nota_filme = st.slider("Que nota você dá para esse filme?", 0, 10, 5)
    comentario = st.text_area("O que você achou do filme?")

    enviar = st.form_submit_button("🎬 Salvar no meu diário", use_container_width=True)

if enviar:
    if nome_filme.strip() == "":
        st.warning("Digite o nome do filme!")
    else:
        with open(arquivo, "a", newline="", encoding="utf-8") as arquivo_csv:
            escritor = csv.writer(arquivo_csv)
            escritor.writerow([nome_filme, data_filme, genero_filme, nota_filme, comentario])

        st.success("Filme salvo no seu diário!")

if arquivo.exists():
    st.subheader("🎞️ Filmes que já assisti")

    with open(arquivo, "r", encoding="utf-8") as arquivo_csv:
        leitor = csv.reader(arquivo_csv)
        registros = list(leitor)

    tabela = """
    <table>
        <tr>
            <th>Filme</th>
            <th>Data</th>
            <th>Gênero</th>
            <th>Nota</th>
            <th>Comentário</th>
        </tr>
    """

    for registro in registros:
        tabela += "<tr>"
        for item in registro:
            tabela += f"<td>{html.escape(str(item))}</td>"
        tabela += "</tr>"

    tabela += "</table>"

    st.markdown(tabela, unsafe_allow_html=True)
