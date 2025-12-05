import streamlit as st
import pandas as pd
import plotly.express as px
from utils.utils_datos import load_data
from utils.utils_filtros import filtros_ciudad_barrios_precios


st.title('Explorador de Barrios')

AIRBNB_COMPETITIVENESS_SCALE = [
    "#FF7A85",  # Medio
    "#FF5A5F",  # Medio alto (brand_alt)
    "#FF385C",  # Alto (brand principal)
    "#FFB400",  # Amarillo Airbnb
    "#00A699",  # Verde Airbnb
    "#FC642D",  # Naranja Airbnb
]

rating = [
     "#FFB400",  # Amarillo Airbnb
    "#00A699",  # Verde Airbnb
    "#FC642D",  # Naranja Airbnb
]

px.defaults.color_discrete_sequence = AIRBNB_COMPETITIVENESS_SCALE
px.defaults.template = "plotly_white"


def compact(fig):
    fig.update_layout(
        height=260,
        margin=dict(l=0, r=0, t=25, b=0),
    )
    fig.update_xaxes(title=None)
    fig.update_yaxes(title=None)
    return fig

df, warns = load_data()
for w in warns:
    st.warning(w)

if df.empty:
    st.error("No hay datos de Airbnb.")
    st.stop()

if "ciudad" not in df.columns:
    st.error("No existe la columna 'ciudad' en los datos.")
    st.stop()

ciudad_sel, barrios_sel, rango_precios, df_city = filtros_ciudad_barrios_precios(df)

col_left, col_right = st.columns([2, 5])

with col_left:
    st.markdown("#### Ranking de barrios")

    agr = (
        df_city.groupby("barrio_std", dropna=True)
        .agg(
            listings=("id", "count"),
            price_mean=("price", "mean"),
            rating_mean=("review_scores_rating", "mean"),
            reviews_mean=("number_of_reviews", "mean"),
            amenities_mean=("amenities_count", "mean"),
        )
        .reset_index()
    )

    if agr.empty:
        st.info("No hay suficientes datos para calcular el ranking de barrios.")
    else:
        criterio = st.selectbox(
            "Ordenar por",
            ["Rating medio", "Precio medio", "N.º de listings"],
            index=0,
        )

        if criterio == "Rating medio":
            agr = agr.sort_values("rating_mean", ascending=False)
        elif criterio == "Precio medio":
            agr = agr.sort_values("price_mean", ascending=False)
        else:
            agr = agr.sort_values("listings", ascending=False)

        st.dataframe(
            agr.round(
                {
                    "price_mean": 2,
                    "rating_mean": 2,
                    "reviews_mean": 1,
                    "amenities_mean": 1,
                }
            ),
            use_container_width=True,
        )

with col_right:
    if not agr.empty:
        g1, g3 = st.columns([1, 1])

        # 1) Precio medio por barrio
        with g1:
            st.markdown("<div style='text-align:center; font-weight:bold;'>Precio medio por barrio</div>", unsafe_allow_html=True)
            top_price = agr.sort_values("price_mean", ascending=False)
            fig = px.bar(top_price, x="barrio_std", y="price_mean", height=350, color_discrete_sequence=AIRBNB_COMPETITIVENESS_SCALE)
            fig.update_layout(margin=dict(l=10, r=10, t=10, b=10))
            fig.update_xaxes(title="Barrio")
            fig.update_yaxes(title="Precio medio (€)")
            st.plotly_chart(fig, use_container_width=True)

        # Eliminada gráfica de rating medio por barrio

        # 3) Room types en barrios seleccionados
        with g3:
            if "room_type" in df_city.columns:
                st.markdown("<div style='text-align:center; font-weight:bold;'>Room types en barrios seleccionados</div>", unsafe_allow_html=True)
                rt = df_city["room_type"].value_counts().reset_index()
                rt.columns = ["room_type", "count"]
                if not rt.empty:
                    fig = px.pie(rt, names="room_type", values="count", hole=0.4, height=350, color_discrete_sequence=AIRBNB_COMPETITIVENESS_SCALE)
                    fig.update_layout(margin=dict(l=10, r=10, t=10, b=10), legend=dict(font=dict(size=14), orientation="h", y=-0.2))
                    fig.update_traces(textinfo='percent+label')
                    fig.update_layout(legend_title_text="Tipo de habitación")
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.info("No hay room types disponibles para estos filtros.")
            else:
                st.info("No existe la columna 'room_type' en los datos.")

