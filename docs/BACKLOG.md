# Backlog analítico - XM Validation Lab

## Objetivo

Registrar el avance, pendientes y líneas futuras del proyecto **XM Validation Lab**, cuyo propósito es construir una herramienta local en Python para explorar, consultar, normalizar, documentar y validar información disponible en la API de XM/Sinergox.

El proyecto busca entender la estructura interna de las métricas publicadas por XM, construir catálogos maestros reutilizables y preparar una base técnica para análisis del sector eléctrico colombiano. El análisis general de XM se mantiene separado de casos de uso específicos como ENOS, balance hidro-térmico, demanda, precios, generación, restricciones, AGPE, FNCER o confiabilidad.

---

## 1. Estructura del proyecto

* [x] Crear carpeta base `xm_validation`.
* [x] Crear entorno virtual local `venv`.
* [x] Crear carpetas base `data`, `logs`, `notebooks`, `reports`, `scripts`, `src`.
* [x] Crear `README.md`.
* [x] Crear `requirements.txt`.
* [x] Crear `.gitignore`.
* [x] Crear carpeta `data/catalogos`.
* [x] Crear carpetas `data/raw` y `data/processed`.
* [ ] Crear carpeta `docs`.
* [ ] Crear subcarpetas `docs/fuentes`, `docs/metodologia`, `docs/gestion`.
* [ ] Crear carpeta `outputs`.
* [ ] Crear subcarpetas `outputs/reports`, `outputs/tables`, `outputs/figures`.
* [ ] Crear carpeta `tests`.
* [ ] Crear carpeta `config`.
* [ ] Crear archivo `config/config.yaml`.
* [ ] Evaluar si `get-pip.py` debe eliminarse del repositorio.
* [ ] Evaluar si `parche.py` debe moverse a `scripts` con un nombre descriptivo o eliminarse.

---

## 2. Conexión con API XM/Sinergox

* [x] Validar acceso a la API pública de XM.
* [x] Confirmar uso del endpoint base `https://servapibi.xm.com.co`.
* [x] Crear script `scripts/01_test_conexion.py`.
* [x] Consultar `ListadoMetricas`.
* [x] Confirmar que la API responde por método `POST`.
* [x] Confirmar uso del endpoint `/lists` para catálogos.
* [x] Identificar que algunas consultas requieren parámetro `Entity`.
* [ ] Crear módulo reutilizable `src/xm_validation/api_xm.py`.
* [ ] Centralizar URL base y parámetros en `config/config.yaml`.
* [ ] Documentar estructura general de consulta de la API.
* [ ] Documentar manejo de errores HTTP.
* [ ] Documentar diferencias entre métricas de serie y métricas de listado.

---

## 3. Catálogo de métricas XM

* [x] Descargar `ListadoMetricas.xlsx`.
* [x] Identificar que `ListadoMetricas` es catálogo, no serie histórica.
* [x] Identificar que el catálogo contiene 193 registros.
* [x] Identificar que existen 142 `MetricId` únicos.
* [x] Identificar que `MetricId` no debe tratarse como llave única.
* [x] Definir llave técnica mínima: `MetricId + Entity + Type + Url + Filter`.
* [x] Identificar tipos de consulta: horaria, diaria, mensual y listados.
* [x] Separar el análisis general de XM del caso específico ENOS.
* [ ] Normalizar `ListadoMetricas` a tabla plana.
* [ ] Crear diccionario técnico de columnas del catálogo.
* [ ] Clasificar métricas por frecuencia.
* [ ] Clasificar métricas por entidad.
* [ ] Clasificar métricas por unidad de medida.
* [ ] Identificar métricas con filtro obligatorio.
* [ ] Identificar métricas candidatas para análisis posteriores.

---

## 4. Catálogos maestros XM

* [x] Descargar `ListadoAgentes.xlsx`.
* [x] Descargar `ListadoEmbalses.xlsx`.
* [x] Descargar `ListadoMetricas.xlsx`.
* [x] Descargar `ListadoRecursos.xlsx`.
* [x] Descargar `ListadoRios.xlsx`.
* [x] Diagnosticar error inicial de `ListadoAGPE`.
* [x] Identificar que `ListadoAGPE` requiere `Entity = Agente`.
* [x] Descargar `ListadoAGPE_lists_con_entity.xlsx`.
* [x] Descargar variante diagnóstica `ListadoAGPE_lists_con_fechas_entity.xlsx`.
* [ ] Definir `ListadoAGPE_lists_con_entity.xlsx` como catálogo maestro principal.
* [ ] Mover catálogos maestros definitivos a `data/catalogos/maestros`.
* [ ] Mantener variantes diagnósticas en `reports` o `docs/fuentes`.
* [ ] Documentar fecha de descarga de cada catálogo.
* [ ] Documentar método de consulta de cada catálogo.
* [ ] Crear resumen de catálogos maestros.

---

## 5. Normalización de catálogos

