"""Panel principal del laboratorio de eventos de alarma."""
import plotly.express as px
import streamlit as st
from datos import cargar_datos, filtros

st.set_page_config(page_title="Eventos de alarma", layout="wide")
st.title("Eventos de alarma")
st.caption("Panel del laboratorio · Datos sintéticos")

filtrados = filtros(cargar_datos())
if filtrados.empty:
    st.warning("No hay eventos con los filtros seleccionados. Prueba con otros valores.")
    st.stop()

col1, col2, col3 = st.columns(3)
col1.metric("Eventos", f"{len(filtrados):,}".replace(",", "."))
col2.metric("Falsas alarmas", f"{filtrados['falsa_alarma'].mean() * 100:.1f} %")
col3.metric("Tiempo medio de respuesta", f"{filtrados['tiempo_resp_s'].mean():.0f} s")

pestana1, pestana2, pestana3 = st.tabs(["Por provincia", "Evolución mensual", "Detalle"])
with pestana1:
    provincias = filtrados.groupby("provincia").size().reset_index(name="eventos")
    st.plotly_chart(px.bar(provincias, x="provincia", y="eventos", labels={"provincia": "Provincia", "eventos": "Eventos"}), use_container_width=True)
with pestana2:
    meses = filtrados.groupby(["mes", "tipo_evento"]).size().reset_index(name="eventos")
    st.plotly_chart(px.line(meses, x="mes", y="eventos", color="tipo_evento", markers=True, labels={"mes": "Mes", "eventos": "Eventos", "tipo_evento": "Tipo de evento"}), use_container_width=True)
with pestana3:
    st.dataframe(filtrados.drop(columns=["fecha", "mes", "hora"]).head(500), use_container_width=True, hide_index=True)

st.download_button("Descargar datos filtrados (CSV)", filtrados.drop(columns=["fecha", "mes", "hora"]).to_csv(index=False).encode("utf-8"), file_name="eventos_filtrados.csv", mime="text/csv")