st.caption("Relación precio vs rating por barrio (listings filtrados)")
if {"price", "review_scores_rating", "barrio_std"}.issubset(df_city.columns):
    scatter_df = df_city.dropna(
        subset=["price", "review_scores_rating", "barrio_std"]
    )
    if not scatter_df.empty:
        fig = px.scatter(
            scatter_df,
            x="price",
            y="review_scores_rating",
            color="barrio_std",
            size="amenities_count",
            size_max=10,
        )
        fig = compact(fig)
        fig.update_xaxes(title="Precio (€)")
        fig.update_yaxes(title="Rating")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No hay datos suficientes para esta gráfica.")
else:
    st.info("Faltan columnas para generar el scatter de precio vs rating.")

st.markdown("### Reputación en barrios seleccionados")

if {"review_scores_rating", "number_of_reviews"}.issubset(df_city.columns):
    rep_df = df_city.dropna(
        subset=["review_scores_rating", "number_of_reviews"]
    ).copy()

    if rep_df.empty:
        st.info(
            "No hay datos suficientes de rating y número de reviews para calcular reputación."
        )
    else:
        # Clasificación de reputación
        cond_top = (rep_df["review_scores_rating"] >= 4.8) & (
            rep_df["number_of_reviews"] >= 30
        )
        cond_risk = (rep_df["review_scores_rating"] < 4.3) | (
            rep_df["number_of_reviews"] < 5
        )

        rep_df["categoria_reputacion"] = "Normal"
        rep_df.loc[cond_top, "categoria_reputacion"] = "Top host"
        rep_df.loc[cond_risk, "categoria_reputacion"] = "Riesgoso"

        c1, c2 = st.columns([1, 1])

        # 1) % de listings por categoría
        with c1:
            st.markdown("<div style='text-align:center; font-weight:bold;'>% de listings por categoría de reputación</div>", unsafe_allow_html=True)
            cat_counts = (
                rep_df["categoria_reputacion"]
                .value_counts(normalize=True)
                .mul(100)
                .round(1)
                .reset_index()
            )
            cat_counts.columns = ["categoria", "porcentaje"]
            fig = px.bar(
                cat_counts,
                x="categoria",
                y="porcentaje",
                text="porcentaje",
                color="categoria",
                color_discrete_sequence=AIRBNB_COMPETITIVENESS_SCALE,
                height=350
            )
            fig.update_traces(texttemplate="%{text}%", textposition="outside", marker_line_width=0)
            fig.update_xaxes(title="Categoría de reputación")
            fig.update_yaxes(title="Porcentaje de listings (%)")
            fig.update_layout(margin=dict(l=10, r=10, t=10, b=10))
            st.plotly_chart(fig, use_container_width=True)

        # 2) Scatter rating vs número de reviews
        with c2:
            st.markdown("<div style='text-align:center; font-weight:bold;'>Rating vs número de reviews por categoría de reputación</div>", unsafe_allow_html=True)
            fig = px.scatter(
                rep_df,
                x="number_of_reviews",
                y="review_scores_rating",
                color="categoria_reputacion",
                size="amenities_count",
                size_max=10,
                color_discrete_sequence=rating,
                height=350
            )
            fig.update_xaxes(title="Número de reviews")
            fig.update_yaxes(title="Rating")
            fig.update_layout(margin=dict(l=10, r=10, t=10, b=10))
            st.plotly_chart(fig, use_container_width=True)
else:
    st.info(
        "Faltan columnas de rating o número de reviews para calcular reputación."
    )