# Proyecto 01 - EDA · Amazon Sales Report

Exploración, limpieza y visualización de un dataset de ventas de Amazon India. El objetivo es entender la calidad de los datos originales, preparar un set limpio para trabajo analítico y responder preguntas de negocio sencillas sobre montos, categorías, geografía y promociones.

## ¿Qué encontrarás aquí?
- `data/`: CSV original (`Amazon Sale Report.csv`) y limpio (`Amazon_Sale_Report_clean.csv`).
- `notebooks/1. Exploracion.ipynb`: radiografía inicial del dataset (columnas, nulos, duplicados, coherencia).
- `notebooks/2. Limpieza y Normalizacion de datos.ipynb`: depuración, transformaciones y export del CSV listo para usar.
- `notebooks/3. Visualizaciones.ipynb`: gráficos orientados a resolver preguntas del "negocio".
- `notebooks/utils/func.py`: helpers para conteos categóricos, geocodificación de códigos postales y gráficos reutilizables.

## Cómo reproducir el análisis
1. **Crear un entorno** (recomendado):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```
2. **Instalar dependencias**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Colocar los datos** en `data/` (el CSV original proviene de [Kaggle](https://www.kaggle.com/datasets/thedevastator/unlock-profits-with-e-commerce-sales-data)).
4. **Ejecutar los notebooks** en orden desde `notebooks/` para replicar cada etapa del flujo.

## Flujo de trabajo resumido
| Paso | Notebook | Qué se hace |
| --- | --- | --- |
| 1 | Exploración | Conteo de columnas, tipos, nulos, duplicados y primeras hipótesis (por ejemplo, 6% de `Amount` vacío y nombres con espacios). |
| 2 | Limpieza | Filtrado por canal Amazon.in, normalización de nombres, imputaciones (ej. `Courier Status`), tipados (`DATE`, `SHIP_POSTAL_CODE`), columna booleana `HAS_PROMOTION` y export final. |
| 3 | Visualizaciones | Histogramas de montos, top categorías, heatmap geográfico por estado, evolución diaria y efecto de promociones. |

## Hallazgos clave
- Ventas concentradas en tickets medios (₹450-₹800) con mediana ≈ ₹622.
- Categorías **Kurta** y **Set** representan ~78% de pedidos.
- Cinco estados (Maharashtra, Karnataka, Tamil Nadu, Telangana, Uttar Pradesh) concentran ~55% de las órdenes.
- Los días pico superan ₹1.2M mientras que los más bajos bajan de ₹0.1M, importante para planificación de inventario y logística.
- Las promociones participan en ~62% de las ventas y elevan el ticket promedio ~₹160 vs. pedidos sin promoción.

## Licencia

Este proyecto es para fines educativos.

