"""Carga los CSV de data/raw/ en una base DuckDB (data/olist.duckdb), una tabla por archivo.

Uso:  python src/cargar_datos.py
"""
import sys
from pathlib import Path

import duckdb

RAIZ = Path(__file__).resolve().parent.parent
CARPETA_CSV = RAIZ / "data" / "raw"
BASE = RAIZ / "data" / "olist.duckdb"

# nombre del archivo -> nombre corto de la tabla
TABLAS = {
    "olist_orders_dataset.csv": "orders",
    "olist_order_items_dataset.csv": "order_items",
    "olist_order_payments_dataset.csv": "payments",
    "olist_order_reviews_dataset.csv": "reviews",
    "olist_customers_dataset.csv": "customers",
    "olist_sellers_dataset.csv": "sellers",
    "olist_products_dataset.csv": "products",
    "product_category_name_translation.csv": "category_translation",
    "olist_geolocation_dataset.csv": "geolocation",
}


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    faltan = [archivo for archivo in TABLAS if not (CARPETA_CSV / archivo).exists()]
    if faltan:
        raise SystemExit("Faltan archivos en data/raw/ (ver data/README.md):\n  " + "\n  ".join(faltan))

    con = duckdb.connect(str(BASE))
    for archivo, tabla in TABLAS.items():
        ruta = (CARPETA_CSV / archivo).as_posix()
        con.execute(f"CREATE OR REPLACE TABLE {tabla} AS SELECT * FROM read_csv_auto('{ruta}')")
        filas = con.execute(f"SELECT COUNT(*) FROM {tabla}").fetchone()[0]
        print(f"{tabla:<22} {filas:>9,} filas")
    con.close()
    print(f"\nBase creada en {BASE}")


if __name__ == "__main__":
    main()
