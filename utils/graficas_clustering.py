import streamlit as st
import plotly.express as px
import pandas as pd
import plotly.graph_objects as go


# Paleta Airbnb
AIRBNB_COLORS = [
        "#FFE6EA",
        "#FFB6C1",
        "#FF8FA3",
        "#FF5A5F",
        "#E0004D",
        "#B0003A"
    ]

def heatmap_clusters_airbnb(data_dict):
    """
    data_dict = {
        "Económico": {...},
        "Premium": {...},
        "Estándar": {...}
    }
    """

    filas = []
    for cluster_name, valores in data_dict.items():
        for ciudad, porcentaje in valores.items():
            filas.append({
                "Cluster": cluster_name,
                "Ciudad": ciudad,
                "Porcentaje (%)": porcentaje
            })

    df = pd.DataFrame(filas)

    # Orden bonito
    ciudades_orden = ["Amsterdam", "Atenas", "Barcelona", "Madrid", "Milán"]
    clusters_orden = ["Económico", "Premium", "Estándar"]

    df["Ciudad"] = pd.Categorical(df["Ciudad"], ciudades_orden)
    df["Cluster"] = pd.Categorical(df["Cluster"], clusters_orden)

    

    fig = px.imshow(
        df.pivot(index="Ciudad", columns="Cluster", values="Porcentaje (%)"),
        text_auto=".1f",
        aspect="auto",
        color_continuous_scale=AIRBNB_COLORS,
        title="Distribución por Ciudad y Clúster"
    )

    # Ajustes visuales
    fig.update_layout(
        height=560,
        margin=dict(t=80, l=60, r=60, b=60),
        font=dict(size=14),
        coloraxis_colorbar=dict(title="%"),
        paper_bgcolor="rgba(0,0,0,0)",   # más limpio para modo dark
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig, use_container_width=True)


def grafica_ocupacion_stack(data_dict):
    """
    data_dict debe ser así:
    
    data_dict = {
        "Cluster 0": {"Alta": 52, "Media": 16, "Baja": 32},
        "Cluster 1": {"Alta": 37, "Media": 17, "Baja": 46},
        "Cluster 2": {"Alta": 42, "Media": 18, "Baja": 41},
    }
    """

    categorias = ["Alta", "Media", "Baja"]
    colores_airbnb = {
        "Alta": "#FF385C",    # rosa Airbnb
        "Media": "#FFB3BA",   # rosa claro Airbnb
        "Baja": "#E2E8F0"     # gris claro
    }

    fig = go.Figure()

    # Agregar cada categoría como segmento
    for cat in categorias:
        fig.add_trace(go.Bar(
            x=[data_dict[c][cat] for c in data_dict.keys()],
            y=list(data_dict.keys()),
            name=cat,
            orientation='h',
            text=[f"{data_dict[c][cat]}%" for c in data_dict.keys()],
            textposition="inside",
            marker_color=colores_airbnb[cat],
        ))

    fig.update_layout(
        barmode='stack',
        title="Distribución de Ocupación por Clúster",
        height=320,
        margin=dict(l=40, r=40, t=60, b=40),
        legend=dict(orientation="h", yanchor="bottom", y=-0.2),
        xaxis=dict(title="Porcentaje (%)"),
        yaxis=dict(title="Cluster"),
        font=dict(size=14)
    )

    st.plotly_chart(fig, use_container_width=True)
    



