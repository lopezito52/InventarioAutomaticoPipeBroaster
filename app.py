"""
Sistema de Control de Inventario - Pipe Broaster
MVP - Streamlit App
"""

import streamlit as st
import pandas as pd
import io
import sys
import os
from datetime import datetime

# Asegurar que el módulo src sea encontrado
sys.path.insert(0, os.path.dirname(__file__))
from src.inventario import INVENTARIO_INICIAL, calcular_consumo, actualizar_inventario

# ─── Configuración de la página ──────────────────────────────────────────────
st.set_page_config(
    page_title="Pipe Broaster — Inventario",
    page_icon="Logopipe.jpg",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Estilos ──────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

h1, h2, h3 { font-family: 'Syne', sans-serif; }

.main { background: #FFF8F0; }

.stat-card {
    background: white;
    border-radius: 16px;
    padding: 20px 24px;
    border-left: 5px solid #E8450A;
    box-shadow: 0 2px 12px rgba(0,0,0,0.07);
    margin-bottom: 8px;
}
.stat-card .number {
    font-family: 'Syne', sans-serif;
    font-size: 2.2rem;
    font-weight: 800;
    color: #E8450A;
    line-height: 1;
}
.stat-card .label {
    color: #888;
    font-size: 0.82rem;
    margin-top: 4px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

.alerta-card {
    background: #FFF3CD;
    border: 1.5px solid #FFBE00;
    border-radius: 12px;
    padding: 14px 18px;
    margin-bottom: 10px;
    display: flex;
    align-items: center;
    gap: 10px;
}
.alerta-critica {
    background: #FFECEC;
    border-color: #E8450A;
}

.badge-ok {
    background: #D4EDDA; color: #155724;
    border-radius: 20px; padding: 2px 10px;
    font-size: 0.78rem; font-weight: 600;
}
.badge-bajo {
    background: #FFF3CD; color: #856404;
    border-radius: 20px; padding: 2px 10px;
    font-size: 0.78rem; font-weight: 600;
}
.badge-critico {
    background: #FFECEC; color: #C0392B;
    border-radius: 20px; padding: 2px 10px;
    font-size: 0.78rem; font-weight: 600;
}

.header-bar {
    background: linear-gradient(135deg, #E8450A 0%, #C0392B 100%);
    color: white;
    padding: 28px 36px 24px;
    border-radius: 20px;
    margin-bottom: 28px;
}
.header-bar h1 { color: white; margin: 0; font-size: 2rem; }
.header-bar p  { color: rgba(255,255,255,0.8); margin: 4px 0 0; font-size: 0.95rem; }

.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: #1a1a1a;
    margin: 24px 0 12px;
    padding-bottom: 6px;
    border-bottom: 2px solid #F0E6DC;
}

.plato-desconocido {
    background: #f0f0f0;
    border-radius: 8px;
    padding: 6px 12px;
    margin: 4px 0;
    font-size: 0.85rem;
    color: #666;
}
</style>
""", unsafe_allow_html=True)

# ─── Header ──────────────────────────────────────────────────────────────────
from PIL import Image

# Cargar el logo (ajusta la ruta)
logo = Image.open("Logopipe.jpg")

# Redimensionar si es necesario
logo_small = logo.resize((10000, 10000))

# Header con logo
col1, col2 = st.columns([1, 10])
with col1:
    st.image(logo_small, width=2500)
with col2:
    st.markdown("""
    <div class="header-bar">
        <h1>Pipe Broaster</h1>
        <p>Sistema de Control de Inventario · MVP v1.0</p>
    </div>
    """, unsafe_allow_html=True)

# ─── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Panel de Control")
    st.markdown("---")
    fecha_hoy = st.date_input("📅 Fecha del reporte", value=datetime.today())

    st.markdown("#### Inventario Inicial")
    st.info("Los niveles de stock actuales se muestran abajo. Puedes ajustar los mínimos editando el archivo `src/inventario.py`.")

    st.markdown("---")
    st.markdown("**Formato CSV esperado:**")
    st.code("fecha,plato,cantidad\n2026-04-12,POLLO BROASTER,5", language="csv")
    st.download_button(
        "📥 Descargar CSV de ejemplo",
        data=open(os.path.join(os.path.dirname(__file__), "data/ventas_ejemplo.csv")).read(),
        file_name="ventas_ejemplo.csv",
        mime="text/csv"
    )

# ─── Estado de sesión ─────────────────────────────────────────────────────────
if "inventario" not in st.session_state:
    st.session_state.inventario = {k: dict(v) for k, v in INVENTARIO_INICIAL.items()}
if "historial" not in st.session_state:
    st.session_state.historial = []

# ─── Upload CSV ───────────────────────────────────────────────────────────────
st.markdown('<p class="section-title">📂 Cargar Reporte de Ventas</p>', unsafe_allow_html=True)

col_upload, col_reset = st.columns([4, 1])
with col_upload:
    archivo = st.file_uploader("Sube el CSV de ventas del día", type=["csv"], label_visibility="collapsed")
with col_reset:
    if st.button("🔄 Resetear inventario"):
        st.session_state.inventario = {k: dict(v) for k, v in INVENTARIO_INICIAL.items()}
        st.session_state.historial = []
        st.success("Inventario reseteado.")

if archivo:
    try:
        df_ventas = pd.read_csv(archivo)
        df_ventas.columns = [c.strip().lower() for c in df_ventas.columns]

        if not {"plato", "cantidad"}.issubset(df_ventas.columns):
            st.error("❌ El CSV debe tener columnas: `fecha`, `plato`, `cantidad`")
        else:
            st.success(f"✅ Archivo cargado: **{len(df_ventas)} registros de ventas**")

            # Vista previa
            with st.expander("👀 Ver ventas cargadas"):
                st.dataframe(df_ventas, use_container_width=True)

            # Botón para procesar
            if st.button("⚡ Procesar ventas y actualizar inventario", type="primary", use_container_width=True):
                consumo, no_encontrados = calcular_consumo(df_ventas)
                inv_actualizado, alertas = actualizar_inventario(st.session_state.inventario, consumo)
                st.session_state.inventario = inv_actualizado

                # Guardar en historial
                st.session_state.historial.append({
                    "fecha": str(fecha_hoy),
                    "ventas": len(df_ventas),
                    "insumos_afectados": len(consumo),
                    "alertas": len(alertas),
                })

                st.success("✅ Inventario actualizado correctamente.")

                if no_encontrados:
                    with st.expander(f"⚠️ {len(no_encontrados)} platos sin receta definida"):
                        for p in set(no_encontrados):
                            st.markdown(f'<div class="plato-desconocido">❓ {p}</div>', unsafe_allow_html=True)

    except Exception as e:
        st.error(f"Error al procesar el archivo: {e}")

# ─── KPIs rápidos ────────────────────────────────────────────────────────────
st.markdown('<p class="section-title">📊 Estado del Inventario</p>', unsafe_allow_html=True)

inv = st.session_state.inventario
total = len(inv)
criticos = sum(1 for v in inv.values() if v["cantidad"] == 0)
bajos = sum(1 for v in inv.values() if 0 < v["cantidad"] <= v["minimo"])
ok = total - criticos - bajos

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f'<div class="stat-card"><div class="number">{total}</div><div class="label">Insumos Totales</div></div>', unsafe_allow_html=True)
with c2:
    st.markdown(f'<div class="stat-card" style="border-color:#27AE60"><div class="number" style="color:#27AE60">{ok}</div><div class="label">En Nivel OK</div></div>', unsafe_allow_html=True)
with c3:
    st.markdown(f'<div class="stat-card" style="border-color:#FFBE00"><div class="number" style="color:#FFBE00">{bajos}</div><div class="label">Stock Bajo</div></div>', unsafe_allow_html=True)
with c4:
    st.markdown(f'<div class="stat-card" style="border-color:#C0392B"><div class="number" style="color:#C0392B">{criticos}</div><div class="label">Agotados</div></div>', unsafe_allow_html=True)

# ─── Alertas ─────────────────────────────────────────────────────────────────
alertas_actuales = [
    {"insumo": v["nombre"], "restante": v["cantidad"], "minimo": v["minimo"], "unidad": v["unidad"]}
    for v in inv.values()
    if v["cantidad"] <= v["minimo"]
]

if alertas_actuales:
    st.markdown('<p class="section-title">🚨 Alertas de Stock</p>', unsafe_allow_html=True)
    for a in sorted(alertas_actuales, key=lambda x: x["restante"]):
        es_critico = a["restante"] == 0
        clase = "alerta-card alerta-critica" if es_critico else "alerta-card"
        icono = "🔴" if es_critico else "🟡"
        estado = "AGOTADO" if es_critico else "STOCK BAJO"
        st.markdown(f"""
        <div class="{clase}">
            {icono} <strong>{a['insumo']}</strong> — 
            Restante: <strong>{a['restante']:.1f} {a['unidad']}</strong> | 
            Mínimo: {a['minimo']} {a['unidad']} | 
            <span style="font-weight:700;color:{'#C0392B' if es_critico else '#856404'}">{estado}</span>
        </div>
        """, unsafe_allow_html=True)

# ─── Tabla de inventario ─────────────────────────────────────────────────────
st.markdown('<p class="section-title">📋 Inventario Detallado</p>', unsafe_allow_html=True)

# Filtros
col_f1, col_f2 = st.columns([2, 2])
with col_f1:
    buscar = st.text_input("🔍 Buscar insumo", placeholder="ej: pollo, gaseosa...")
with col_f2:
    filtro_estado = st.selectbox("Filtrar por estado", ["Todos", "OK", "Stock Bajo", "Agotado"])

# Construir tabla
filas = []
for key, v in inv.items():
    restante = v["cantidad"]
    minimo = v["minimo"]
    consumido = v.get("consumido", 0)

    if restante == 0:
        estado = "Agotado"
        badge = '<span class="badge-critico">Agotado</span>'
    elif restante <= minimo:
        estado = "Stock Bajo"
        badge = '<span class="badge-bajo">Stock Bajo</span>'
    else:
        estado = "OK"
        badge = '<span class="badge-ok">OK</span>'

    filas.append({
        "Insumo": v["nombre"],
        "Cantidad": round(restante, 2),
        "Unidad": v["unidad"],
        "Consumido hoy": round(consumido, 2),
        "Mínimo": minimo,
        "Estado": estado,
    })

df_inv = pd.DataFrame(filas)

# Aplicar filtros
if buscar:
    df_inv = df_inv[df_inv["Insumo"].str.lower().str.contains(buscar.lower())]
if filtro_estado != "Todos":
    df_inv = df_inv[df_inv["Estado"] == filtro_estado]

# Colores por estado
def colorear(row):
    if row["Estado"] == "Agotado":
        return ["background-color: #FFECEC"] * len(row)
    elif row["Estado"] == "Stock Bajo":
        return ["background-color: #FFF9E6"] * len(row)
    return [""] * len(row)

st.dataframe(
    df_inv.style.apply(colorear, axis=1),
    use_container_width=True,
    hide_index=True,
    height=420,
)

# ─── Exportar reporte ────────────────────────────────────────────────────────
st.markdown('<p class="section-title">📤 Exportar Reporte</p>', unsafe_allow_html=True)

col_exp1, col_exp2 = st.columns(2)
with col_exp1:
    csv_out = df_inv.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇️ Descargar inventario actual (CSV)",
        data=csv_out,
        file_name=f"inventario_{fecha_hoy}.csv",
        mime="text/csv",
        use_container_width=True,
    )
with col_exp2:
    if st.session_state.historial:
        df_hist = pd.DataFrame(st.session_state.historial)
        st.download_button(
            "⬇️ Descargar historial de sesión (CSV)",
            data=df_hist.to_csv(index=False).encode("utf-8"),
            file_name="historial_sesion.csv",
            mime="text/csv",
            use_container_width=True,
        )
    else:
        st.button("⬇️ Historial (sin datos aún)", disabled=True, use_container_width=True)

# ─── Footer ───────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<p style='text-align:center;color:#aaa;font-size:0.8rem;'>Pipe Broaster · MVP Control de Inventario · Universidad de La Sabana · 2026</p>",
    unsafe_allow_html=True
)