* [ ] Crear script `scripts/05_normalizar_catalogos_maestros_xm.py`.
* [ ] Leer archivos desde `data/catalogos`.
* [ ] Convertir campo `ListEntities` en columnas planas.
* [ ] Normalizar `ListadoMetricas`.
* [ ] Normalizar `ListadoRecursos`.
* [ ] Normalizar `ListadoAgentes`.
* [ ] Normalizar `ListadoEmbalses`.
* [ ] Normalizar `ListadoRios`.
* [ ] Normalizar `ListadoAGPE`.
* [ ] Exportar archivo consolidado `outputs/tables/catalogos_maestros_xm_normalizados.xlsx`.
* [ ] Exportar versiones CSV de cada catálogo normalizado.
* [ ] Crear funciones reutilizables en `src/xm_validation/catalogos.py`.
* [ ] Documentar supuestos de normalización.

---

## 6. Calidad de catálogos

* [ ] Contar registros por catálogo.
* [ ] Contar códigos únicos por catálogo.
* [ ] Detectar duplicados en agentes.
* [ ] Detectar duplicados en embalses.
* [ ] Detectar duplicados en recursos.
* [ ] Detectar duplicados en AGPE.
* [ ] Detectar valores nulos críticos.
* [ ] Identificar recursos sin tipo.
* [ ] Identificar recursos sin agente asociado.
* [ ] Identificar agentes sin nombre.
* [ ] Identificar embalses con agregaciones.
* [ ] Crear reporte `outputs/reports/calidad_catalogos_xm.xlsx`.
* [ ] Definir reglas mínimas de calidad para aceptar un catálogo.

---

## 7. Matriz maestra de entendimiento XM

* [ ] Crear archivo `outputs/tables/matriz_entendimiento_xm.xlsx`.
* [ ] Relacionar cada métrica con su endpoint.
* [ ] Relacionar cada métrica con su entidad.
* [ ] Relacionar cada métrica con su unidad de medida.
* [ ] Relacionar cada métrica con su catálogo maestro asociado.
* [ ] Identificar si la métrica requiere filtro.
* [ ] Identificar si la métrica es de sistema, recurso, agente, embalse, río, área, subárea, enlace u otra entidad.
* [ ] Crear columna `categoria_gea`.
* [ ] Crear columna `linea_analitica_sugerida`.
* [ ] Crear columna `prioridad_exploracion`.
* [ ] Crear columna `observacion_tecnica`.
* [ ] Separar métricas de catálogo y métricas de serie temporal.
* [ ] Separar métricas operativas y métricas estructurales.

---

## 8. Taxonomía analítica XM

* [ ] Definir taxonomía general de métricas XM.
* [ ] Clasificar métricas de demanda.
* [ ] Clasificar métricas de generación.
* [ ] Clasificar métricas de hidrología y embalses.
* [ ] Clasificar métricas de precios.
* [ ] Clasificar métricas de bolsa y contratos.
* [ ] Clasificar métricas de restricciones y reconciliaciones.
* [ ] Clasificar métricas de confiabilidad.
* [ ] Clasificar métricas de combustibles.
* [ ] Clasificar métricas de emisiones.
* [ ] Clasificar métricas de intercambios internacionales.
* [ ] Clasificar métricas de continuidad y demanda no atendida.
* [ ] Clasificar métricas de FNCER y AGPE.
* [ ] Documentar criterios de clasificación.

---

## 9. Perfilado muestral de métricas

* [ ] No iniciar hasta normalizar catálogos.
* [ ] Diseñar estrategia de consulta muestral.
* [ ] Definir ventana mínima para métricas horarias.
* [ ] Definir ventana mínima para métricas diarias.
* [ ] Definir ventana mínima para métricas mensuales.
* [ ] Crear script `scripts/06_perfil_muestral_metricas_xm.py`.
* [ ] Consultar muestra corta, no histórico completo.
* [ ] Medir filas devueltas por métrica.
* [ ] Medir columnas devueltas por métrica.
* [ ] Detectar columnas de fecha.
* [ ] Detectar columnas numéricas.
* [ ] Detectar columnas de entidad.
* [ ] Detectar nulos.
* [ ] Detectar duplicados.
* [ ] Registrar errores de consulta.
* [ ] Crear reporte `outputs/reports/perfil_muestral_metricas_xm.xlsx`.
* [ ] Definir métricas candidatas para exploración profunda.

---

## 10. Descarga histórica controlada

* [ ] No iniciar en la fase actual.
* [ ] Seleccionar métricas prioritarias después del perfil muestral.
* [ ] Definir periodo histórico por métrica.
* [ ] Descargar por ventanas según tipo de métrica.
* [ ] Guardar datos crudos en `data/raw`.
* [ ] Guardar datos intermedios en `data/interim`.
* [ ] Guardar datos procesados en `data/processed`.
* [ ] Crear bitácora de descarga.
* [ ] Validar completitud temporal.
* [ ] Validar duplicados.
* [ ] Validar consistencia de unidades.
* [ ] Documentar fallos de consulta.
* [ ] Construir paneles solo con métricas priorizadas.

