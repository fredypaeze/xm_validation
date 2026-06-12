import pandas as pd
from pydataxm.pydataxm import ReadDB

objeto_api = ReadDB()

colecciones = objeto_api.get_collections()

print(type(colecciones))

df = pd.DataFrame(colecciones)

print(df.head())
print(df.shape)
print(df.columns)

df.to_excel("data/catalogos/colecciones_pydataxm.xlsx", index=False)

print("Archivo generado: data/catalogos/colecciones_pydataxm.xlsx")