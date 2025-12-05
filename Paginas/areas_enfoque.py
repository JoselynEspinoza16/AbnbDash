import streamlit as st

# Configuración de la página
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    }
    
    .main-header {
        font-size: 2.5rem;
        font-weight: 800;
        color: #FF5A5F;
        margin-bottom: 1rem;
        text-align: center;
    }
    
    .section-header {
        font-size: 1.8rem;
        font-weight: 700;
        color: #FF5A5F;
        margin-top: 2rem;
        margin-bottom: 1rem;
        border-bottom: 3px solid #FF5A5F;
        padding-bottom: 0.5rem;
    }
    
    .content-box {
        background: white;
        border-radius: 12px;
        padding: 2rem;
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
        border-left: 4px solid #FF5A5F;
    }
    
    .area-card {
        background: linear-gradient(135deg, #ffffff 0%, #fff5f5 100%);
        border-radius: 12px;
        padding: 2rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
        border: 2px solid #ffe5e6;
        transition: all 0.3s ease;
    }
    
    .area-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(255, 90, 95, 0.15);
        border-color: #FF5A5F;
    }
    
    .area-icon {
        font-size: 3rem;
        text-align: center;
        margin-bottom: 1rem;
    }
    
    .area-title {
        font-size: 1.5rem;
        font-weight: 700;
        color: #FF5A5F;
        margin-bottom: 1rem;
        text-align: center;
    }
    
    .area-description {
        color: #4a5568;
        line-height: 1.8;
        text-align: justify;
    }
    
    .subarea-item {
        background: white;
        border-radius: 8px;
        padding: 1rem;
        margin-top: 1rem;
        border-left: 3px solid #FF8B8F;
    }
    
    .subarea-title {
        font-weight: 600;
        color: #FF5A5F;
        margin-bottom: 0.5rem;
    }
    
    .metric-box {
        background: #fff5f5;
        border-radius: 10px;
        padding: 1.5rem;
        text-align: center;
        border: 1px solid #ffe5e6;
    }
    
    .metric-icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }
    
    .metric-label {
        font-size: 0.9rem;
        color: #718096;
        margin-bottom: 0.3rem;
    }
    
    .metric-value {
        font-size: 1.1rem;
        font-weight: 700;
        color: #FF5A5F;
    }
    </style>
""", unsafe_allow_html=True)

# Encabezado principal
st.markdown('<h1 class="main-header">Áreas de Enfoque</h1>', unsafe_allow_html=True)

# Introducción
st.markdown("""
    <div class="content-box">
        <p style="font-size: 1.1rem; line-height: 1.8; color: #2d3748;">
            El análisis de propiedades Airbnb se estructura en tres áreas principales de análisis de datos, 
            aplicando técnicas estadísticas y de aprendizaje automático para extraer insights valiosos sobre 
            el mercado de alojamiento en <strong>Amsterdam, Barcelona, Atenas, Madrid y Milán</strong>.
        </p>
    </div>
""", unsafe_allow_html=True)

# Área 1: Análisis Estadístico
st.markdown("""
    <div class="area-card">
        <div class="area-title">Análisis Estadístico</div>
        <div class="area-description">
            Aplicación de técnicas estadísticas avanzadas para comprender patrones, relaciones y comportamientos 
            en los datos de propiedades Airbnb de las cinco ciudades europeas analizadas.
        </div>
        <div class="subarea-item">
            <div class="subarea-title">Técnicas Aplicadas</div>
            <ul style="color: #4a5568; line-height: 1.8;">
                <li><strong>Extracción de Características:</strong> Análisis de variables clave como precio, ubicación, tipo de propiedad y amenidades</li>
                <li><strong>Regresión Lineal:</strong> Modelado de relaciones lineales entre precio y características de propiedades</li>
                <li><strong>Regresión No Lineal:</strong> Análisis de patrones complejos en la demanda y valoración</li>
                <li><strong>Regresión Logística:</strong> Predicción de categorías como tipo de alojamiento o rango de precio</li>
                <li><strong>ANOVA:</strong> Comparación de medias de precios entre diferentes ciudades y tipos de propiedad</li>
            </ul>
        </div>
    </div>
""", unsafe_allow_html=True)

# Área 2: Análisis Comparativo
st.markdown("""
    <div class="area-card">
        <div class="area-title">Análisis Comparativo</div>
        <div class="area-description">
            Comparación exhaustiva de métricas clave entre las diferentes ciudades (Amsterdam, Barcelona, 
            Atenas, Madrid y Milán) para identificar tendencias, diferencias de mercado y oportunidades.
        </div>
        <div class="subarea-item">
            <div class="subarea-title">Dimensiones de Comparación</div>
            <ul style="color: #4a5568; line-height: 1.8;">
                <li><strong>Precios por Ciudad:</strong> Análisis de tarifas promedio y distribución de precios</li>
                <li><strong>Disponibilidad:</strong> Comparación de ocupación y días disponibles por ciudad</li>
                <li><strong>Tipos de Alojamiento:</strong> Distribución de propiedades completas, habitaciones privadas y compartidas</li>
                <li><strong>Densidad de Listings:</strong> Concentración de propiedades por zona geográfica</li>
                <li><strong>Valoraciones:</strong> Comparación de ratings y reseñas entre destinos</li>
            </ul>
        </div>
    </div>
""", unsafe_allow_html=True)

# Área 3: Algoritmos de Clasificación y Agrupamiento
st.markdown("""
    <div class="area-card">
        <div class="area-title">Clasificación y Agrupamiento</div>
        <div class="area-description">
            Aplicación de algoritmos de aprendizaje automático no supervisado para descubrir patrones ocultos 
            y segmentar propiedades según características similares, facilitando la identificación de 
            nichos de mercado y oportunidades estratégicas.
        </div>
        <div class="subarea-item">
            <div class="subarea-title">Algoritmos Implementados</div>
            <ul style="color: #4a5568; line-height: 1.8;">
                <li><strong>K-Means:</strong> Agrupamiento de propiedades en clusters basados en precio, ubicación y características</li>
                <li><strong>Clustering Jerárquico:</strong> Creación de dendrogramas para identificar jerarquías naturales en los datos</li>
                <li><strong>DBSCAN:</strong> Detección de grupos de densidad variable y outliers en el mercado de alojamiento</li>
            </ul>
        </div>
        <div class="subarea-item">
            <div class="subarea-title">Aplicaciones Prácticas</div>
            <ul style="color: #4a5568; line-height: 1.8;">
                <li>Segmentación de propiedades por rango de precio y características similares</li>
                <li>Identificación de zonas de alta concentración de alojamientos premium</li>
                <li>Detección de propiedades atípicas o nichos de mercado poco explorados</li>
                <li>Agrupación de ciudades con comportamientos de mercado similares</li>
            </ul>
        </div>
    </div>
""", unsafe_allow_html=True)
