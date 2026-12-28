# Pipeline ETL: Limpieza y Validación de Datos de Ventas

Pipeline modular en Python (`pandas`) diseñado para extraer, limpiar, validar y transformar un dataset crudo de transacciones comerciales (`ventas_sucias.csv`) en una tabla lista para análisis y carga en sistemas de Business Intelligence.

## Arquitectura y Flujo del Pipeline (ETL)

1. **Extract (`Extraer`):** Lectura del archivo fuente desde `data/raw/ventas_sucias.csv`.
2. **Transform (`Transformar`):**
   - **Limpieza estructural:** Eliminación de registros completamente vacíos y filas duplicadas; estandarización de encabezados a mayúsculas.
   - **Normalización de texto:** Limpieza de espacios y estandarización de catálogos como `CIUDAD`.
   - **Parseo numérico:** Eliminación de símbolos monetarios (`$`, `COP`) y normalización de separadores de miles/decimales en `PRECIO_UNITARIO` y `CANTIDAD`.
   - **Reglas de negocio:** Filtrado de valores nulos, precios o cantidades `<= 0` y valores atípicos (`CANTIDAD >= 1000`).
   - **Normalización temporal:** Conversión de fechas mixtas a `datetime` y exclusión de fechas inválidas o futuras.
   - **Enriquecimiento:** Cálculo de la métrica `TOTAL_VENTA = CANTIDAD * PRECIO_UNITARIO`.
3. **Load (`cargar`):** Exportación del dataset depurado (28 registros válidos de 40 iniciales) hacia `data/processed/RESULTADO_PROYECTO1.csv`.

## Estructura del Proyecto

```text
├── data/
│   ├── raw/             # Datos crudos de entrada
│   └── processed/       # Datos limpios listos para consumo BI
├── src/
│   └── limpiar_ventas.py
├── .gitignore
├── requirements.txt
└── README.md