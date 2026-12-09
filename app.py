import pandas as pd
import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Hola mundo de Mauricio", page_icon="👋")
st.title("Hola mundo de Mauricio")

# 1. Saludo personalizado
st.header("1. Saludo")
nombre = st.text_input("¿Cómo te llamas?")
if nombre:
    st.success(f"¡Hola, {nombre}! Bienvenido a mi primera app de Streamlit.")

# 2. Control deslizante que cambia una gráfica de barras
st.header("2. Gráfica de barras")
factor = st.slider("Multiplica las ventas", min_value=1, max_value=10, value=3)
ventas_base = {"Lunes": 4, "Martes": 7, "Miércoles": 5, "Jueves": 9, "Viernes": 6}
datos = pd.DataFrame(
    {"Ventas": [v * factor for v in ventas_base.values()]},
    index=list(ventas_base.keys()),
)
st.bar_chart(datos, sort=False)  # respeta el orden lunes → viernes

# 3. Mapa con un punto en Sempere Libros y Café (Parque de Santa Lucía, Centro de Mérida)
st.header("3. Mapa: Café Sempere, Mérida")
ubicacion = pd.DataFrame({"lat": [20.9711], "lon": [-89.6218]})
st.map(ubicacion, zoom=15, size=30)
st.caption("Sempere Libros y Café, junto al Parque de Santa Lucía, Centro de Mérida.")

# 4. Botón que lanza globos
st.header("4. ¡Globos!")
if st.button("Lanzar globos 🎈"):
    st.balloons()

# 5. Datos curiosos de Yucatán
st.header("5. Datos curiosos de Yucatán")
datos_curiosos = [
    "🦖 Frente a la costa de Yucatán está el cráter de Chicxulub, formado por el "
    "asteroide que hace unos 66 millones de años ayudó a extinguir a los dinosaurios.",
    "💧 Yucatán casi no tiene ríos en la superficie: el agua corre bajo tierra y "
    "aflora en miles de cenotes.",
    "🏛️ Chichén Itzá, en Yucatán, fue elegida en 2007 una de las Nuevas Siete "
    "Maravillas del Mundo.",
]
for dato in datos_curiosos:
    st.info(dato)
