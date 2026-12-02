"""Funciones que usan las dos páginas del panel."""
from pathlib import Path
import pandas as pd
import streamlit as st

ARCHIVO = Path(__file__).parent / "data" / "eventos_alarma.csv"


@st.cache_data

def cargar_datos():
    datos = pd.read_csv(ARCHIVO, parse_dates=["fecha_hora"])
    datos["fecha"] = datos["fecha_hora"].dt.date
    datos["mes"] = datos["fecha_hora"].dt.strftime("%Y-%m")
    datos["hora"] = datos["fecha_hora"].dt.hour
    return datos


def filtrar_datos(datos, provincias, tipos, fechas):
    filtro = datos["fecha"].between(fechas[0], fechas[1])
    if provincias:
        filtro &= datos["provincia"].isin(provincias)
    if tipos:
        filtro &= datos["tipo_evento"].isin(tipos)
    return datos.loc[filtro].copy()


def filtros(datos):
    """Guardamos los valores fuera de los widgets para conservarlos entre páginas."""
    inicio, fin = datos["fecha"].min(), datos["fecha"].max()
    valores_iniciales = {"provincias": [], "tipos": [], "fechas": (inicio, fin)}
    for nombre, valor in valores_iniciales.items():
        if nombre not in st.session_state:
            st.session_state[nombre] = valor

    with st.sidebar:
        st.header("Filtros")
        provincias = st.multiselect(
            "Provincia", sorted(datos["provincia"].unique()),
            default=st.session_state["provincias"], key="widget_provincias"
        )
        tipos = st.multiselect(
            "Tipo de evento", sorted(datos["tipo_evento"].unique()),
            default=st.session_state["tipos"], key="widget_tipos"
        )
        fechas = st.date_input(
            "Periodo", value=st.session_state["fechas"],
            min_value=inicio, max_value=fin, key="widget_fechas"
        )

    st.session_state["provincias"] = provincias
    st.session_state["tipos"] = tipos
    if len(fechas) != 2:
        st.info("Selecciona la fecha de inicio y la fecha de fin.")
        st.stop()
    st.session_state["fechas"] = tuple(fechas)
    return filtrar_datos(datos, provincias, tipos, fechas)


def resumen_por_tipo(datos, percentil):
    tabla = (datos.groupby("tipo_evento")["tiempo_resp_s"]
             .agg(eventos="count", tiempo=lambda x: x.quantile(percentil / 100))
             .reset_index())
    return tabla.sort_values("tiempo", ascending=False)


def resumen_por_hora_y_tipo(datos, percentil):
    return (datos.groupby(["hora", "tipo_evento"])["tiempo_resp_s"]
            .quantile(percentil / 100).reset_index(name="tiempo"))
