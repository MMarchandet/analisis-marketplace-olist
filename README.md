# Análisis de un marketplace de e-commerce (Olist)

Análisis de unos 100.000 pedidos del marketplace brasileño **Olist** (2016–2018) con **SQL y Python**: ventas, categorías, logística de entregas, vendedores, pagos, segmentación de clientes (RFM) y retención por cohortes.

> 🚧 En construcción. Avance en [PLAN.md](PLAN.md).

## Preguntas de negocio

1. ¿Cómo evolucionan las ventas y los pedidos mes a mes?
2. ¿Qué categorías generan más ingresos y cuáles tienen peores reseñas?
3. ¿Cuánto tardan las entregas y cómo afecta el retraso a la reseña?
4. ¿Qué tan concentradas están las ventas en pocos vendedores?
5. ¿Cómo pagan los clientes?
6. ¿Qué segmentos de clientes hay según recencia, frecuencia y monto (RFM)?
7. ¿Qué % de clientes vuelve a comprar? (retención por cohortes)

## Tecnologías

SQL (DuckDB) · Python · pandas · matplotlib · Jupyter · Streamlit

## Estructura

```
data/        datos (los CSV no se suben; ver data/README.md)
sql/         una consulta por pregunta de negocio
src/         scripts de Python (carga de datos)
notebooks/   análisis y gráficos
app/         dashboard en Streamlit
reports/     hallazgos y gráficos finales
```

## Cómo correrlo

```bash
python -m venv .venv
.venv\Scripts\activate          # en Linux o macOS: source .venv/bin/activate
pip install -r requirements.txt

# 1. Descarga el dataset (ver data/README.md) en data/raw/
# 2. Carga los CSV en una base DuckDB
python src/cargar_datos.py

# 3. Corre una consulta
duckdb data/olist.duckdb < sql/01_ventas_mensuales.sql
```

## Hallazgos

_Se completan a medida que avanza el análisis._

## Datos

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), licencia CC BY-NC-SA 4.0.
