import streamlit as st
import pandas as pd
import requests

API = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="SmartCity Dashboard",
    layout="wide"
)

st.title("🏙️ SmartCity Dashboard")

# ==========================
# CARREGAR DADOS
# ==========================

try:

    response = requests.get(
        f"{API}/api/problems/"
    )

    data = response.json()

    df = pd.DataFrame(data)

except Exception as e:

    st.error(f"Erro ao conectar API: {e}")

    st.stop()

# ==========================
# KPIs
# ==========================

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total de Ocorrências",
        len(df)
    )

with col2:

    abertos = len(
        df[df["status"] == "aberto"]
    ) if "status" in df else 0

    st.metric(
        "Ocorrências Abertas",
        abertos
    )

# ==========================
# GRÁFICO
# ==========================

if not df.empty:

    categorias = (
        df["category"]
        .value_counts()
        .reset_index()
    )

    categorias.columns = [
        "Categoria",
        "Quantidade"
    ]

    st.subheader(
        "Ocorrências por Categoria"
    )

    st.bar_chart(
        categorias.set_index(
            "Categoria"
        )
    )

# ==========================
# TABELA
# ==========================

st.subheader("Registros")

st.dataframe(
    df,
    use_container_width=True
)

# ==========================
# EXCLUIR
# ==========================

st.subheader(
    "🗑️ Excluir Registro"
)

if not df.empty:

    problem_id = st.selectbox(
        "Selecione o ID",
        df["id"].tolist()
    )

    if st.button(
        "Excluir Registro"
    ):

        requests.delete(
            f"{API}/api/problems/{problem_id}"
        )

        st.success(
            "Registro removido!"
        )

        st.rerun()