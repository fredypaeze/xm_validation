import requests
import pandas as pd

URL = "https://servapibi.xm.com.co/lists"

body = {
    "MetricId": "ListadoMetricas"
}

response = requests.post(URL, json=body, timeout=60)

print("Status code:", response.status_code)

if response.status_code != 200:
    print(response.text)
    raise SystemExit("Error consultando API XM")

data = response.json()

print(type(data))
print(data.keys() if isinstance(data, dict) else "Respuesta no es diccionario")

# Intento flexible de convertir a DataFrame
if isinstance(data, dict):
    for key, value in data.items():
        print("Key:", key, "| Type:", type(value))

    # En varias APIs el bloque útil viene en una llave interna
    posibles_llaves = ["Items", "data", "Data", "result", "Result"]

    df = None
    for key in posibles_llaves:
        if key in data:
            df = pd.DataFrame(data[key])
            break

    if df is None:
        df = pd.DataFrame(data)

else:
    df = pd.DataFrame(data)

print(df.head())
print(df.shape)

df.to_excel("data/catalogos/listado_metricas_xm.xlsx", index=False)

print("Archivo generado: data/catalogos/listado_metricas_xm.xlsx")