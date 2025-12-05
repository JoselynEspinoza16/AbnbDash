import streamlit as st
import pandas as pd


def filtros_ciudad_barrios_precios(
    df: pd.DataFrame,
    min_barrios_default: int = 5,
    use_sidebar: bool = True,
):
    if "ciudad" not in df.columns:
        st.error("No existe la columna 'ciudad' en el DataFrame.")
        return None, [], None, pd.DataFrame()

    ciudades = sorted(df["ciudad"].dropna().unique().tolist())
    if not ciudades:
        st.error("No hay ciudades disponibles en 'ciudad'.")
        return None, [], None, pd.DataFrame()

    container = st.sidebar if use_sidebar else st

    container.markdown("### Filtros")

    ciudad_sel = container.selectbox("Ciudad", ciudades)

    df_city = df[df["ciudad"] == ciudad_sel].copy()

    barrios_sel = []
    if "barrio_std" in df_city.columns:
        barrios = (
            df_city["barrio_std"]
            .dropna()
            .value_counts()
            .index
            .tolist()
        )
        default_barrios = barrios[:min_barrios_default]
        barrios_sel = container.multiselect(
            "Barrios",
            barrios,
            default=default_barrios,
        )
        if barrios_sel:
            df_city = df_city[df_city["barrio_std"].isin(barrios_sel)]
    else:
        container.info("No existe la columna 'barrio_std' para filtrar por barrio.")

    rango_precios = None
    if "price" in df_city.columns and df_city["price"].notna().any():
        min_p = float(df_city["price"].min())
        max_p = float(df_city["price"].max())
        rango_precios = container.slider(
            "Rango de precio",
            min_value=round(min_p),
            max_value=round(max_p),
            value=(round(min_p), round(max_p)),
        )
        df_city = df_city[
            (df_city["price"] >= rango_precios[0]) &
            (df_city["price"] <= rango_precios[1])
        ]
    else:
        container.info("No hay datos suficientes de 'price' para filtrar por rango.")

    return ciudad_sel, barrios_sel, rango_precios, df_city

import streamlit as st
import pandas as pd


def sidebar_filtros(df, Lista):
    if "ciudad" not in df.columns or df["ciudad"].dropna().empty:
        st.warning("No hay columna 'ciudad' válida.")
        st.stop()

    ciudades_disp = sorted(df["ciudad"].dropna().unique().tolist())

    st.sidebar.header("Ciudades")

    selected_cities = st.sidebar.multiselect(
        "Selecciona ciudades",
        ciudades_disp,
        default=ciudades_disp[:min(3, len(ciudades_disp))],
        max_selections=5
    )

    if not selected_cities:
        st.info("Selecciona al menos una ciudad.")
        st.stop()

    df_filtered = df[df["ciudad"].isin(selected_cities)].copy()

    top_k = st.sidebar.slider("Top categorías", 5, 30, 10)
    mostrar_tabla = st.sidebar.checkbox("Mostrar tabla", False)
    Variable_Cat = st.sidebar.selectbox("Variable categórica", Lista)

    return selected_cities, df_filtered, top_k, mostrar_tabla, Variable_Cat
