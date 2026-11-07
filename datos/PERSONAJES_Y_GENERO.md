# Yakuza 5 y 6: personajes, género y con quién hablan (LEER antes de traducir o revisar diálogos)

Creado el 05-11-2026 por pedido del usuario, tras un comentario en Steam: «si Kiryu habla con una mujer la trata de "él"
y la mujer trata a Kiryu de "ella"». Se va ampliando: cada personaje nuevo que aparezca en una revisión se apunta aquí.
Glosarios de cada juego: yakuza5/trabajo/lotes/glosario_vivo.md y yakuza6/trabajo/lotes/glosario_vivo.md (enlazan aquí).

## Por qué pasaba
- Se tradujo frase por frase, SIN saber quién habla ni a quién. El inglés no marca género («I'm sure», «Are you ready?»,
  «you're tired»), así que el traductor adivinaba y a veces ponía femenino a Kiryu, Akiyama, Shinada o Saejima.
- El textos.csv junta frases iguales («veces» > 1): una sola traducción para todas las escenas. Si en unas habla un
  hombre y en otras una mujer, hay que usar una forma NEUTRA («¿Todo listo?» en vez de «¿Estás lista?»).

## Cómo saber quién habla
- **Yakuza 5** (.msg de wdr.par): la versión INGLESA borró la marca; la JAPONESA (trabajo/extraido/wdr_ja) la conserva
  con los mismos registros: función (tipo 2, sub 7) valor **210 = protagonista** del capítulo, **255 = el otro**.
  Herramienta: yakuza5/herramientas/genero_lotes.py (pone [Prota]/[Otro] en el contexto).
- **Yakuza 6** (db sound_auth_subtitles_speech_list_*): columna 1 = id del personaje que habla. 1679 = Kiryu en las
  historias; en los cabarets Kiryu tiene otro id (p. ej. 2292). Mismo id = misma persona en la escena.

## Protagonistas (el jugador)
| Juego | Personaje | Género | Notas |
|---|---|---|---|
| Y5, Y6 | Kazuma Kiryu | H | Y5: alias «Suzuki», taxista. «Uncle Kaz» = **«viejo Kaz»** en el Y5 (nunca «Soberano Kaz»); **«tío Kaz»** en el Y6. Le dicen Kiryu-san/-han/-chan, aniki, Dragón de Dojima |
| Y5 | Taiga Saejima | H | |
| Y5 | Shun Akiyama | H | va mucho a cabarets: las anfitrionas le hablan a ÉL |
| Y5 | Tatsuo Shinada | H | «Ta-chan»; está en la ruina; cabarets de Nagoya (Shion-chan) |
| Y5 | Haruka Sawamura | M | protagonista de sus capítulos de idol: ahí [Prota] es MUJER |

## Yakuza 5: personajes COMPROBADOS CON FOTO (05-11-2026)
Fotos sacadas del propio juego (retratos de la ficha de personajes `pause_en.par/picture/jinbutsu` y de las anfitrionas
`picture/kyaba_pic`): carpeta **fotos_personajes/yakuza5/** (una por personaje + **0_HOJA_yakuza5.png** con todas).
El género se comprobó mirando la foto y la biografía del juego (correlation_person.bin), no de memoria.

| Personaje | Género | Foto | Notas |
|---|---|---|---|
| Kazuma Kiryu | H | kiryu.png, kiryu_t.png | protagonista; «viejo Kaz» (Uncle Kaz) |
| Taiga Saejima | H | saejima_g/k/l.png | protagonista |
| Shun Akiyama | H | akiyama.png | protagonista |
| Tatsuo Shinada | H | shinada.png | protagonista |
| Haruka Sawamura | M | haruka.png | protagonista de sus capítulos |
| Mayumi | M | mayumi.png | anfitriona principal de Olivier, cuida a Kiryu |
| Mirei Park | M | paku.png | **dueña/presidenta** de Dyna Chair |
| Misa Yamaura | M | yamaura.png | entrenadora vocal de Haruka (¡no es hombre!) |
| Hiroshi Horie | H | horie.png | de Dyna Chair; comparte cargo con Yamaura -> «Trabaja en Dyna Chair» |
| Mai Sanada, Azusa Osawa | M | mai.png, azusa.png | T-Set (idols) |
| Hana | M | hana.png (su escritorio) | secretaria de Sky Finance -> «Empleada» |
| Milky | M | milk.png | |
| Mama de New Serena | M | mama.png | |
| Christina | **H** | christina.png | «un famoso instructor de baile»: HOMBRE pese al nombre |
| Hinata, Honoka, Kaguya, Riku, Shion | M | anfitriona_*.png | anfitrionas de cabaret |
| Daigo Dojima, Goro Majima, Tadashi Madarame, Minoru Aoyama, Yu Morinaga, Masato Aizawa, Masaru Watase, Yahata, Makoto Date, Himura, Heihachiro Oshima, Shigeki Baba, Hiroshi Kugihara, Seiji Kosaka, Okudera, Taizo Kitakata, Yotaro Nakajima, Kan Ogita, Nakai, Naoki Katsuya, Kamon Kanai, Koichi Takasugi, Uno, Fumiya Ushijima, Fujita, Yuki Sawada, Kanji Manabe, Atsushi Sakai, el florista de Sai, el detective de Osaka, el hombre misterioso | H | (su nombre).png | |

Otros que salen en subhistorias (sin foto en el juego): MUJERES Yui, Asuka, Nanako, Airi Yuki, Yoko-san, Akari,
Strawberry Maya, Yukina, Wada-chan (taxista), Ayumi, Ririka, Mitsuyo Fukai, todas las anfitrionas y «mamas»;
HOMBRES Minamida, Leo-kun, Kubota, Nishina, Kurosawa.

## Reglas (de los errores reales encontrados)
1. Antes de poner un adjetivo o participio de persona (seguro/a, listo/a, cansado/a, preocupado/a, solo/a, hijo/a único/a,
   experto/a, sincero/a, equivocado/a...), mirar QUIÉN habla y A QUIÉN, con la escena delante.
2. Protagonista hombre (Kiryu, Saejima, Akiyama, Shinada): siempre masculino al hablar de sí y cuando le hablan.
   Fallos reales: «¿Eres hija única, Kiryu-san?», «No estoy segura» (Kiryu), «Me quedé embobada» (Kiryu),
   «estoy preocupada por ti» y «para ser sincera» (Akiyama), «soy una mala mentirosa», «no soy tan talentosa» (Shinada),
   «No soy experta» (Saejima), «¿Estás segura?» y «¿te sientes decepcionada?» dichos a Kiryu.
3. Anfitrionas e idols hablan de sí en femenino: «estaba equivocado» dicho por una anfitriona era error.
4. Frase repetida en varias escenas («veces» > 1) con personas de distinto género -> forma neutra.
5. No fiarse de los revisores automáticos: Gemini cambió «Quiero estar sola esta noche», que dice una mujer y estaba bien.
6. Comprobar también palabras rotas e inglés colado (el traductor mezcló idiomas: «invitearme», «haberdevelopido»,
   «asíucceeded», «Puedes(show yourself out)»): yakuza5/herramientas/ortografia.py e ingles_colado.py.
7. REGLA DEL USUARIO (06-11-2026): antes de traducir o tocar UNA frase, entender TODA la conversación (escena entera).

## Yakuza 5: trato TÚ / USTED (revisión por escenas del 06-11-2026)
Español latino. «ustedes» (plural) siempre vale. La traducción usa «tú» casi siempre (12.186 líneas con tú, 67 con usted);
el fallo real era que la MISMA persona cambiaba de usted a tú con el mismo oyente en la misma conversación.
Herramientas: yakuza5/trabajo/revision_contexto_0611/escenas.py (todas las escenas en orden con [Prota]/[Otro]) y mezcla.py
(busca los cambios de trato dentro de una conversación).

| Quién habla -> a quién | Trato | Ejemplos |
|---|---|---|
| Personal de servicio -> cliente (dependientes, camareros, barman, crupieres, recepción, Coliseo, taxistas en servicio, promotores, captadores, empleados de turismo/clubes) | **USTED** en todas sus frases | «¿Desea jugar?», «Vuelva pronto», «Su cambio será de...» |
| Personal -> Haruka (clienta, menor) | usted si así empieza la escena; si la tutea desde el principio, tú en toda la escena | barman: «¿Es menor de edad, verdad, señorita?» |
| Desconocidos educados («Excuse me, sir», «ma'am») | usted | estudiante que perdió el libro, Ideno el inventor, el padre del pitcher |
| Kiryu / Saejima -> desconocidos | tú (son bruscos), salvo que la escena empiece en usted | |
| Akiyama, Shinada -> mayores, presidentes, entrevistadores | el que más use la escena, sin mezclar | Shinada en la entrevista de trabajo: usted |
| Amigos, familia, yakuza entre sí, jefe -> subordinado, niños, anfitrionas con el cliente habitual | tú | |
| Nishida -> Kiryu | usted («señor») | |
| Suzuki (Kiryu) -> Yotaro Nakajima | usted (le debe respeto) | |
| Kyuma Moroboshi -> Shinada | usted; su hermana -> Shinada: usted; la hermana -> Kyuma: tú | |
| Akiyama <-> Strawberry Maya | tú (tras presentarse) | |
| Presidentes de Watami y Watamin-chi entre sí | tú | |
| Akiyama -> Ueyama (presidente de Kushikatsu Daruma) | tú | |
| Baba -> Kiryu, Masao -> Saejima, Yuya -> Kiryu | tú | |
| Organizador de Victory Road -> Kiryu: tú; -> Shinada: usted | | |
El trato solo cambia dentro de una escena si el inglés lo justifica (pasa a llamarle «son», «kid», se hacen amigos).

## Yakuza 5: más personajes y su género (revisión 06-11-2026)
| Personaje | Género | Notas |
|---|---|---|
| Kuwabara | H | presidente de Watamin-chi («Soy el presidente de Watamin-chi»): nunca «presidenta» |
| Sawamura (de Watami) | M | presidenta de Watami; comparte apellido con Haruka |
| Kyuma Moroboshi | H | 40 años, quiere ser pitcher; su hermana (M) lo regaña |
| Ideno | H | inventor (Sapporo) |
| Nishida | H | subordinado de Majima |
| Yuiko | M | lleva el club de Akiyama (subhistoria de anfitrionas) |
| Masao | H | chico del pueblo de Saejima |
| Ueyama | H | presidente de Kushikatsu Daruma |
| Yotaro Nakajima | H | ex piloto, mentor de Kiryu en Fukuoka |
| Kurashina, Seto, Mikasa | H | béisbol (Shinada) |
| Shion | M | anfitriona de Nagoya, madre estricta (M) |

## Yakuza 5: nombres FIJOS (que nunca cambien entre menú y diálogo)
- **Orfanato Morning Glory** (como en el Y6). Nunca «Campanilla», «Hogar de huérfanos» ni «gloria matutina».
- «Uncle Kaz» = «viejo Kaz».
- Objetos, técnicas y platos: en los diálogos (<Color:8>…<Color:Default>, <Color:9>…) se llaman EXACTAMENTE como en el menú
  (item.bin, tablas). Herramienta: revision_contexto_0611/terminos_color.py (en la v1.0.6 se igualaron 295 frases:
  «Conversor de gravedad» -> «Convertidor de gravedad», «Plumas y vástago» -> «Aleta y caña», «Cola espumosa» -> «Cola con gas»...).
- En INGLÉS en todo el juego: Devil Killers (la banda; nunca «asesinos del diablo»), Victory Road, Kamurocho Hills,
  Kubota Security.
- En ESPAÑOL en todo el juego (como la saga oficial, criterio v1.0.3): Empresas Ousaka, Palacio del Dragón, Pequeña Asia,
  Tienda M. Herramientas: revision_contexto_0611/nombres.py y espana.py.
- Español LATINO: nada de os/vosotros/-áis/vuestro, «¡Venga!» (-> «¡Vamos!»), «patata» (-> papa), «Vale» (-> «De acuerdo»).

## Yakuza 6: número de hablante -> personaje y género (lo mantiene claude1)
Añadido el 05-11-2026 por claude1 en la revisión de Steam. Tabla completa (356 números): yakuza6/trabajo/revision_steam_0511/hablantes_y6.json.
- Los números (P1234) son de las listas sound_auth_subtitles_speech_list_* (columna 1). **No hay número fijo por personaje**:
  Kiryu tiene más de 130 distintos (uno o varios por escena; 1679 solo en una). Mismo número = misma persona en esa escena.
- Para saber quién es un número: mirar cómo le llaman los demás en la escena («Kiryu-san», «Mama», «Hikaru-chan»).
- Escenas sin número (auth, chat en vivo, mensajes del móvil, menús): decidir por el contexto.

| Personaje | Género | Números de hablante |
|---|---|---|
| Kazuma Kiryu | H | P1098 P1103 P1112 P1113 P1114 P1115 P1116 P1130 P1134 P1158 P1162 P1168 P1169 P1185 P1191 P1194 P1200 P1207 P1212 P1215 P1227 P1277 P1618 P1657 P1660 P1680 P1681 P1684 P1685 P1686 P1759 P1777 P1780 P1840 P1994 P2031 P2035 P2036 P2060 P2061 P2062 P2115 P2116 P2117 P2210 P2222 P2228 P2235 P2281 P2282 P2283 P2284 P2285 P2286 P2288 P2289 P2290 P2291 P2292 P2293 P2294 P2295 P2296 P2297 P2298 P2299 P2300 P2301 P2302 P2307 P2308 P2309 P2310 P2311 P2312 P2319 P2355 P2451 P2455 P2466 P2471 P2476 P2481 P2494 P2503 P2521 P2532 P2537 P2557 P2559 P2560 P2562 P2567 P2596 P2611 P2636 P2643 P2646 P2779 P2783 P2786 P2787 P2788 P2792 P2813 P2821 P2836 P2842 P2854 P2865 P2875 P2886 P2893 P2898 P2899 P2900 P2903 P2904 P2908 P2919 P2920 P2921 P2926 P2930 P2931 P2961 P2962 P2966 P2971 P2976 P2981 P3112 P3284 |
| Mama | M | P1281 P1283 P1300 P1501 P2418 P2980 P3089 P3100 P3140 |
| Erina | M | P1577 P1579 P1583 P1584 P1585 P1586 P1587 |
| Kaneko | H | P3058 P3059 P3061 P3080 P3150 P3153 P3155 |
| Kiyomi | M | P1334 P1831 P1851 P1852 P1853 P1869 P1887 |
| Ando | H | P3805 P3806 P3809 P3811 P3813 P3814 |
| Amano | M | P3169 P3170 P3174 P3175 P3176 |
| Hatakeyama | H | P2978 P3043 P3044 P3079 P3082 |
| padre de Sakito | H | P2017 P2019 P2021 P2022 P2023 |
| Date | H | P1279 P1284 P1286 P1765 |
| Misa | M | P2512 P2514 P2515 P2519 |
| Nagumo | H | P1288 P1381 P1385 P1497 |
| Saki | M | P1569 P1570 P1603 P1605 |
| Yuta Usami | H | P1372 P1383 P1386 P1491 |
| Akiyama | H | P1662 P1671 P1687 |
| Haruka Sawamura | M | P1235 P1267 P1893 |
| Hikaru | M | P1573 P1589 P1591 |
| Isao | H | P3259 P3260 P3266 |
| Joe | H | P2316 P2354 P2645 |
| Riona | M | P1581 P1597 P1601 |
| Yuya | H | P1361 P1364 P1366 |
| Akiyoshi | H | P3149 P3205 |
| Fujita | H | P2454 P2465 |
| Joon-gi Han | H | P1176 P1226 |
| Kazuchika Okada | H | P2072 P2074 |
| Kiyo-chan | M | P1760 P1761 |
| Koharu | M | P3296 P3298 |
| Mie-san | M | P2522 P2548 |
| Miku | M | P3241 P3244 |
| Moritsuka | H | P2612 P2616 |
| Murota | H | P1841 P1974 |
| Naito | H | P2638 P2644 |
| Shizuko | M | P3237 P3238 |
| Sora | M | P1574 P1610 |
| anfitriona | M | P3135 P3141 |
| madre de Sakito | M | P2558 P2566 |
| novio extorsionador | H | P2376 P3029 |
| subordinado de Kiryu | H | P1362 P1363 |
| Akaishizawa | H | P2493 |
| Akira Ishigaki | H | P2010 |
| Endo-san | M | P1957 |
| Gen | H | P3060 |
| Gen-san | H | P3091 |
| Hamana | H | P2618 |
| Hiji | M | P2475 |
| Hikaru Shiota | M | P1593 |
| Hironaka | H | P3290 |
| Hiroshi Tsutsui | H | P3036 |
| Honjo | H | P2193 |
| Junta Takayama | H | P1950 |
| Kamaishi | M | P2005 |
| Kazuo | H | P3251 |
| Kotomi | M | P2467 |
| Kurosawa | H | P1499 |
| Lo | H | P1406 |
| Masao | H | P2322 |
| Minato | M | P3064 |
| Munan Suzuki | H | P2549 |
| Muranaka | H | P3248 |
| Norikazu Nakahata | H | P2586 |
| Patriarca Masuzoe | H | P1301 |
| Reiko | M | P3340 |
| Sachiko | M | P3113 |
| Saigo | H | P3179 |
| Sakito | H | P2079 |
| Satoshi | H | P3255 |
| Satsuki | H | P2651 |
| Tagashira | H | P1550 |
| Taichi | H | P2416 |
| Takao Kawamura | H | P2393 |
| Tanahashi | H | P2359 |
| Toru Yano | H | P2068 |
| Tsunashima | H | P3257 |
| Tsutsui-kun | H | P3038 |
| Yasuo Sodachi | H | P2595 |
| abuelo | H | P2440 |
| actor, Principe del Kabedon | H | P1951 |
| barman de Onomichi | H | P3147 |
| chico del dron | H | P3326 |
| dueña de bar | M | P1292 |
| fan de Haruka | H | P2433 |
| hija de Hatakeyama | M | P3254 |
| hombre | H | P2421 |
| madre de Shizuko | M | P3161 |
| matón | H | P2479 |
| mujer acosada | M | P2478 |
| niña | M | P2448 |
| niña fan de Haruka | M | P2417 |
| niña, posiblemente Ayaka | M | P2450 |
| pescador sin nombre | H | P3268 |
| vendedor de Hiji | H | P2470 |
Ojo con nombres compartidos: «Mama» son varias dueñas de snack (todas M); «Hatakeyama» es el padre (H) y también su hija
(M, P3254, el novio la llama «Hatakeyama»); Hiji es una IA con voz de mujer (M); Tsunashima (P3257) es el viejo dueño del gimnasio (H).

### Reglas aprendidas en el Y6 (05-11-2026)
1. **Concordancia con «persona»**: «eres la primera persona que ha sido honesta», «eres una persona muy guapa» están BIEN
   aunque se lo digan a Kiryu: el adjetivo va con «persona». No es error.
2. **«¿Seguro que...?»** es locución fija: vale para hombre y mujer. «¿Estás seguro/a?» sí cambia.
3. **Una sola traducción para todas las escenas**: el textos.csv junta frases inglesas iguales. Además del género, puede
   romper el SENTIDO: «Yeah, I am.» era «Sí, estoy solo» (contesta a «¿estás solo?») y también contestaba a «¿estás seguro?».
   Con «veces» > 2, mirar todas las escenas (cruce_genero.py las saca) y buscar una forma que valga para todas.
4. **«veces» = 2** suele ser la misma escena dos veces (lista de habla + tabla de subtítulos), no dos personas distintas.
5. **Chat en vivo**: lo que se teclea («input_character») sale de trabajo/faltan_c2/chat_vivo.py, que corta a media frase
   («TIEMPO A», «DE»); claude2 lo arregla a mano después con correcciones_csv.py (CHAT). chat_vivo.py ya quita las
   etiquetas (antes salía «FONT KIND» de «<font_kind=...>»).
6. **Revisar SIEMPRE lo publicado, no una hoja vieja**: el textos.csv del 05-11 venía de una caché del 01-11 (la
   herramienta reutilizaba trabajo/es aunque «archivos» cambiara). 19 «errores» del chat ya estaban arreglados en la
   v1.0.3, y armar con esa hoja habría devuelto 19 diálogos al inglés. Arreglado en la herramienta v1.0.4 (huella MD5
   de cada caché). Antes de armar: comparar_tablas.py contra la versión publicada (solo deben cambiar las correcciones).

### Reglas aprendidas en el Y6 (06-11-2026, revisión por escenas para la v1.0.5)
7. **Leer la escena ENTERA** (regla del usuario): cinemáticas (auth cinema_telop), listas de habla y charlas de talk.par
   en orden y con quién habla, más correos, misiones, redes y chat como «textos». Herramientas en
   yakuza6/trabajo/revision_contexto_0611/: armar_escenas.py + armar_textos.py (94 paquetes) y revisar_escenas.py (Gemini).
8. **Un nombre, una traducción** (como en el Y5): si la tabla (mapa, objeto, habilidad, rival) dice «Pequeña Asia», las
   frases que lo citan también. Fallos reales: «Little Asia» seguía en inglés en 64 diálogos; «Departamentos Navy» frente a
   «Apartamentos Navy» del mapa; objetivos «Completa Fuji Soba» con la tienda «Soba Fuji»; «Don de gentes Nv. 1» frente a
   la habilidad «Habilidades sociales Nv. 1». Herramienta: terminos_dobles.py (93 frases igualadas).
   **Little Asia = «Pequeña Asia»** (barrio de Kamurocho, no un local), decidido por el usuario el 06-11-2026 en TODO el
   juego: mapa, diálogos, avisos de misión y los 2 rótulos de misión (rehechos con la letra de pincel).
9. **Español neutro, sin España**: «Y un cuerno» (España) quedó en una cinemática. barrido_fijo.py busca vosotros y
   modismos de España; «más vale» SÍ es neutro (no es el «vale» de España). También palabras repetidas («poco poco»).
10. **Localizar solo cuando haga falta** (regla del usuario): fiel al original; si una ironía, chiste o frase hecha no se
    entiende en español, se busca el equivalente con la misma intención. Ej.: «Like hell you won't» (contesta a «no
    tardaré»): «¡Sí, cómo no! Seguro que no tardas.».
11. **Cada error y cada arreglo se anotan** aquí y en el buzón, con la regla que lo evita en otras traducciones.
12. **Trato TÚ / USTED del Y6, decidido con la escena entera (06-11-2026)**. Que no se vuelva a cambiar:
    - Kiryu tutea a casi todos: Yuta, Nagumo, Someya, Joon-gi Han, el estafador Ishigaki. Usted solo con desconocidos a los
      que pregunta algo («Disculpe... ¿Sabe dónde...?») y con Kurusu («Presidente Kurusu, ¿por qué sigue empeñado...?»).
    - A Kiryu le tratan de USTED: Takeru Kurusu (toda la escena), Someya («Cuarto Presidente»), Joon-gi Han, Date en la
      escena del hotel, los niños que le llaman «señor», los dependientes y el personal de SEGA (también cuando se
      enfadan: «¡Y no vuelva nunca!»). Le TUTEAN: Yuta, Nagumo, la gente de Hirose, Tsunashima, la entrenadora del gimnasio.
    - Cambios con motivo que SE DEJAN: Joon-gi Han pasa de usted a tú con Yuta cuando cambia de «Usami-san» a «Yuta-kun»;
      Torafuru trata de usted a Kiryu como desconocido y de tú después de registrarlo en Troublr (igual que en sus correos);
      un desconocido que pide ayuda de usted y tutea al enfadarse.
    - Línea compartida (x4, x10...) por hablantes sin género conocido: forma neutra («No lo tengo tan claro», «por mi
      cuenta»). Si la dicen un rival a Kiryu y un equipo a otro, forma que valga para los dos («¡Con todo!»).
13. **Formato de sound_auth que NO es errata**: una coma sola en su renglón y renglones partidos con un espacio delante
    («I bet\n he's\nstill») vienen igual en el inglés. Los paquetes juntan los renglones del inglés y los revisores lo
    marcaban como error: auto_rechazos.py lo comprueba contra el CSV.
14. **Nunca censurar**: «bitches» dicho a hombres = «perras» (misma intención); «hacer sombra» = shadowboxing;
    «preparatoria» es el término del doblaje latino (no «instituto», que es de España).

### Herramientas del Y6 (yakuza6/trabajo/revision_steam_0511/)
- recortar_lotes.py: parte los lotes en trozos con unas líneas de escena, para revisar a mano o con ayudantes.
- juntar_correcciones.py: junta propuestas y comprueba etiquetas, saltos, bytes_max y que solo cambie el género.
- cruce_genero.py: con hablantes_y6.json, busca «estoy segura» dicho por un hombre, «¿estás lista?» a un hombre, etc.
- armar_correcciones.py: escribe correcciones.json con las decididas a mano y vuelve a comprobarlo todo.
- poner_correcciones.py: las mete en un textos.csv (se niega si la frase de partida no coincide).
- comparar_tablas.py: compara celda por celda dos db_e y avisa de todo lo que no sea una corrección.
