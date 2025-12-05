import streamlit as st

from utils.utils_datos import load_data
from utils.utils_filtros import sidebar_filtros
from utils.extraccion_ciudad import render_tab_ciudad
from utils.extraccion_comparativo import render_tab_comparativo


# ===============================
#   PÁGINA 4 — Extracción de Características
# ===============================

st.title("Extracción de Características")

# 1) Cargar datos
df, warnings = load_data()

if warnings:
    with st.expander("Avisos al cargar datos"):
        for w in warnings:
            st.warning(w)

if df.empty:
    st.error("No se pudo cargar ningún dataset. Revisa la carpeta data/.")
    st.stop()

# 2) Detectar variables categóricas
candidatos_cat = df.select_dtypes(include=["object"]).columns.tolist()
Lista = sorted([c for c in candidatos_cat if c not in ["ciudad", "id"]])

# 3) Paleta Airbnb
PALETTE = {
    "brand": "#FF385C",
    "accent": "#FF5A5F",
    "muted": "#E2E8F0",
}

AIRBNB_COMPETITIVENESS_SCALE = [
    "#FFF5F5",
    "#FFE3E6",
    "#FFB3BA",
    "#FF7A85",
    "#FF5A5F",
    "#FF385C",
]

# 4) Filtros del sidebar
selected_cities, df_filtered, top_k, mostrar_tabla, Variable_Cat = sidebar_filtros(
    df, Lista
)

# 5) Tabs
tab_ciudad, tab_comparativo = st.tabs(["Por ciudad", "Comparativo multi-ciudad"])

with tab_ciudad:
    render_tab_ciudad(
        df_filtered,
        selected_cities,
        Lista,
        Variable_Cat,
        top_k,
        mostrar_tabla,
        PALETTE
    )

with tab_comparativo:
    render_tab_comparativo(
        df_filtered,
        selected_cities,
        Variable_Cat,
        Lista,
        top_k,
        mostrar_tabla,
        AIRBNB_COMPETITIVENESS_SCALE
    )
