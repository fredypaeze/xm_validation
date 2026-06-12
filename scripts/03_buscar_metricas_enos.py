import pandas as pd
from pathlib import Path

ruta = Path("data/catalogos/listado_metricas_xm.xlsx")

if not ruta.exists():
    raise FileNotFoundError(
        "No existe data/catalogos/listado_metricas_xm.xlsx. "
        "Ejecuta primero scripts/01_test_conexion.py"
    )

df = pd.read_excel(ruta)

print("Columnas disponibles:")
print(df.columns.tolist())

# Convierte todo a texto para búsqueda flexible
df_busqueda = df.copy()
for col in df_busqueda.columns:
    df_busqueda[col] = df_busqueda[col].astype(str).str.lower()

palabras_clave = [
    "embalse",
    "volumen",
    "aporte",
    "hidrolog",
    "demanda",
    "generacion",
    "generación",
    "precio",
    "bolsa",
    "termica",
    "térmica",
    "hidraulica",
    "hidráulica",
    "recurso",
    "sin",
    "energia util",
    "energía útil",
]

mascara = False

for col in df_busqueda.columns:
    for palabra in palabras_clave:
        mascara = mascara | df_busqueda[col].str.contains(palabra, na=False)

resultado = df.loc[mascara].copy()

print("Métricas candidatas ENOS:", resultado.shape)

resultado.to_excel("data/catalogos/metricas_candidatas_enos.xlsx", index=False)

print("Archivo generado: data/catalogos/metricas_candidatas_enos.xlsx")