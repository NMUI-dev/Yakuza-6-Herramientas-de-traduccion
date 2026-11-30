# Yakuza 6: The Song of Life: herramientas y guía para traducir

Todo lo necesario para corregir la traducción al español de Yakuza 6: The Song of Life, pasarla a otro idioma o
traducir otro juego de la saga. **Incluye los `.exe`**, así que no hay que descargar nada más que Python.

**Para jugar no hace falta nada de esto:** descarga la
[traducción](https://github.com/NMUI-dev/Yakuza-6-The-Song-of-Life-Espa-ol-Spanish/releases/latest).

## Empieza aquí

**[Paso a paso](PASO_A_PASO.txt)**: qué se hizo, con qué programas, dónde guarda el texto el juego y qué trampas tiene.
**[Cómo usar el programa](COMO_USAR.txt)**: sacar todos los textos a una hoja, corregirlos y volver a meterlos.

En resumen:

1. Descarga y descomprime la [traducción](https://github.com/NMUI-dev/Yakuza-6-The-Song-of-Life-Espa-ol-Spanish/releases/latest).
2. Descomprime este repositorio **dentro** de esa carpeta, en una carpeta llamada `Herramientas para traduccion`
   (junto a `archivos` y a `INSTALAR o QUITAR.bat`).
3. Instala [Python 3](https://www.python.org) y marca **Add python.exe to PATH**.
4. Doble clic en `EXTRAER textos.bat`.
5. Corrige la columna `espanol` de `trabajo\textos.csv`.
6. Doble clic en `APLICAR textos.bat`.
7. Instala con `INSTALAR o QUITAR.bat`, en la carpeta de la traducción.

## Las cifras

| | |
|---|--:|
| Textos distintos | 29.510 |
| Textos traducidos (el resto son nombres, marcas y códigos) | 28.072 |
| Veces que aparecen en el juego | 61.542 |
| Letras en inglés | 1.477.607 |
| Imágenes con texto traducidas | 323 |
| Archivos del juego que cambian | 223 |

## Qué hay aquí

| Archivo | Para qué |
|---|---|
| `PASO_A_PASO.txt` | Qué se hizo y cómo funciona el juego por dentro |
| `COMO_USAR.txt` | Cómo usar el programa de textos |
| `EXTRAER textos.bat`, `APLICAR textos.bat` | Sacan los textos a una hoja y los vuelven a meter |
| `herramienta_traduccion.py` | El programa que usan esos `.bat` |
| `datos/` | Dónde está cada texto: tablas, diálogos y subtítulos de escenas |
| `datos/hablantes_y6.json` | Número de hablante de cada diálogo → personaje y género |
| `datos/GUIA_TRADUCCION.md`, `datos/PERSONAJES_Y_GENERO.md` | Reglas de la traducción y ficha de cada personaje (trato, género, cómo habla) |
| `revision/` | Revisión por escenas: la conversación entera, con quién habla, para corregir con contexto |
| `programas/ParTool/` | Abre y rearma los `.par` |
| `programas/reARMP/` | Lee y escribe las tablas ARMP |

Este repositorio no lleva archivos del juego, así que necesitas tu propia copia. Tampoco se suben `trabajo/` ni
`salida/`, las carpetas que se crean al usarlo.

## Antes de corregir diálogos

- Mira **quién habla y a quién**: el inglés no marca el género («I'm sure», «Are you ready?»). Kiryu es hombre; las
  anfitrionas hablan de sí en femenino.
- Cada frase inglesa distinta se traduce **una sola vez** para todo el juego (columna `veces`). Si sale en escenas con
  personas distintas, usa una forma que valga para todas («¿De verdad?» en vez de «¿Estás seguro?»).
- En el chat en vivo, lo que se teclea va en MAYÚSCULAS sin tildes y no debe quedar cortado a media frase.

## Revisar por escenas (`revision/`)

Así se revisó la v1.0.5: cada frase se lee dentro de su conversación (quién habla, a quién, qué se dijo antes y después).
Primero `EXTRAER textos.bat`; luego, dentro de `revision/`:

1. `python armar_escenas.py` junta cada escena en orden, con el hablante, y la reparte en `paquetes/`.
   `python armar_textos.py` añade correos, misiones, chat en vivo y demás textos que hablan de personas.
2. `python -u revisar_escenas.py NOMBRE` pasa los paquetes a modelos gratuitos (Gemini, OpenRouter) y apunta los avisos en
   `resultados/`. Claves en el entorno: `GEMINI_API_KEY`, `OPENROUTER_API_KEY`. Se pueden lanzar varios a la vez.
3. `python ver.py 6 @resultados/paquete_000.json` muestra cada aviso con su escena. Decide tú, no el modelo:
   `python decidir.py si ID "trozo actual" "trozo nuevo" TIPO "motivo"` o `python decidir.py no ID "por qué"`.
   `python pendientes.py` dice qué avisos faltan por decidir.
4. `python correcciones.py` comprueba cada cambio (etiquetas, saltos de línea, bytes que caben) y escribe `correcciones.json`;
   `python poner_correcciones.py ../trabajo/textos.csv` lo mete en la hoja. Después, `APLICAR textos.bat`.

Comprobaciones sueltas: `barrido_fijo.py` (palabras repetidas, modismos de España), `terminos_dobles.py` (un nombre con
dos traducciones), `tu_usted.py` (un personaje que mezcla tú y usted en la misma escena).

## Programas incluidos

Son de sus autores. Se incluyen sin cambios, con su licencia al lado.

| Programa | Autor | Licencia | SHA-256 |
|---|---|---|---|
| [ParTool 1.3.4](https://github.com/Kaplas80/ParManager/releases/tag/v1.3.4) (ParManager) | Kaplas80 | MIT | `b798027a243229c04741e491abb1f92ae4cc7a379c0cba31b81446f9be4e5b3f` |
| [reARMP](https://github.com/Ret-HZ/reARMP) | Ret-HZ | GPL-2.0 | |

Si el antivirus avisa, comprueba la SHA-256 con `certutil -hashfile <archivo> SHA256` o descarga el programa de su autor.

## Avisos

- Mod no oficial, gratuito y sin fines de lucro. **Prohibido venderlo.**
- Hecho con IA y supervisado por una persona. No está afiliado a SEGA. Más detalles en [AVISO.txt](AVISO.txt).
- El código propio es MIT ([LICENSE](LICENSE)). Yakuza y sus textos e imágenes son de SEGA.

## English

Tools and a step-by-step guide (in Spanish) to edit the Spanish fan translation of *Yakuza 6: The Song of Life*, or to
translate it or another game in the series. ParTool and reARMP are included. You need your own copy of the game.
`revision/` holds the scene-by-scene review scripts used for v1.0.5 (whole conversations with speaker and gender).
`revision/genero_v106/` holds the v1.0.6 gender review (speaker of each line, voice files, neutral lines for
characters the game never sexes, stray line breaks) and the build that checks every changed cell.
