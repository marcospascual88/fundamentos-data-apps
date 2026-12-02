# Panel de eventos de alarma

Práctica de Fundamentos de Data Apps. Se parte del panel del laboratorio y se añade una segunda página para comparar tiempos de respuesta por tipo de evento y hora del día. Todos los datos son sintéticos.

## Ejecutar en local

```bash
pip install -r requirements.txt
streamlit run app.py
```

La aplicación tiene dos páginas:
- **Eventos de alarma**: resumen general, gráficos y descarga de CSV.
- **Tiempos de respuesta**: selector P50, P75, P90 y P95, tabla y gráfico horario por tipo de evento.

Los filtros se conservan al cambiar de página gracias a `st.session_state`. La carga del CSV usa `st.cache_data` y los cálculos están en `datos.py`.

## Publicación

Subir estos archivos al fork del repositorio del laboratorio en GitHub. En Streamlit Community Cloud, seleccionar el fork, la rama principal y `app.py` como archivo de entrada. Comprobar el enlace público en una ventana privada.
