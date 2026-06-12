import requests
import pandas as pd
from pathlib import Path
from datetime import date, timedelta

BASE = "https://servapibi.xm.com.co"

hoy = date.today()
ayer = hoy - timedelta(days=1)
hace_30 = hoy - timedelta(days=30)

pruebas = [
    {
        "nombre": "lists_solo_metricid",
        "url": f"{BASE}/lists",
        "body": {
            "MetricId": "ListadoAGPE"
        }
    },
    {
        "nombre": "lists_con_entity",
        "url": f"{BASE}/lists",
        "body": {
            "MetricId": "ListadoAGPE",
            "Entity": "Agente"
        }
    },
    {
        "nombre": "lists_con_fechas_entity",
        "url": f"{BASE}/lists",
        "body": {
            "MetricId": "ListadoAGPE",
            "StartDate": hace_30.strftime("%Y-%m-%d"),
            "EndDate": ayer.strftime("%Y-%m-%d"),
            "Entity": "Agente"
        }
    },
    {
        "nombre": "list_solo_metricid",
        "url": f"{BASE}/list",
        "body": {
            "MetricId": "ListadoAGPE"
        }
    },
    {
        "nombre": "list_con_entity",
        "url": f"{BASE}/list",
        "body": {
            "MetricId": "ListadoAGPE",
            "Entity": "Agente"
        }
    },
    {
        "nombre": "list_con_fechas_entity",
        "url": f"{BASE}/list",
        "body": {
            "MetricId": "ListadoAGPE",
            "StartDate": hace_30.strftime("%Y-%m-%d"),
            "EndDate": ayer.strftime("%Y-%m-%d"),
            "Entity": "Agente"
        }
    },
]


def normalizar(data):
    if isinstance(data, list):
        return pd.json_normalize(data)

    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, list):
                return pd.json_normalize(value)

        return pd.json_normalize(data)

    return pd.DataFrame()


Path("reports").mkdir(parents=True, exist_ok=True)
Path("data/catalogos/maestros").mkdir(parents=True, exist_ok=True)

resumen = []

for prueba in pruebas:
    print("\n" + "=" * 80)
    print("Prueba:", prueba["nombre"])
    print("URL:", prueba["url"])
    print("Body:", prueba["body"])

    try:
        response = requests.post(
            prueba["url"],
            json=prueba["body"],
            timeout=60
        )

        print("Status:", response.status_code)
        print("Respuesta texto:", response.text[:500])

        fila = {
            "prueba": prueba["nombre"],
            "url": prueba["url"],
            "body": str(prueba["body"]),
            "status_code": response.status_code,
            "ok": response.ok,
            "filas": 0,
            "columnas": 0,
            "error": None,
            "respuesta_texto": response.text[:1000]
        }

        if response.ok:
            data = response.json()
            df = normalizar(data)

            fila["filas"] = len(df)
            fila["columnas"] = len(df.columns)

            salida = f"data/catalogos/maestros/ListadoAGPE_{prueba['nombre']}.xlsx"
            df.to_excel(salida, index=False)

            print("OK. Archivo generado:", salida)
            print("Shape:", df.shape)

        resumen.append(fila)

    except Exception as e:
        print("Error:", str(e))

        resumen.append({
            "prueba": prueba["nombre"],
            "url": prueba["url"],
            "body": str(prueba["body"]),
            "status_code": None,
            "ok": False,
            "filas": 0,
            "columnas": 0,
            "error": str(e),
            "respuesta_texto": None
        })

df_resumen = pd.DataFrame(resumen)
df_resumen.to_excel("reports/diagnostico_listado_agpe.xlsx", index=False)

print("\nDiagnóstico terminado.")
print("Revisa: reports/diagnostico_listado_agpe.xlsx")