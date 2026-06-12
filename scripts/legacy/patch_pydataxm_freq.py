import os

f = r'C:\Users\fredy\Proyectos\minenergia\xm_validation\venv\Lib\site-packages\pydataxm\pydataxm.py'
content = open(f).read()
content = content.replace("freq='M'", "freq='ME'")
open(f, 'w').write(content)
print('Parche OK')