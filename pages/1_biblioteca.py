
import base64
from pathlib import Path

import streamlit as st


# ==========================================
# CONFIGURAÇÕES
# ==========================================

st.set_page_config(
    page_title="Biblioteca da ATENA",
    page_icon="📚",
    layout="wide",
)

BASE_DIR = Path(__file__).resolve().parent.parent

CENARIO = BASE_DIR / "assets" / "biblioteca" / "cenario.png"


# ==========================================
# CARREGAR CENÁRIO
# ==========================================

if CENARIO.exists():

    imagem = base64.b64encode(
        CENARIO.read_bytes()
    ).decode("utf-8")

    fundo = f"""
        background-image:
            linear-gradient(
                rgba(15, 5, 28, 0.22),
                rgba(15, 5, 28, 0.48)
            ),
            url("data:image/png;base64,{imagem}");
    """

else:
    fundo = "background: #160b25;"


# ==========================================
# IDENTIDADE VISUAL
# ==========================================

st.markdown(
    f"""
    <style>

    .stApp {{
        {fundo}
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}

    [data-testid="stHeader"] {{
        background: rgba(15, 5, 28, 0.25);
    }}

    .bloco-biblioteca {{
        background: rgba(24, 10, 39, 0.88);
        border: 1px solid rgba(207, 126, 255, 0.65);
        border-radius: 18px;
        padding: 22px;
        margin-bottom: 18px;
        box-shadow: 0 5px 25px rgba(0, 0, 0, 0.25);
    }}

    .titulo-biblioteca {{
        color: #f5d8ff;
        font-family: Georgia, serif;
        font-size: 38px;
        font-weight: bold;
    }}

    .subtitulo {{
        color: #e5c6f8;
        font-size: 16px;
    }}

    h1, h2, h3 {{
        color: #f5dfff !important;
    }}

    p, label {{
        color: #f0e2fa;
    }}

    div.stButton > button {{
        background: rgba(91, 35, 119, 0.9);
        color: white;
        border: 1px solid #c77aff;
        border-radius: 12px;
        min-height: 45px;
    }}

    div.stButton > button:hover {{
        background: rgba(133, 53, 166, 0.95);
        border-color: #f1c0ff;
        color: white;
    }}

    [data-testid="stTextInput"] input {{
        background: rgba(35, 17, 49, 0.95);
        color: white;
    }}

    [data-testid="stExpander"] {{
        background: rgba(28, 12, 43, 0.88);
        border: 1px solid rgba(194, 120, 240, 0.45);
        border-radius: 12px;
    }}

    </style>
    """,
    unsafe_allow_html=True,
)


# ==========================================
# CABEÇALHO
# ==========================================

st.markdown(
    """
    <div class="bloco-biblioteca">
        <div class="titulo-biblioteca">
            📚 Biblioteca da ATENA
        </div>
        <div class="subtitulo">
            Um pequeno universo de conhecimento,
            histórias e descobertas.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ==========================================
# NAVEGAÇÃO
# ==========================================

col_voltar, col_espaco = st.columns([1, 4])

with col_voltar:
    st.page_link(
        "app.py",
        label="🏠 Voltar à sala principal",
        use_container_width=True
    )


st.divider()


# ==========================================
# BOAS-VINDAS
# ==========================================

st.markdown(
    """
    <div class="bloco-biblioteca">
        <h2>🌙 Bem-vinda à minha biblioteca!</h2>
        <p>
            Aqui é onde guardamos ideias, conhecimentos
            e histórias interessantes.
        </p>
        <p>
            Escolha uma estante e vamos explorar.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ==========================================
# ESTANTES
# ==========================================

st.subheader("✨ Nossas estantes")

estantes = {
    "🐈‍⬛ Programação": (
        "Python, desenvolvimento de software, "
        "bancos de dados e tecnologia."
    ),
    "🔮 Inteligência Artificial": (
        "Inteligência artificial, automação "
        "e engenharia de prompts."
    ),
    "📖 Literatura": (
        "Romances, fantasia, ficção e histórias."
    ),
    "🌌 Conhecimento": (
        "Filosofia, ciência, história e curiosidades."
    ),
    "🪄 Estudos": (
        "Anotações, materiais e conteúdos para aprender."
    ),
}

colunas = st.columns(2)

for indice, (nome, descricao) in enumerate(estantes.items()):

    with colunas[indice % 2]:

        with st.container(border=True):

            st.markdown(f"### {nome}")
            st.write(descricao)

            with st.expander("Explorar esta estante"):
                st.info(
                    "Esta estante está pronta para receber "
                    "seus livros e materiais."
                )


# ==========================================
# CANTINHO DE LEITURA
# ==========================================

st.divider()

st.markdown(
    """
    <div class="bloco-biblioteca">
        <h2>☕ Cantinho de leitura</h2>
        <p>
            Um lugar tranquilo para estudar,
            registrar pensamentos e organizar ideias.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

anotacao = st.text_area(
    "✍️ Escreva uma anotação:",
    placeholder="Uma ideia, uma frase ou algo que você aprendeu...",
    height=130,
    key="anotacao_biblioteca"
)

if st.button("Guardar anotação", use_container_width=True):

    if anotacao.strip():
        st.session_state["ultima_anotacao"] = anotacao.strip()
        st.success("Anotação guardada nesta sessão!")
    else:
        st.warning("Escreva alguma coisa primeiro.")

if "ultima_anotacao" in st.session_state:

    with st.expander("📜 Minha última anotação"):
        st.write(st.session_state["ultima_anotacao"])


# ==========================================
# RODAPÉ
# ==========================================

st.divider()

st.caption(
    "🌙 Biblioteca da ATENA | "
    "Onde cada descoberta abre uma nova porta."
)
