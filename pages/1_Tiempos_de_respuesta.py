"""Análisis de los tiempos de respuesta según evento y hora."""
import plotly.express as px
import streamlit as st
from datos import cargar_datos, filtros, resumen_por_tipo, resumen_por_hora_y_tipo

st.set_page_config(page_title="Tiempos de respuesta", layout="wide")
st.title("Tiempos de respuesta")
st.write("¿En qué tipos de evento y a qué horas se tarda más en responder?")
st.caption("Datos sintéticos · Los filtros de provincia, tipo y periodo se comparten con el panel principal")

filtrados = filtros(cargar_datos())
percentil = st.select_slider("Percentil", options=[50, 75, 90, 95], value=90, format_func=lambda x: f"P{x}")
st.caption(f"P{percentil}: el {percentil} % de los eventos tienen un tiempo de respuesta igual o inferior a ese valor.")

if filtrados.empty:
    st.warning("No hay eventos con estos filtros. Cambia la selección para ver el análisis.")
    st.stop()

tabla = resumen_por_tipo(filtrados, percentil)
st.subheader("Comparación por tipo de evento")
st.dataframe(tabla.rename(columns={"tipo_evento": "Tipo de evento", "eventos": "Número de eventos", "tiempo": f"P{percentil} (segundos)"}), hide_index=True, use_container_width=True, column_config={f"P{percentil} (segundos)": st.column_config.NumberColumn(format="%.1f")})

peor = tabla.iloc[0]
st.info(f"Con los filtros actuales, el tipo de evento con mayor P{percentil} es **{peor['tipo_evento']}**, con **{peor['tiempo']:.1f} segundos**. Se han registrado {int(peor['eventos'])} eventos de este tipo.")

st.subheader("Tiempos de respuesta según la hora")
st.caption("Cada barra muestra el percentil seleccionado para una hora y un tipo de evento.")
por_hora = resumen_por_hora_y_tipo(filtrados, percentil)
grafico = px.bar(por_hora, x="hora", y="tiempo", color="tipo_evento", barmode="group", labels={"hora": "Hora del día", "tiempo": f"P{percentil} (segundos)", "tipo_evento": "Tipo de evento"})
grafico.update_xaxes(dtick=1)
st.plotly_chart(grafico, use_container_width=True)


st.subheader("Control del tiempo de respuesta")

objetivo = 100  # Valor orientativo en segundos

if not filtrados.empty:
    tiempo_medio = filtrados["tiempo_resp_s"].mean()

    col1, col2 = st.columns(2)

    col1.metric("Tiempo medio", f"{tiempo_medio:.1f} s")
    col2.metric("Objetivo orientativo", f"{objetivo} s")

    if tiempo_medio <= objetivo:
        st.success("Dentro del objetivo")
    else:
        st.warning("Por encima del objetivo")
else:
    st.info("No hay datos")