---

## 11. Casos de uso futuros

* [ ] Explorador general de métricas XM.
* [ ] Diccionario técnico de XM para analistas.
* [ ] Tablero de inventario de datos XM.
* [ ] Validador de calidad de métricas.
* [ ] Análisis de demanda.
* [ ] Análisis de generación.
* [ ] Análisis de precios de bolsa.
* [ ] Análisis de contratos y bolsa.
* [ ] Análisis de hidrología y embalses.
* [ ] Análisis de restricciones.
* [ ] Análisis de confiabilidad.
* [ ] Análisis de disponibilidad.
* [ ] Análisis de AGPE y FNCER.
* [ ] Análisis de emisiones.
* [ ] Análisis de intercambios internacionales.
* [ ] Modelo ENOS.
* [ ] Balance hidro-térmico.
* [ ] Apoyo a estudios estratégicos del sector energético.

---

## 12. Documentación

* [ ] Actualizar `README.md`.
* [ ] Documentar instalación del entorno.
* [ ] Documentar estructura de carpetas.
* [ ] Documentar scripts disponibles.
* [ ] Documentar flujo recomendado.
* [ ] Documentar fuentes XM utilizadas.
* [ ] Documentar límites conocidos de la API.
* [ ] Documentar criterios de calidad.
* [ ] Crear `docs/fuentes/fuentes_xm.md`.
* [ ] Crear `docs/metodologia/metodologia_crisp_dm.md`.
* [ ] Crear `docs/gestion/guia_colaboracion.md`.
* [ ] Crear `docs/gestion/convenciones_git.md`.

---

## 13. Colaboración y GitHub

* [ ] Inicializar repositorio Git.
* [ ] Revisar `.gitignore`.
* [ ] Evitar subir `venv`.
* [ ] Evitar subir `get-pip.py`.
* [ ] Evitar subir archivos pesados de `data/raw`.
* [ ] Definir qué catálogos pueden versionarse.
* [ ] Crear repositorio remoto en GitHub.
* [ ] Crear ramas de trabajo.
* [ ] Crear issues por bloque de backlog.
* [ ] Crear etiquetas: `catalogos`, `api`, `normalizacion`, `calidad`, `documentacion`, `muestral`, `historico`, `bug`.
* [ ] Crear tablero GitHub Projects o Taiga.
* [ ] Definir convención de commits.
* [ ] Documentar flujo de contribución.

---

## 14. Pruebas

* [ ] Crear prueba de conexión a API XM.
* [ ] Crear prueba de lectura de catálogo.
* [ ] Crear prueba de normalización de `ListEntities`.
* [ ] Crear prueba de exportación de resultados.
* [ ] Crear prueba de detección de duplicados.
* [ ] Crear prueba de manejo de errores HTTP.
* [ ] Crear prueba de respuesta vacía.
* [ ] Crear prueba de métrica con `Entity`.
* [ ] Crear prueba de métrica con `Filter`.

---

## 15. Entregables iniciales

* [x] Estructura base del proyecto.
* [x] Conexión inicial a API XM.
* [x] Catálogo de métricas descargado.
* [x] Catálogos maestros principales descargados.
* [x] Diagnóstico de `ListadoAGPE`.
* [x] Descarga funcional de `ListadoAGPE`.
* [ ] Catálogos maestros normalizados.
* [ ] Matriz maestra de entendimiento XM.
* [ ] Taxonomía analítica XM.
* [ ] Reporte de calidad de catálogos.
* [ ] Perfil muestral de métricas.
* [ ] Documentación técnica inicial.
* [ ] Repositorio GitHub estructurado.
* [ ] Primer tablero colaborativo.

---

## 16. Riesgos y limitaciones

* [ ] Algunas métricas pueden aparecer en catálogo pero no responder correctamente.
* [ ] Algunas métricas pueden requerir `Entity`.
* [ ] Algunas métricas pueden requerir `Filter`.
* [ ] Algunas respuestas de API pueden cambiar de estructura.
* [ ] Algunas métricas pueden tener nombres poco interpretables.
* [ ] Algunos catálogos pueden contener duplicados válidos o agregaciones.
* [ ] No se debe asumir que `MetricId` es llave única.
* [ ] No se debe iniciar descarga histórica sin priorización.
* [ ] No se debe subir información pesada o sensible al repositorio.
* [ ] Se debe documentar toda excepción encontrada en la API.

---

## 17. Próxima tarea prioritaria

Construir el script:

```text
scripts/05_normalizar_catalogos_maestros_xm.py
```

Objetivo:

```text
Tomar los archivos de catálogos maestros descargados desde XM, convertir el campo ListEntities en columnas planas, generar tablas normalizadas y exportar un archivo consolidado para análisis posterior.
```

Salida esperada:

```text
outputs/tables/catalogos_maestros_xm_normalizados.xlsx
```

Hojas esperadas:

```text
resumen
metricas
recursos
agentes
embalses
rios
agpe
diagnostico
```
