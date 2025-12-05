import streamlit as st

def resumen_variables():
    with st.expander("Variables utilizadas en el Clustering"):
        st.markdown("""
        Las principales variables empleadas en los experimentos fueron:

        - **price** → precio por noche del anuncio  
        - **amenities** → número total de amenidades ofrecidas  
        - **number_of_reviews_ltm** → reseñas recibidas en los últimos 12 meses  
        - **host_listings_count** → cantidad de propiedades administradas por el host  
        - **estimated_occupancy_l365d** → porcentaje estimado de ocupación anual  
        - **estimated_revenue_l365d** → ingreso estimado generado en los últimos 365 días  

        Estas variables permiten analizar precio, calidad, demanda, profesionalización del host
        y desempeño económico de cada propiedad dentro del mercado de Airbnb.
        """)
