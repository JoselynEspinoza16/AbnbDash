import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

from utils.extraccion_competitividad import (
    calcular_competitividad,
    render_radar_competitividad,
    render_vecindarios_profesionalismo,
)

from utils.extraccion_mapas import render_mapa_ciudad

AIRBNB_COLORS = [
    "#FFF5F5",
    "#FFE3E6",
    "#FFB3BA",
    "#FF7A85",
    "#FF5A5F",
    "#FF385C"
]


# ===============================================================
#   TAB — POR CIUDAD
# ===============================================================

def render_tab_ciudad(
    df_filtered,
    selected_cities,
    Lista,
    Variable_Cat,
    top_k,
    mostrar_tabla,
    PALETTE
):
    # --------------------------------------------------------------
    # Selección de ciudad
    # --------------------------------------------------------------
    ciudad_sel = st.selectbox("Ciudad para gráficas individuales", selected_cities)
    df_city = df_filtered[df_filtered["ciudad"] == ciudad_sel].copy()

    st.markdown("## Análisis detallado por ciudad")

    # ==============================================================
    # 1) FILA 1 — Distribución categórica + Boxplot
    # ==============================================================
    col1, col2 = st.columns(2)

    # --- Distribución categórica ---
    with col1:
        st.subheader("Top Barrios")

        Tabla_frec = (
            df_city[Variable_Cat]
            .astype(str)
            .fillna("NA")
            .value_counts()
            .head(top_k)
            .reset_index()
        )
        Tabla_frec.columns = ["categoría", "frecuencia"]

        fig = px.bar(
            Tabla_frec,
            x="categoría",
            y="frecuencia",
            color="categoría",
            color_discrete_sequence=[PALETTE["brand"], PALETTE["accent"]],
        )
        fig.update_layout(height=380)
        st.plotly_chart(fig, use_container_width=True)

        if mostrar_tabla:
            st.dataframe(Tabla_frec, use_container_width=True)

    # --- BOX plot ---
    with col2:
        st.subheader("Boxplot — Precio por categoría")

        if "price" in df_city.columns and df_city["price"].notna().any():

            cat_box = st.selectbox(
                "Categoría",
                options=[c for c in Lista if c in df_city.columns],
                key="boxcat_ciudad",
            )

            df_box = df_city[[cat_box, "price"]].dropna()

            top_cats = (
                df_box[cat_box]
                .astype(str)
                .value_counts()
                .head(min(top_k, 15))
                .index
            )
            df_box = df_box[df_box[cat_box].astype(str).isin(top_cats)]

            fig_box = px.box(
                df_box,
                x=cat_box,
                y="price",
                color=cat_box,
                color_discrete_sequence=[PALETTE["brand"], PALETTE["accent"]],
                points=False,
            )
            fig_box.update_layout(height=380)
            st.plotly_chart(fig_box, use_container_width=True)
        else:
            st.info("No existe columna 'price' válida para boxplot.")

    st.markdown("---")

    # ==============================================================
    # 2) FILA 2 — Heatmap + Profesionalismo por vecindario
    # ==============================================================
    col3, col4 = st.columns(2)

    # --- Heatmap ---
    with col3:
        st.subheader("Heatmap de coocurrencias")

        cats_heat = [c for c in Lista if c in df_city.columns]

        if len(cats_heat) >= 2:

            cat_x = st.selectbox("Eje X", cats_heat, key="heat_x_ciudad")
            cat_y = st.selectbox(
                "Eje Y",
                [c for c in cats_heat if c != cat_x],
                key="heat_y_ciudad",
            )

            df_hm = df_city[[cat_x, cat_y]].astype(str)
            t = df_hm.value_counts().reset_index(name="freq")

            fig_hm = px.density_heatmap(
                t,
                x=cat_x,
                y=cat_y,
                z="freq",
                color_continuous_scale=["#E0F7FA", PALETTE["accent"], "#004D40"],
                height=390
            )

            st.plotly_chart(fig_hm, use_container_width=True)
        else:
            st.info("Se requieren al menos 2 variables categóricas para el heatmap.")

    # --- Profesionalismo por vecindario ---
    with col4:
        st.subheader("Profesionalismo por vecindario")
        render_vecindarios_profesionalismo(df_city)

    st.markdown("---")

    # ==============================================================
    # 3) FILA 3 — Radar de competitividad (full width)
    # ==============================================================
    col_radar, col_mapa = st.columns(2)
    
    with col_radar:
        st.subheader("Índice de Competitividad")
        comp = calcular_competitividad(df_city)
        render_radar_competitividad(comp, ciudad_sel, PALETTE)
    with col_mapa:
        st.subheader("Mapa Geoespacial")
        render_mapa_ciudad(df_city)
