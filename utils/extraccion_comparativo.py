import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

from utils.extraccion_competitividad import (
    calcular_competitividad,
    calcular_competitividad_ciudades,
    render_barras_competitividad,
    render_scatter_competitividad
)

from utils.extraccion_mapas import render_mapa_comparativo


def render_tab_comparativo(
    df_filtered,
    selected_cities,
    Variable_Cat,
    Lista,
    top_k,
    mostrar_tabla,
    SCALE
):

    df_comp = df_filtered[df_filtered["ciudad"].isin(selected_cities)].copy()

    # ==============================================================
    # 🧩 FILA 1 — KPIs por ciudad
    # ==============================================================
    st.subheader("KPIs por ciudad")
    tabs = st.tabs(selected_cities)

    for i, ciudad in enumerate(selected_cities):
        with tabs[i]:
            df_city = df_comp[df_comp["ciudad"] == ciudad]

            # ====================================================
            # 🔥 NUEVA FILA DE KPIs (4 columnas horizontales)
            # ====================================================
            colA, colB, colC, colD = st.columns(4)

            # KPI 1 — Listings
            with colA:
                st.metric("Listings", len(df_city))

            # KPI 2 — Precio promedio
            if "price" in df_city.columns:
                precio_promedio = df_city["price"].mean()
            else:
                precio_promedio = 0

            with colB:
                st.metric("Precio promedio", f"€{precio_promedio:,.0f}")

            # KPI 3 — Ocupación estimada por ciudad
            ocupacion_rates = {
                "Barcelona": 0.68,
                "Amsterdam": 0.62,
                "Milan": 0.65,
                "Athens": 0.70,
                "Atenas": 0.70,
                "Madrid": 0.67,
            }
            ocupacion = ocupacion_rates.get(ciudad, 0.65)

            with colC:
                st.metric("Ocupación Estimada", f"{ocupacion*100:.0f}%")

            # KPI 4 — Revenue Neto Estimado (promedio)
            revenue_neto_estimado = precio_promedio * (ocupacion * 365)

            with colD:
                st.metric("Revenue Neto/Año", f"€{revenue_neto_estimado:,.0f}")

    st.markdown("---")

    # ==============================================================
    # 🧩 FILA 2 — DISTRIBUCIÓN + COMPETITIVIDAD EN 2 COLUMNAS
    # ==============================================================
    col1, col2 = st.columns([2, 1])

    # -------- COL 1 (Distribución categórica) -----------
    with col1:
        st.subheader("Distribución barrios por ciudad")

        df_comp["__cat__"] = df_comp[Variable_Cat].fillna("NA").astype(str)
        frec = df_comp.groupby(["ciudad", "__cat__"]).size().reset_index(name="freq")
        colores_ciudades = {
            "Amsterdam": "#1f77b4",   # azul
            "Atenas": "#2ca02c",      # verde
            "Barcelona": "#d62728",   # rojo
            "Milan": "#ff7f0e",       # naranja
            "Madrid": "#9467bd", 
        }

        fig_cat = px.bar(
            frec,
            x="__cat__",
            y="freq",
            color="ciudad",
            barmode="group",
            height=450,
            color_discrete_map=colores_ciudades,
        )

        
        st.plotly_chart(fig_cat, use_container_width=True)

        if mostrar_tabla:
            st.dataframe(frec, use_container_width=True)

    # -------- COL 2 (Competitividad ciudades) -----------
    with col2:
        st.subheader("Competitividad Multi-Ciudad")

        comp_df = calcular_competitividad_ciudades(df_comp, selected_cities)

        # Barras
        render_barras_competitividad(comp_df, SCALE)

    st.markdown("---")

    # ==============================================================
    # 🧩 FILA 3 — MAPA COMPARATIVO (FULL WIDTH)
    # ==============================================================
    # st.subheader("Mapa comparativo")
    # render_mapa_comparativo(df_comp)

    # st.markdown("---")

    # ==============================================================
    # 🧩 FILA 4 — ROI (FUNCIONAL)
    # ==============================================================

    st.markdown(
        "<h3 style='text-align: center;'>Comparativo Multi-Ciudad ROI</h3>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<h4 style='text-align: center;'>Parámetros de simulación</h4>",
        unsafe_allow_html=True
    )

    # ---- INPUT CENTRADO ----
    col_empty1, col_input, col_empty2 = st.columns([1, 2, 1])
    with col_input:
        gastos_mensuales_input_comp = st.number_input(
            "Gastos operativos mensuales (€)",
            min_value=200,
            max_value=3000,
            value=800,
            step=50,
            key="gastos_comp_multi",
            help="Gastos fijos: seguros, mantenimiento, servicios, impuestos, etc. NO incluye comisiones Airbnb."
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # ---- CÁLCULO DE ROI ----

    if len(selected_cities) > 0:

        st.markdown(
            "<h4 style='text-align: center;'>Ranking ROI por Ciudad</h4>",
            unsafe_allow_html=True
        )

        roi_ciudades_comp = []

        for ciudad in selected_cities:
            ciudad_data = df_comp[df_comp["ciudad"] == ciudad].copy()

            if len(ciudad_data) > 0:

                # ------- LIMPIAR PRECIOS -------
                if "price" in ciudad_data.columns:
                    ciudad_data["price_clean"] = (
                        ciudad_data["price"]
                        .astype(str)
                        .str.replace("$", "")
                        .str.replace(",", "")
                    )
                    ciudad_data["price_clean"] = pd.to_numeric(
                        ciudad_data["price_clean"], errors="coerce"
                    )
                    precio_promedio_ciudad = ciudad_data["price_clean"].mean()
                else:
                    precio_promedio_ciudad = 0

                # ------- OCUPACIONES REALISTAS -------
                ocupacion_rates = {
                    "Barcelona": 0.68,
                    "Amsterdam": 0.62,
                    "Milan": 0.65,
                    "Athens": 0.70,
                    "Atenas": 0.70,
                    "Madrid": 0.67,
                }

                ocupacion_pct_ciudad = ocupacion_rates.get(ciudad, 0.65) * 100
                dias_ocupados_ciudad = ocupacion_pct_ciudad / 100 * 365

                # ------- REVENUE BRUTO -------
                revenue_bruto_ciudad = precio_promedio_ciudad * dias_ocupados_ciudad

                # ------- COSTOS VARIABLES -------
                comision_airbnb = revenue_bruto_ciudad * 0.15
                costos_limpieza = revenue_bruto_ciudad * 0.05

                # ------- REVENUE NETO -------
                revenue_neto_ciudad = (
                    revenue_bruto_ciudad - comision_airbnb - costos_limpieza
                )

                # ------- COSTOS FIJOS -------
                gastos_operativos_ciudad = gastos_mensuales_input_comp * 12

                # ------- GANANCIA NETA -------
                ganancia_neta_ciudad = (
                    revenue_neto_ciudad - gastos_operativos_ciudad
                )

                # ------- COSTO DE INSTALACIÓN -------
                setup_costs = {
                    "Barcelona": 8000,
                    "Amsterdam": 12000,
                    "Milan": 7000,
                    "Athens": 5000,
                    "Atenas": 5000,
                    "Madrid": 6500,
                }

                inversion_inicial = (
                    setup_costs.get(ciudad, 7000)
                    + (gastos_mensuales_input_comp * 8)
                )

                roi_ciudad = (
                    ganancia_neta_ciudad / inversion_inicial * 100
                    if inversion_inicial > 0
                    else 0
                )

                roi_ciudades_comp.append(
                    {
                        "Ciudad": ciudad,
                        "Precio_Promedio": precio_promedio_ciudad,
                        "Ocupacion_Pct": ocupacion_pct_ciudad,
                        "Dias_Ocupados": dias_ocupados_ciudad,
                        "Revenue_Bruto": revenue_bruto_ciudad,
                        "Revenue_Neto": revenue_neto_ciudad,
                        "Inversion_Inicial": inversion_inicial,
                        "Ganancia_Neta": ganancia_neta_ciudad,
                        "ROI": roi_ciudad,
                    }
                )

        # ------- ORDENAR POR ROI -------
        roi_ciudades_comp.sort(key=lambda x: x["ROI"], reverse=True)

        # ------- MOSTRAR RESULTADOS -------
        for i, ciudad_roi in enumerate(roi_ciudades_comp):
            col_a, col_b, col_c = st.columns(3)

            with col_a:
                st.markdown(f"### #{i+1}: {ciudad_roi['Ciudad']}")

                if ciudad_roi["ROI"] > 100:
                    st.success(f"ROI: {ciudad_roi['ROI']:.1f}%")
                elif ciudad_roi["ROI"] > 50:
                    st.info(f"ROI: {ciudad_roi['ROI']:.1f}%")
                elif ciudad_roi["ROI"] > 0:
                    st.warning(f"ROI: {ciudad_roi['ROI']:.1f}%")
                else:
                    st.error(f"ROI: {ciudad_roi['ROI']:.1f}%")

            with col_b:
                st.metric(
                    "Ganancia Neta/Año",
                    f"€{ciudad_roi['Ganancia_Neta']:,.0f}"
                )

            with col_c:
                st.metric(
                    "Revenue Neto",
                    f"€{ciudad_roi['Revenue_Neto']:,.0f}"
                )

            st.caption(
                f"Precio promedio: €{ciudad_roi['Precio_Promedio']:.0f}/noche | "
                f"Ocupación: {ciudad_roi['Ocupacion_Pct']:.0f}% "
                f"({ciudad_roi['Dias_Ocupados']:.0f} días/año)"
            )

            st.markdown("---")

    else:
        st.warning("Selecciona al menos una ciudad para calcular ROI.")
