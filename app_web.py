import streamlit as st
import requests
from datetime import datetime

API_KEY = "0ea2c9140d3e42ad3e48f74453e1dcc1"

st.title("🌤 App del Clima israel system")

ciudad = st.text_input("Escribe una ciudad")

if st.button("Consultar Clima"):
    if ciudad == "":
        st.warning("Escribe una ciudad")
    else:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric&lang=es"

        try:
            respuesta = requests.get(url)
            datos = respuesta.json()

            if str(datos.get("cod")) != "200":
                st.error("Ciudad no encontrada")
            else:
                temp = round(datos["main"]["temp"], 1)
                humedad = datos["main"]["humidity"]
                descripcion = datos["weather"][0]["description"].lower()
                hora = datetime.now().strftime("%H:%M")

                st.success(f"""
📍 {ciudad}
⏰ {hora}
🌡 {temp}°C
💧 {humedad}%
☁ {descripcion}
""")

        except:
            st.error("Error de conexión")