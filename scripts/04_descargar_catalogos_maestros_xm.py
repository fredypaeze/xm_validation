import requests
import pandas as pd
from pathlib import Path

URL = "https://servapibi.xm.com.co/lists"

SALIDA_DIR = Path("data/catalogos/maestros")
SALIDA_DIR.mkdir(parents=True, exist_ok=True)

catalogos = [
    "ListadoMetricas",
    "ListadoRecursos",
    "ListadoAgentes",
    "ListadoRios",
    "ListadoEmbalses",
    "ListadoAGPE",
]

def normalizar_respuesta(data):
    if isinstance(data, list):
        return pd.json_normalize(data)

    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, list):
                return pd.json_normalize(value)

        return pd.json_normalize(data)

    return pd.DataFrame()

resumen = []

for catalogo in catalogos:
    print(f"Consultando {catalogo}...")

    body = {
        "MetricId": catalogo
    }

    try:
        response = requests.post(URL, json=body, timeout=60)

        if response.status_code != 200:
            resumen.append({
                "catalogo": catalogo,
                "estado": "ERROR_HTTP",
                "status_code": response.status_code,
                "filas": 0,
                "columnas": 0,
                "error": response.text[:500]
            })
            continue

        data = response.json()
        df = normalizar_respuesta(data)

        salida = SALIDA_DIR / f"{catalogo}.xlsx"
        df.to_excel(salida, index=False)

        resumen.append({
            "catalogo": catalogo,
            "estado": "OK",
            "status_code": response.status_code,
            "filas": len(df),
            "columnas": len(df.columns),
            "error": None
        })

        print(f"OK: {catalogo} | filas={len(df)} | columnas={len(df.columns)}")

    except Exception as e:
        resumen.append({
            "catalogo": catalogo,
            "estado": "EXCEPCION",
            "status_code": None,
            "filas": 0,
            "columnas": 0,
            "error": str(e)
        })

df_resumen = pd.DataFrame(resumen)
df_resumen.to_excel("reports/resumen_catalogos_maestros_xm.xlsx", index=False)

print("\nProceso terminado.")
print("Revisa: data/catalogos/maestros/")
print("Revisa: reports/resumen_catalogos_maestros_xm.xlsx")