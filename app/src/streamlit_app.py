import os
import streamlit as st

# -----------------------------
# Configuración
# -----------------------------
st.set_page_config(page_title="Identificación de distritos más fríos", layout="wide")
st.title(" Identificación de distritos más fríos y más cálidos (Perú)")

# Helper para cargar imágenes SIN Path (solo os.path)
ASSETS_MAIN = "./assets"
ASSETS_ALT  = "../assets"   # fallback

def img(rel_name: str, caption: str = "", use_container_width: bool = True):
    """
    Muestra una imagen desde './assets/<rel_name>'.
    Si no existe, prueba '../assets/<rel_name>'.
    Si tampoco, intenta usar 'rel_name' tal cual (por si es ruta absoluta/relativa válida).
    """
    p1 = os.path.normpath(os.path.join(ASSETS_MAIN, rel_name))
    p2 = os.path.normpath(os.path.join(ASSETS_ALT,  rel_name))
    p3 = os.path.normpath(rel_name)

    if os.path.exists(p1):
        st.image(p1, caption=caption, use_container_width=use_container_width)
    elif os.path.exists(p2):
        st.image(p2, caption=caption, use_container_width=use_container_width)
    elif os.path.exists(p3):
        st.image(p3, caption=caption, use_container_width=use_container_width)
    else:
        st.warning(f"No se encontró la imagen: '{rel_name}' en {ASSETS_MAIN} ni {ASSETS_ALT}")

# -----------------------------
# Tabs
# -----------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "📂 Descripción de datos",
    "🛰️ Datos ráster e inspección",
    "🗺️ Mapas y rankings",
    "🧭 Recomendaciones"
])

# =========================
# TAB 1: Descripción
# =========================
with tab1:
    st.markdown(
        """
**Objetivo.** Detectar distritos con **bajas** temperaturas mínimas (tmin) para priorizar
acciones de **salud, vivienda y protección** ante heladas/friajes.

**Insumos (resumen):**
- Ráster multibanda `tmin_raster.tif` (**5 bandas**, EPSG:4326).
- Máscara/shapefile distrital y estadísticas zonales por distrito.
- Productos derivados: clips, promedios por banda/departamento, histogramas y mapas estáticos.
        """
    )
    st.info("Todos los mapas mostrados aquí son *estáticos* (Los cuales utilizamos datos raster y shapefile).")

# =========================
# TAB 2: Ráster e inspección
# =========================

with tab2:
    st.markdown("""
**¿Qué es un ráster?**

Un **ráster** es una representación espacial basada en **celdas/píxeles** organizadas en una grilla.  
Cada píxel guarda un **valor** (p. ej., temperatura mínima, altitud, precipitación) para su posición en el territorio.

- **Resolución:** tamaño del píxel en el terreno (p. ej., 1 km). A menor tamaño, mayor detalle.
- **Bandas:** un ráster puede tener **múltiples bandas** (capas); cada banda es una variable o momento distinto.
- **Georreferenciación:** incluye sistema de coordenadas (CRS) y extensión geográfica, por eso se puede superponer con vectores.
- **Formatos comunes:** GeoTIFF (`.tif`), Cloud-Optimized GeoTIFF (COG).
- **NoData:** valor especial para áreas sin información (se debe respetar al calcular estadísticas).

En este proyecto, el ráster almacena **temperatura mínima (tmin)** por banda; luego calculamos **estadísticas zonales** (p. ej., promedios por distrito/departamento) para mapear y priorizar áreas frías o cálidas.
""")
    st.subheader("Vista rápida del ráster")
    c1, c2 = st.columns(2)
    with c1:
        img("raster_tmin.png", "Ráster tmin (extent y patrón espacial)")
    with c2:
        img("raster_temperaturas.png", "Ráster (paleta general)")

    st.markdown("---")
    st.subheader("Distribución de tmin")
    c3, c4 = st.columns(2)
    with c3:
        img("histograma_tmin.png", "Histograma de tmin")
    with c4:
        img("tmin.png", "Resumen/leyenda de tmin")

# =========================
# TAB 3: Mapas y rankings
# =========================
with tab3:
    st.subheader("Mapas y rankings — distritos/departamentos")
    st.caption("Usa estos gráficos para ubicar outliers fríos (heladas/friaje) y zonas cálidas.")

    c1, c2 = st.columns(2)
    with c1:
        img("mapaperu.png", "Mapa base del Perú")
    with c2:
        img("mayor15_temperaturas.png", "Top 15 temperaturas ")

    st.markdown("---")
    c3, c4 = st.columns(2)
    with c3:
        img("top15-distritos.png", "Top 15 distritos por tmin")
    with c4:
        img("dept_tmin_mean_b1.png", "Ejemplo: promedio de tmin por departamento ")

# =========================
# TAB 4: Recomendaciones
# =========================
with tab4:
    st.subheader("Recomendaciones preliminares de política")
    st.markdown(
        """
**Podríamos replicar el modelo chileno de reacondicionamiento térmico** en viviendas —tipo **“Mi Abrigo”** 
(aislamiento, sellado y doble acrílico/vidrio que eleva **2–4 °C** la temperatura interior)— en los distritos 
más fríos del ranking (p. ej., **Capazo, Susapaya, Tarata**). **Complementariamente en escuelas**, implementar 
un **“Mi Abrigo Escolar”**: aulas cálidas (aislamiento en techos/muros, cielo raso, cortinas térmicas), 
**calefacción segura** con detector de CO, **horario flexible** en picos de helada, **alimentación caliente** 
y **kits de abrigo**, más **vacunación** (influenza) y tamizaje de IRAs. Activar **alerta temprana** 
(si **tmin ≤ −3 °C**) para ejecutar el plan del día. Este paquete reduce IRAs y ausentismo, mejora el confort 
térmico y puede **escalarse por fases** iniciando en el **Top-15** de distritos más fríos.

        """
    )
