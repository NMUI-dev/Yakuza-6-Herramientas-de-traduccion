# Prueba del filtro es_texto() de herramienta_traduccion.py: qué se extrae para traducir y qué se deja (códigos).
# Uso: python prueba_filtro.py   (sale con error si algún caso falla)
# v1.0.5: antes «B-Bullshit.», «Th-Thanks...» o «...Haruto.» se tomaban por código y se quedaban en inglés en el juego.
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from herramienta_traduccion import es_texto

TEXTO = ["B-Bullshit.", "Th-Thanks...", "...Haruto.", "Wh-Whoa.", "Fine.", "Dammit.", "Loading...", "Kiryu-san.",
         "Hmph.", "Be-Yua-tiful.", "Thanks", "Hello there.", "Get out!\nAnd don't come back!"]
CODIGO = ["COM_clan_Brawler", "clan_menu_kamuro_01", "60.0Hz", "a01_050.par", "ui/title.dds", "", "   ", "abc",
          "株式会社"]
mal = [s for s in TEXTO if not es_texto(s)] + [s for s in CODIGO if es_texto(s)]
for s in mal:
    print("FALLO:", repr(s), "->", es_texto(s))
print("es_texto: %d casos, %d fallos" % (len(TEXTO) + len(CODIGO), len(mal)))
sys.exit(1 if mal else 0)
