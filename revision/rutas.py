# Rutas de la revisión, relativas a la carpeta «Herramientas para traduccion» (la de herramienta_traduccion.py).
from pathlib import Path

HERR = Path(__file__).resolve().parent.parent
TEXTOS = HERR / "trabajo" / "textos.csv"            # lo saca «EXTRAER textos.bat»
ARMP = HERR / "trabajo" / "en" / "db_json"           # tablas inglesas en JSON (también las saca EXTRAER)
TALK_EN = HERR / "trabajo" / "en" / "talk_todo"      # talk.par inglés extraído (también lo saca EXTRAER)
TALK_INDICE = HERR / "datos" / "talk_indice.csv"
HABLANTES = HERR / "datos" / "hablantes_y6.json"     # número de hablante -> nombre y género
GUIA = HERR / "datos" / "GUIA_TRADUCCION.md"
FICHA = HERR / "datos" / "PERSONAJES_Y_GENERO.md"
CUOTAS = Path(__file__).resolve().parent / "cuotas.json"
