# Plan del proyecto

## Etapa 1 — Preparación
- [ ] Descargar el dataset de Kaggle en `data/raw/` (ver `data/README.md`)
- [ ] Crear el entorno e instalar dependencias (`pip install -r requirements.txt`)
- [ ] Correr `python src/cargar_datos.py` y revisar las filas de cada tabla

## Etapa 2 — Consultas SQL (las escribes tú, una por archivo en `sql/`)
- [ ] 00 Exploración: tablas, nulos, duplicados, rango de fechas
- [ ] 01 Ventas mensuales
- [ ] 02 Categorías: ingresos y reseñas
- [ ] 03 Entregas y retrasos
- [ ] 04 Concentración de vendedores (Pareto)
- [ ] 05 Métodos de pago
- [ ] 06 Segmentación RFM
- [ ] 07 Retención por cohortes

Cada archivo trae la pregunta, el resultado esperado y pistas. Después de cada consulta, anota en 2–3 líneas qué encontraste.

## Etapa 3 — Notebook de análisis
- [ ] `notebooks/analisis.ipynb`: correr las consultas desde Python, graficar con matplotlib y comentar cada hallazgo

## Etapa 4 — Dashboard
- [ ] `app/dashboard.py` en Streamlit: ventas por mes, top categorías, entregas por estado y segmentos RFM, con filtro por fecha

## Etapa 5 — Cierre
- [ ] Completar la sección **Hallazgos** del README con 5–7 conclusiones y cifras
- [ ] Agregar 2–3 gráficos al README (`reports/`)
- [ ] Fijar el repo en el perfil de GitHub y agregarlo al CV
