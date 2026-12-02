"""Corre un archivo .sql contra data/olist.duckdb y muestra el resultado de cada consulta.

Uso:  python src/consultar.py sql/01_ventas_mensuales.sql
"""
import sys
from pathlib import Path

import duckdb

BASE = Path(__file__).resolve().parent.parent / "data" / "olist.duckdb"


def main() -> None:
    sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")  # la consola de Windows no muestra los bordes de las tablas
    if len(sys.argv) != 2:
        raise SystemExit("Uso: python src/consultar.py sql/<archivo>.sql")
    texto = Path(sys.argv[1]).read_text(encoding="utf-8")
    consultas = [c.strip() for c in texto.split(";") if c.strip() and not all(
        linea.strip().startswith("--") or not linea.strip() for linea in c.splitlines())]
    if not consultas:
        raise SystemExit("El archivo no tiene consultas todavía.")

    con = duckdb.connect(str(BASE), read_only=True)
    for i, consulta in enumerate(consultas, start=1):
        print(f"\n--- Consulta {i} ---")
        con.sql(consulta).show(max_rows=30)
    con.close()


if __name__ == "__main__":
    main()
