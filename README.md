# XM Validation Lab

Proyecto local en Python para explorar, consultar y validar información disponible en la API de XM/Sinergox.

## Objetivo

Identificar métricas útiles de XM para proyectos analíticos del sector energético, especialmente modelos asociados a ENOS, embalses, demanda, generación, precios y riesgo operativo.

## Alcance inicial

- Conexión a la API pública de XM.
- Descarga del catálogo de métricas.
- Búsqueda de variables candidatas.
- Clasificación temática de métricas.
- Validación básica de calidad de datos.
- Generación de reportes técnicos en Excel.

## Fuente principal

API XM/Sinergox:

https://servapibi.xm.com.co

## Estructura

- `src/xm_validation`: funciones reutilizables.
- `scripts`: ejecuciones concretas.
- `data/catalogos`: catálogos descargados desde XM.
- `data/raw`: datos originales descargados.
- `data/processed`: datos procesados.
- `reports`: reportes de validación.