def stacked_bars_ocupacion(data_dict):
    """
    data_dict = {
        "Cluster 0": {"Alta": 52, "Media": 16, "Baja": 32},
        "Cluster 1": {"Alta": 37, "Media": 17, "Baja": 46},
        "Cluster 2": {"Alta": 42, "Media": 18, "Baja": 41},
    }
    """

    # st.markdown("### Distribución de Ocupación por Clúster")

    categorias = ["Alta", "Media", "Baja"]
    colores = ["#FF385C", "#FF9AA2", "#A7C7E7"]  # Paleta estilo Airbnb

    for cluster, valores in data_dict.items():

        fig = go.Figure()

        acumulado = 0
        for cat, color in zip(categorias, colores):
            porcentaje = valores.get(cat, 0)

            fig.add_trace(go.Bar(
                x=[porcentaje],
                y=[cluster],
                name=cat,
                orientation='h',
                marker=dict(color=color),
                hovertemplate=f"{cat}: {porcentaje}%<extra></extra>",
                text=[f"{porcentaje}% {cat}"],
                textposition="inside",
                insidetextanchor="middle",
            ))

            acumulado += porcentaje

        fig.update_layout(
            barmode='stack',
            height=120,
            margin=dict(l=40, r=40, t=10, b=10),
            showlegend=False,
            xaxis=dict(showgrid=False, visible=False),
            yaxis=dict(showgrid=False),
        )

        st.plotly_chart(fig, use_container_width=True)
        
def grafica_ranking_ciudades(data_dict):
    """
    data_dict ejemplo:
    {
        "Amsterdam": 61.11,
        "Barcelona": 16.67,
        "Milán": 13.88,
        "Madrid": 5.56,
        "Atenas": 2.78
    }
    """

    df = pd.DataFrame({
        "Ciudad": list(data_dict.keys()),
        "Valor (%)": list(data_dict.values())
    })

    # Orden descendente
    df = df.sort_values("Valor (%)", ascending=False)

    fig = px.bar(
        df,
        x="Valor (%)",
        y="Ciudad",
        orientation="h",
        text="Valor (%)",
        color="Valor (%)",
        color_continuous_scale=[
            "#FFE6EA",  # rosa pastel
            "#FFB6C1",
            "#FF8FA3",
            "#FF5A5F",
            "#E0004D",
        ],
    )

    # Ajustes visuales
    fig.update_traces(
        texttemplate="%{x:.2f}%", 
        textposition="outside",
        hovertemplate="<b>%{y}</b><br>%{x:.2f}%<extra></extra>"
    )

    fig.update_layout(
        title="Ruido por ciudad",
        height=380,
        margin=dict(l=30, r=30, t=60, b=30),
        xaxis=dict(title="Ruido"),
        yaxis=dict(title="Ciudad"),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        coloraxis_showscale=False,
    )

    st.plotly_chart(fig, use_container_width=True)

import pandas as pd
import plotly.express as px
import streamlit as st


def graficas_experimento_2(df):
    """
    df debe contener las columnas:
    - price
    - amenities_count
    - kmeans_cluster
    - dbscan_cluster
    """

    st.subheader("Experimento 2: KMeans vs DBSCAN (price vs amenities_count)")

    # --- Modelos a graficar ---
    modelos = [
        ("KMeans   k = 3, (Sil = 0.39)" , "kmeans_cluster"),
        ("DBSCAN   eps = 0.5, min = 10, Sil = 0.00, Ruido = 36", "dbscan_cluster")
    ]

    col1, col2 = st.columns(2)

    for (titulo, col_cluster), col_destino in zip(modelos, [col1, col2]):

        with col_destino:

            df_m = df.copy()
            clusters = df_m[col_cluster].unique()

            fig = go.Figure()

            # Colores Airbnb
            colores = ["#B0003A","#FFB6C1", "#E2E8F0"]

            for i, cluster in enumerate(clusters):
                grupo = df_m[df_m[col_cluster] == cluster]

                fig.add_trace(go.Scatter(
                    x=grupo["price"],
                    y=grupo["amenities_count"],
                    mode="markers",
                    name=f"Clúster {cluster}",
                    marker=dict(color=colores[i % len(colores)], size=5, opacity=0.7)
                ))

            fig.update_layout(
                title=f"{titulo}",
                xaxis_title="price (std)",
                yaxis_title="amenities_count (std)",
                height=420,
                margin=dict(t=60, l=40, r=40, b=40),
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
            )

            st.plotly_chart(fig, use_container_width=True)