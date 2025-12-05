import streamlit as st
import plotly.express as px
import pandas as pd

def render_mapa_ciudad(df_city):
    if "latitude" not in df_city or "longitude" not in df_city:
        st.info("No hay datos de ubicación.")
        return

    df_geo = df_city.dropna(subset=["latitude","longitude"])

    fig = px.scatter_mapbox(
        df_geo,
        lat="latitude",
        lon="longitude",
        color="price" if "price" in df_geo else None,
        mapbox_style="open-street-map",
        height=500,
        color_continuous_scale=[
            "#FFE3E6", "#FFB3BA", "#FF7A85", "#FF5A5F", "#FF385C"
        ]
    )

    # 🚫 Quitar barra de escala
    fig.update_coloraxes(showscale=False)

    st.plotly_chart(fig, use_container_width=True)



def render_mapa_comparativo(df):
    if "latitude" not in df or "longitude" not in df:
        st.info("No hay datos para mapa.")
        return

    df_geo = df.dropna(subset=["latitude","longitude"])

    fig = px.scatter_mapbox(
        df_geo,
        lat="latitude",
        lon="longitude",
        color="ciudad",
        mapbox_style="open-street-map",
        height=500
    )
    st.plotly_chart(fig, use_container_width=True)


# --- NUEVAS FUNCIONES PARA MAPAS DE TURISMO Y TRANSPORTE ---
def render_mapa_turismo_transporte():
    import os
    csv_path = os.path.join(os.path.dirname(__file__), '../data/tourism_transport_map_data_full.csv')
    df_map = pd.read_csv(csv_path)
    # Mapa de sitios turísticos
    df_tourist = df_map[df_map['Type'] == 'Tourist Spot']
    if not df_tourist.empty:
        st.markdown("#### Mapa de Sitios Turísticos")
        fig_tourist = px.scatter_mapbox(
            df_tourist,
            lat="Latitude",
            lon="Longitude",
            hover_name="Name",
            color="City",
            mapbox_style="carto-positron",
            height=400,
            zoom=3,
        )
        st.plotly_chart(fig_tourist, use_container_width=True)
    else:
        st.info("No hay datos de sitios turísticos.")

    # Mapa de rutas y hubs de transporte
    df_transport = df_map[df_map['Type'] == 'Transport Hub']
    if not df_transport.empty:
        st.markdown("#### Mapa de Rutas y Hubs de Transporte")
        fig_transport = px.scatter_mapbox(
            df_transport,
            lat="Latitude",
            lon="Longitude",
            hover_name="Name",
            color="City",
            mapbox_style="carto-positron",
            height=400,
            zoom=3,
        )
        st.plotly_chart(fig_transport, use_container_width=True)
    else:
        st.info("No hay datos de transporte.")
