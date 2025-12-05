import streamlit as st

from utils.utils_filtros import sidebar_filtros
from utils.extraccion_ciudad import render_tab_ciudad
from utils.extraccion_comparativo import render_tab_comparativo


def render_pagina_extraccion(df, Lista, PALETTE, AIRBNB_COMPETITIVENESS_SCALE):
    """
    Función principal para la página de Extracción de Características.
    Se encarga sólo de estructurar la vista:
    - Aplicar filtros
    - Crear tabs
    - Delegar lógica a módulos especializados
    """

    # === 1) Filtros del sidebar ===
    selected_cities, df_filtered, top_k, mostrar_tabla, Variable_Cat = sidebar_filtros(
        df, Lista
    )

    # === 2) Tabs ===
    tab_ciudad, tab_comparativo = st.tabs(
        ["Por ciudad", "Comparativo multi-ciudad"]
    )

    # === 3) Llamar a cada módulo ===
    with tab_ciudad:
        render_tab_ciudad(
            df_filtered=df_filtered,
            selected_cities=selected_cities,
            Lista=Lista,
            Variable_Cat=Variable_Cat,
            top_k=top_k,
            mostrar_tabla=mostrar_tabla,
            PALETTE=PALETTE,
        )

    with tab_comparativo:
        render_tab_comparativo(
            df_filtered=df_filtered,
            selected_cities=selected_cities,
            Variable_Cat=Variable_Cat,
            Lista=Lista,
            top_k=top_k,
            mostrar_tabla=mostrar_tabla,
            SCALE=AIRBNB_COMPETITIVENESS_SCALE,
        )