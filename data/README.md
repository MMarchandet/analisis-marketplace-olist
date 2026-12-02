# Datos

Dataset: **Brazilian E-Commerce Public Dataset by Olist** (Kaggle, licencia CC BY-NC-SA 4.0).
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Unos 100.000 pedidos hechos entre 2016 y 2018 en el marketplace Olist (Brasil), con vendedores, productos, pagos, entregas y reseñas.

## Cómo descargarlo

1. Entra al enlace con tu cuenta de Kaggle y pulsa **Download**.
2. Descomprime el ZIP dentro de `data/raw/`.

Deben quedar estos 9 archivos:

| Archivo | Contenido |
|---|---|
| `olist_orders_dataset.csv` | Pedidos: estado y fechas de compra, aprobación, envío y entrega |
| `olist_order_items_dataset.csv` | Productos de cada pedido, vendedor, precio y flete |
| `olist_order_payments_dataset.csv` | Pagos: método, cuotas y monto |
| `olist_order_reviews_dataset.csv` | Reseñas: puntaje de 1 a 5 y comentarios |
| `olist_customers_dataset.csv` | Clientes y su ubicación |
| `olist_sellers_dataset.csv` | Vendedores y su ubicación |
| `olist_products_dataset.csv` | Productos y su categoría (en portugués) |
| `product_category_name_translation.csv` | Traducción de las categorías al inglés |
| `olist_geolocation_dataset.csv` | Coordenadas por código postal |

Los CSV no se suben al repositorio (están en `.gitignore`).
