import pandas as pd
import streamlit as st
import plotly.graph_objects as go

def calcular_competitividad(df):
    m = {}

    if "host_is_superhost" in df.columns:
        m["prof"] = (df["host_is_superhost"] == "t").mean()*100
    else:
        m["prof"] = 0

    if "instant_bookable" in df.columns:
        m["flex"] = (df["instant_bookable"] == "t").mean()*100
    else:
        m["flex"] = 0

    if "amenities_count" in df.columns:
        m["amen"] = min(df["amenities_count"].mean()/15*100, 100)
    else:
        m["amen"] = 0

    if "price" in df.columns:
        cv = df["price"].std() / df["price"].mean() * 100
        m["precio"] = min(cv/50*100, 100)
    else:
        m["precio"] = 0

    m["index"] = m["prof"]*0.4 + m["flex"]*0.3 + m["amen"]*0.2 + m["precio"]*0.1

    return m


def render_radar_competitividad(m, ciudad, PALETTE):

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=[m["prof"], m["flex"], m["amen"], m["precio"], m["prof"]],
        theta=["Profesionalismo","Flexibilidad","Servicios","Precios","Profesionalismo"],
        fill="toself",
        line_color=PALETTE["brand"],
        name=ciudad
    ))

    fig.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0,100])))
    st.plotly_chart(fig, use_container_width=True)


def render_vecindarios_profesionalismo(df):
    if "barrio_std" not in df.columns or "host_is_superhost" not in df.columns:
        st.info("No hay datos suficientes para vecindarios.")
        return

    t = (
        df.groupby("barrio_std")["host_is_superhost"]
        .apply(lambda x: (x=="t").mean()*100)
        .reset_index(name="superhost_pct")
    )

    t = t[t["superhost_pct"] > 0]

    fig = go.Figure()
    fig.add_bar(x=t["barrio_std"], y=t["superhost_pct"])
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)


def calcular_competitividad_ciudades(df, ciudades):
    rows = []
    for c in ciudades:
        d = df[df["ciudad"] == c]
        m = calcular_competitividad(d)
        m["Ciudad"] = c
        rows.append(m)

    return pd.DataFrame(rows)


def render_barras_competitividad(df, SCALE):
    import plotly.express as px
    fig = px.bar(df, x="Ciudad", y="index", color="index", color_continuous_scale=SCALE)
    st.plotly_chart(fig, use_container_width=True)


def render_scatter_competitividad(df):
    import plotly.express as px
    fig = px.scatter(df, x="amen", y="index", size="prof", color="Ciudad")
    st.plotly_chart(fig, use_container_width=True)
