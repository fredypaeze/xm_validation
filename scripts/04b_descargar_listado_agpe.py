import requests
import pandas as pd
from pathlib import Path

URL = "https://servapibi.xm.com.co/lists"

body = {
    "MetricId": "ListadoAGPE"
}

response = requests.post(URL, json=body, timeout=60)
response.raise_for_status()

data = response.json()

def normalizar_respuesta(data):
    if isinstance(data, list):
        return pd.json_normalize(data)

    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, list):
                return pd.json_normalize(value)

        return pd.json_normalize(data)

    return pd.DataFrame()

df = normalizar_respuesta(data)

Path("data/catalogos/maestros").mkdir(parents=True, exist_ok=True)

df.to_excel("data/catalogos/maestros/ListadoAGPE.xlsx", index=False)

print(df.head())
print(df.shape)