import streamlit as st

st.set_page_config(
    page_title='Dashboard multi-pagina',
    layout='wide',
    initial_sidebar_state='expanded'
)

homepage = st.Page(
    'Paginas/homepage.py',
    title='Home',
    icon=':material/home:'
)

acerca_programa_page = st.Page(
    'Paginas/acerca_programa.py',
    title='Acerca del Programa',
    icon=':material/menu_book:'
)

areas_enfoque_page = st.Page(
    'Paginas/areas_enfoque.py',
    title='Áreas de Enfoque',
    icon=':material/home:'
)

kpis_airbnb_page = st.Page(
    'Paginas/pagina1.py',
    title='KPIs Globales',
    icon=':material/analytics:'
)

detalle_airbnb_page = st.Page(
    'Paginas/pagina2.py',
    title='KPIS por Ciudades',
    icon=':material/location_city:'
)
explorador_barrios_page = st.Page(
    "Paginas/pagina3.py",
    title="Explorador de Barrios",
    icon=":material/map:",
)
extraccion_caracteristicas= st.Page(
    "Paginas/pagina4.py",
    title="Extracción de Características",
    icon=":material/insert_chart:",
)
entrenamiento= st.Page(
    "Paginas/pagina5.py",
    title="Clasificación",
    icon=":material/insert_chart:",
)
# Navegación
pg = st.navigation({
    'Home':        [homepage],
    'Airbnb':      [kpis_airbnb_page, detalle_airbnb_page,explorador_barrios_page],
    'Estadisticas':[extraccion_caracteristicas],
    'Clasificación':[entrenamiento],
    'Información': [acerca_programa_page, areas_enfoque_page],
})

pg.run()
