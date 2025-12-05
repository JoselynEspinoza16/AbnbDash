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
    
    .feature-card {
        background: #f8f9fa;
        border-radius: 10px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        border-left: 3px solid #FF8B8F;
    }
    
    .feature-title {
        font-size: 1.2rem;
        font-weight: 600;
        color: #FF5A5F;
        margin-bottom: 0.5rem;
    }
    
    .feature-description {
        color: #4a5568;
        line-height: 1.6;
    }
    
    .objective-item {
        background: white;
        border-radius: 8px;
        padding: 1rem 1.5rem;
        margin-bottom: 0.8rem;
        border: 1px solid #e2e8f0;
        display: flex;
        align-items: flex-start;
    }
    
    .objective-icon {
        color: #FF5A5F;
        font-size: 1.5rem;
        margin-right: 1rem;
        margin-top: 0;
        flex-shrink: 0;
        min-width: 30px;
    }
    
    .stat-container {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1.5rem;
        margin: 2rem 0;
    }
    
    .stat-box {
        background: linear-gradient(135deg, #FF5A5F 0%, #FF8B8F 100%);
        color: white;
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
    }
    
    .stat-label {
        font-size: 0.9rem;
        opacity: 0.9;
    }
    </style>
""", unsafe_allow_html=True)

# Encabezado principal
st.markdown('<h1 class="main-header">Acerca del Programa</h1>', unsafe_allow_html=True)

# Introducción
st.markdown("""
    <div class="content-box">
        <p style="font-size: 1.1rem; line-height: 1.8; color: #2d3748;">
            El <strong>Dashboard de Análisis Airbnb</strong> es un sistema integral diseñado para 
            analizar y visualizar datos de propiedades en diferentes ciudades europeas. Esta plataforma 
            centraliza información crítica sobre alojamientos y proporciona herramientas de análisis avanzado 
            para entender tendencias del mercado y patrones de hospedaje.
        </p>
    </div>
""", unsafe_allow_html=True)

# Objetivos de negocio
st.markdown('<h2 class="section-header">Objetivos de Negocio</h2>', unsafe_allow_html=True)

st.markdown("""
    <div class="content-box">
        <div class="feature-title" style="font-size: 1.3rem; margin-bottom: 1rem;">
            Plataforma centralizada de análisis de propiedades Airbnb en Europa
        </div>
        <div style="margin-top: 1.5rem;">
            <div class="feature-title" style="font-size: 1.1rem; color: #2d3748; margin-bottom: 0.8rem;">
                Beneficios principales:
            </div>
            <ul style="line-height: 2; color: #2d3748; font-size: 1rem;">
                <li>Análisis comparativo de propiedades en múltiples ciudades europeas</li>
                <li>Visualización de tendencias de precios y disponibilidad</li>
                <li>Identificación de patrones de demanda y ocupación</li>
                <li>Insights sobre tipos de alojamiento y preferencias de huéspedes</li>
            </ul>
        </div>
        <div style="margin-top: 1.5rem;">
            <div class="feature-title" style="font-size: 1.1rem; color: #2d3748; margin-bottom: 0.8rem;">
                Ciudades incluidas:
            </div>
            <p style="line-height: 1.8; color: #2d3748; font-size: 1rem; margin-left: 1rem;">
                Ámsterdam, Barcelona, Atenas, Madrid y Milán.
            </p>
        </div>
    </div>
""", unsafe_allow_html=True)

# Objetivos de minería de datos
st.markdown('<h2 class="section-header">Objetivos de Minería de Datos</h2>', unsafe_allow_html=True)

objetivos_mineria = [
    "Consolidar datos de propiedades Airbnb de múltiples ciudades europeas en una base de datos unificada",
    "Analizar y comparar precios promedio entre diferentes ciudades y tipos de alojamiento",
    "Identificar patrones de disponibilidad y ocupación de propiedades",
    "Evaluar la distribución geográfica de alojamientos en cada ciudad",
    "Analizar características de las propiedades más populares y mejor valoradas",
    "Generar visualizaciones interactivas de tendencias del mercado de alojamiento",
    "Proporcionar insights sobre tipos de habitación y preferencias de viajeros"
]

for i, objetivo in enumerate(objetivos_mineria, 1):
    st.markdown(f"""
        <div class="objective-item">
            <div class="objective-icon">{i}.</div>
            <div>
                <div class="feature-description">{objetivo}</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

# Beneficios
st.markdown('<h2 class="section-header">Beneficios del Sistema</h2>', unsafe_allow_html=True)

st.markdown("""
    <div class="content-box">
        <ul style="line-height: 2; color: #2d3748; font-size: 1.05rem;">
            <li><strong>Análisis comparativo:</strong> Compara propiedades y precios entre diferentes ciudades europeas</li>
            <li><strong>Visualizaciones interactivas:</strong> Gráficas dinámicas para explorar tendencias del mercado</li>
            <li><strong>Insights de mercado:</strong> Entiende patrones de demanda y preferencias de viajeros</li>
            <li><strong>Datos consolidados:</strong> Toda la información en una sola plataforma accesible</li>
            <li><strong>Identificación de oportunidades:</strong> Detecta nichos y áreas de alto potencial</li>
            <li><strong>Dashboards personalizados:</strong> Filtra y explora datos según tus necesidades</li>
        </ul>
    </div>
""", unsafe_allow_html=True)
