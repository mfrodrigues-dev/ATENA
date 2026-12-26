

import base64
from pathlib import Path
from datetime import date

import streamlit as st

from database.connection import Base, engine
from database.models import Task

from modules.tasks.repository import (
    complete_task,
    create_task,
    delete_task,
    get_all_tasks,
)


# ==========================================
# INICIALIZAÇÃO DO BANCO DE DADOS
# ==========================================

Base.metadata.create_all(bind=engine)


# ==========================================
# CONFIGURAÇÕES
# ==========================================

st.set_page_config(
    page_title="ATENA | Assistente Pessoal",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_DIR = Path(__file__).resolve().parent

AVATAR = BASE_DIR / "atena oficial" / "atena.png.png"
BACKGROUND = BASE_DIR / "assets" / "biblioteca" / "cenario.png"


# ==========================================
# CARREGAMENTO DO CENÁRIO
# ==========================================

if BACKGROUND.exists():
    imagem = base64.b64encode(
        BACKGROUND.read_bytes()
    ).decode("utf-8")

    background_css = f"""
        background-image:
            linear-gradient(
                rgba(15, 5, 27, 0.48),
                rgba(15, 5, 27, 0.68)
            ),
            url("data:image/png;base64,{imagem}");
    """
else:
    background_css = "background: #13071e;"


# ==========================================
# IDENTIDADE VISUAL
# ==========================================

st.markdown(
    f"""
    <style>

    .stApp {{
        {background_css}
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}

    .block-container {{
        max-width: 1550px;
        padding-top: 1.4rem;
        padding-bottom: 2rem;
    }}

    h1, h2, h3, h4 {{
        color: #fff0ff !important;
        font-family: Georgia, serif;
    }}

    p, label, span {{
        color: #f4e7f8;
    }}

    /* MARCA */

    .marca-atena {{
        color: #ffe4a0;
        font-family: Georgia, serif;
        font-size: 2.8rem;
        font-weight: bold;
        letter-spacing: 2px;
        line-height: 1.2;
    }}

    .subtitulo-atena {{
        color: #e8cbed;
        font-size: 1.05rem;
        margin-top: 3px;
    }}

    /* MÉTRICAS */

    [data-testid="stMetric"] {{
        background: rgba(42, 13, 58, 0.94);
        border: 1px solid #cf68ec;
        border-radius: 17px;
        padding: 16px;
        min-height: 105px;
        box-shadow: 0 0 15px rgba(196, 67, 245, 0.16);
    }}

    [data-testid="stMetricLabel"] {{
        color: #f3cafa !important;
    }}

    [data-testid="stMetricValue"] {{
        color: white !important;
        font-family: Georgia, serif;
    }}

    /* FORMULÁRIO */

    div[data-testid="stForm"] {{
        background: rgba(31, 9, 45, 0.95);
        border: 1px solid #c65ce9;
        border-radius: 18px;
        padding: 20px;
        box-shadow: 0 0 20px rgba(185, 61, 225, 0.12);
    }}

    input, textarea {{
        background-color: rgba(53, 25, 68, 0.95) !important;
        color: white !important;
        border-color: #bd67df !important;
    }}

    div[data-baseweb="select"] > div {{
        background-color: rgba(53, 25, 68, 0.95);
        border-color: #bd67df;
    }}

    /* CARTÕES */

    [data-testid="stVerticalBlockBorderWrapper"] {{
        background: rgba(34, 11, 48, 0.90);
        border: 1px solid rgba(213, 124, 244, 0.7);
        border-radius: 17px;
    }}

    /* BOTÕES */

    div.stButton > button,
    div.stFormSubmitButton > button,
    div[data-testid="stPageLink"] a {{
        background: rgba(91, 30, 119, 0.96);
        color: white !important;
        border: 1px solid #d66df3;
        border-radius: 12px;
        font-weight: bold;
        transition: 0.2s ease;
    }}

    div.stButton > button:hover,
    div.stFormSubmitButton > button:hover,
    div[data-testid="stPageLink"] a:hover {{
        background: #9b36bd;
        border-color: #ffe0ff;
        box-shadow: 0 0 13px rgba(220, 125, 255, 0.5);
    }}

    /* MENU DE CONFIGURAÇÕES */

    [data-testid="stPopover"] button {{
        border-radius: 12px;
        border: 1px solid #d66df3;
    }}

    /* EXPANSORES */

    [data-testid="stExpander"] {{
        background: rgba(34, 11, 48, 0.92);
        border: 1px solid #bd67df;
        border-radius: 15px;
    }}

    /* FRASE */

    .frase-atena {{
        color: #f2c7f3;
        font-family: Georgia, serif;
        font-style: italic;
        text-align: center;
        padding: 12px 4px;
    }}

    /* RODAPÉ */

    .rodape-atena {{
        color: #e0bce9;
        text-align: center;
        padding: 18px;
        font-family: Georgia, serif;
    }}

    hr {{
        border-color: rgba(219, 133, 255, 0.38);
    }}

    </style>
    """,
    unsafe_allow_html=True,
)


# ==========================================
# CABEÇALHO E NAVEGAÇÃO
# ==========================================

col_marca, col_biblioteca, col_estatisticas, col_config = st.columns(
    [5, 0.8, 0.8, 0.7],
    vertical_alignment="center",
)

with col_marca:
    st.markdown(
        """
        <div class="marca-atena">🌙 ATENA ✦</div>
        <div class="subtitulo-atena">Sua assistente pessoal</div>
        """,
        unsafe_allow_html=True,
    )

with col_biblioteca:
    st.page_link(
        "pages/1_biblioteca.py",
        label="📖",
        help="Abrir Biblioteca",
        use_container_width=True,
    )

with col_estatisticas:
    st.markdown(
        """
        <a href="#resumo" title="Ir para o resumo" style="
            display:block;
            text-align:center;
            padding:9px;
            border:1px solid #cf68ec;
            border-radius:12px;
            background:rgba(53,20,64,0.95);
            color:white;
            text-decoration:none;
            font-size:22px;
        ">▥</a>
        """,
        unsafe_allow_html=True,
    )

with col_config:
    with st.popover("⚙️", use_container_width=True):
        st.markdown("### Configurações")
        st.write("🌙 ATENA — Assistente pessoal")
        st.caption(
            "Mais opções de personalização serão adicionadas futuramente."
        )

st.divider()


# ==========================================
# DADOS DAS TAREFAS
# ==========================================

tarefas = get_all_tasks()

pendentes = [
    tarefa for tarefa in tarefas
    if not tarefa.completed
]

concluidas = [
    tarefa for tarefa in tarefas
    if tarefa.completed
]


# ==========================================
# LAYOUT PRINCIPAL
# ==========================================

col_personagem, col_painel = st.columns(
    [0.95, 1.05],
    gap="large",
)


# ==========================================
# PERSONAGEM ATENA
# ==========================================

with col_personagem:

    st.markdown("### ✦ Sua companheira")

    if AVATAR.exists():
        st.image(
            str(AVATAR),
            width=380,
        )
    else:
        st.warning(
            f"Não encontrei a imagem da ATENA: {AVATAR}"
        )

    with st.container(border=True):

        st.markdown("## ✨ ATENA")

        st.write(
            "Olá! Estou aqui para ajudar você "
            "a organizar suas tarefas."
        )

        st.write(
            "Vamos colocar esse universo em ordem?"
        )

        st.divider()

        st.markdown(
            """
            <div class="frase-atena">
                “Organização também é uma forma de magia.”
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.caption("🐈‍⬛ Sua companheira de organização.")


# ==========================================
# PAINEL DE ATIVIDADES
# ==========================================

with col_painel:

    st.markdown(
        '<div id="resumo"></div>',
        unsafe_allow_html=True,
    )

    st.markdown("### 📊 Resumo das atividades")

    total = len(tarefas)

    col_total, col_pendentes, col_concluidas = st.columns(3)

    col_total.metric("📚 Total", total)
    col_pendentes.metric("⌛ Pendentes", len(pendentes))
    col_concluidas.metric("✓ Concluídas", len(concluidas))

    st.divider()


    # ======================================
    # NOVA TAREFA
    # ======================================

    st.markdown("### ✦ Nova tarefa")

    definir_prazo = st.checkbox(
        "Definir prazo para esta tarefa",
        key="definir_prazo",
    )

    prazo = None

    if definir_prazo:
        prazo = st.date_input(
            "📅 Data limite",
            value=date.today(),
            min_value=date.today(),
            format="DD/MM/YYYY",
        )

    with st.form(
        "form_nova_tarefa",
        clear_on_submit=True,
    ):

        st.markdown("✏️ **Nome da tarefa**")

        titulo = st.text_input(
            "Nome da tarefa",
            placeholder="Ex.: Estudar Python",
            label_visibility="collapsed",
        )

        st.markdown("📝 **Descrição**")

        descricao = st.text_area(
            "Descrição",
            placeholder="Detalhes da tarefa...",
            label_visibility="collapsed",
            height=90,
        )

        st.markdown("📚 **Prioridade**")

        prioridade = st.selectbox(
            "Prioridade",
            options=["Alta", "Média", "Baixa"],
            index=1,
            format_func=lambda valor: {
                "Alta": "🔴 Alta",
                "Média": "🟡 Média",
                "Baixa": "🟢 Baixa",
            }[valor],
            label_visibility="collapsed",
        )

        enviar = st.form_submit_button(
            "✦ Adicionar tarefa ✦",
            use_container_width=True,
        )

    if enviar:

        titulo = titulo.strip()
        descricao = descricao.strip()

        if not titulo:
            st.warning("Informe o nome da tarefa.")

        else:
            try:
                create_task(
                    titulo,
                    descricao or None,
                    priority=prioridade,
                    due_date=prazo,
                )

                st.success("✨ Tarefa adicionada com sucesso!")
                st.rerun()

            except Exception as erro:
                st.error(f"Erro ao cadastrar tarefa: {erro}")


    # ======================================
    # PRAZOS
    # ======================================

    def mostrar_prazo(tarefa):

        prazo_tarefa = tarefa.due_date

        if prazo_tarefa is None:
            st.caption("📅 Sem prazo definido")
            return

        if isinstance(prazo_tarefa, str):
            prazo_tarefa = date.fromisoformat(prazo_tarefa)

        st.caption(
            f"📅 Prazo: {prazo_tarefa.strftime('%d/%m/%Y')}"
        )

        if prazo_tarefa < date.today():
            st.error("🔴 Tarefa atrasada!")

        elif prazo_tarefa == date.today():
            st.warning("🟡 Vence hoje!")

        else:
            st.caption("🟢 Dentro do prazo")


    # ======================================
    # PENDÊNCIAS
    # ======================================

    st.divider()
    st.markdown("### 🌙 Minhas pendências")

    if pendentes:

        for tarefa in pendentes:

            with st.container(border=True):

                col_info, col_acoes = st.columns(
                    [3.5, 1],
                    vertical_alignment="center",
                )

                with col_info:

                    st.markdown(f"**{tarefa.title}**")

                    if tarefa.description:
                        st.caption(tarefa.description)

                    prioridade_emoji = {
                        "Alta": "🔴",
                        "Média": "🟡",
                        "Baixa": "🟢",
                    }.get(tarefa.priority, "⚪")

                    st.caption(
                        f"{prioridade_emoji} Prioridade {tarefa.priority}"
                    )

                    mostrar_prazo(tarefa)

                with col_acoes:

                    if st.button(
                        "✓ Concluir",
                        key=f"concluir_{tarefa.id}",
                        use_container_width=True,
                    ):
                        complete_task(tarefa.id)
                        st.rerun()

                    if st.button(
                        "Excluir",
                        key=f"excluir_{tarefa.id}",
                        use_container_width=True,
                    ):
                        delete_task(tarefa.id)
                        st.rerun()

    else:
        st.info("✨ Você não tem tarefas pendentes!")


    # ======================================
    # CONCLUÍDAS
    # ======================================

    with st.expander("✨ Tarefas concluídas"):

        if concluidas:

            for tarefa in concluidas:

                st.markdown(f"~~{tarefa.title}~~")

                mostrar_prazo(tarefa)

                if st.button(
                    "Excluir",
                    key=f"excluir_concluida_{tarefa.id}",
                ):
                    delete_task(tarefa.id)
                    st.rerun()

        else:
            st.info("Nenhuma tarefa concluída ainda!")


# ==========================================
# RODAPÉ
# ==========================================

st.divider()

st.markdown(
    """
    <div class="rodape-atena">
        🌙 ATENA ✦ Sua assistente pessoal
        <br>
        <small>Organização também é uma forma de magia.</small>
    </div>
    """,
    unsafe_allow_html=True,
)

