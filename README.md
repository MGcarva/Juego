# TeComunico – Tablero de comunicación (CAA) para probar en casa

Paquete para probar durante dos semanas un sistema de comunicación con dibujos
con un niño de 6 años, autista y no verbal. Funciona **sin internet**, y
**todo queda guardado en el dispositivo**: no hay trackers ni envío de datos.

## Qué trae

| Archivo | Para qué sirve |
|---|---|
| `index.html` | Tablero, página "Quiero hacer", agenda visual, 8 juegos (emociones, figuras, ¿qué sigue?, letras, sumas y restas, rompecabezas, colorear y Melipilla), recordatorios de agua y comida, registro y resumen. Es un solo archivo. |
| `material-imprimible.pdf` | 14 hojas tamaño carta: tablero de 8, tablero completo, "Quiero hacer", tarjetas recortables, agenda, juego de sombras, hoja de registro y guía para la familia y el colegio. |
| `assets/pictogramas/` | Aquí van los pictogramas ARASAAC (u otros) para reemplazar los emoji. |
| `assets/fotos/` | Fotos propias (opcional). |
| `imagenes/` | Imágenes para los rompecabezas y su lista `lista.js` (ver "Agregar imágenes a los rompecabezas"). |
| `imagenes/colorear/` | Dibujos para colorear (líneas negras sobre blanco), también listados en `imagenes/lista.js`. |

### Agregar imágenes a los rompecabezas

1. Copia la imagen (`.png`, `.jpg` o `.webp`) a la carpeta `imagenes/`. Usa un nombre sin espacios ni tildes, por ejemplo `mi-perro.jpg`.
2. Abre `imagenes/lista.js` con el Bloc de notas y agrega una línea dentro de los corchetes:
   ```js
   { archivo: 'mi-perro.jpg', nombre: 'mi perro', piezas: 12 },
   ```
   - `nombre` es lo que dice la voz al terminar.
   - `piezas` puede ser 2, 4, 6, 8, 9 o 12 (si no lo pones, son 12).
3. Guarda y recarga la página. Para quitar una imagen, borra su línea.

Si un nombre no coincide con el archivo, el juego avisa cuál falta en vez de quedarse en blanco.

### Agregar dibujos para colorear

1. El dibujo tiene que ser de **líneas negras sobre fondo blanco**, con las zonas bien cerradas: si una línea tiene un hueco, el color se "escapa" a la zona del lado.
2. Copia el archivo a `imagenes/colorear/` y agrega una línea en `imagenes/lista.js`, dentro de `IMAGENES_COLOREAR`:
   ```js
   { archivo: 'mi-dibujo.png', nombre: 'mi dibujo' },
   ```
3. Para limpiar una imagen (dejarla en blanco y negro puro, sin manchitas y con un marco que cierra las zonas del borde):
   `python herramientas/preparar_colorear.py lineas "mi dibujo.png" imagenes/colorear/mi-dibujo.png`
   (usa `color` en vez de `lineas` si la imagen es a color).
4. Lo más simple es mandarle las imágenes a Claude: las limpia (sin grises ni manchitas, con un marco que cierra las zonas del borde) y las agrega. Las imágenes a color también se pueden convertir en dibujo para colorear, aunque quedan con menos detalle.

Al copiar el paquete a otra tablet, copia también la carpeta `imagenes/` junto a `index.html`.

Las imágenes de esta carpeta (logos del Gobierno de Chile, afiches de CONAF, señales de la profe
Topacio, letrero de Prohibido, Cars y Rayo McQueen de Disney/Pixar, Tractor Azul) son de sus dueños. Están aquí para uso personal en casa, así que no conviene publicarlas ni compartir el paquete con ellas.

---

## 1. Cómo abrirlo

**Desde internet (lo más fácil, sirve también en iPad):** abre
**https://mgcarva.github.io/Juego/** en Chrome o Safari. Después, desde el menú del navegador, elige
"Agregar a la pantalla principal" para que quede como una app.
- La página se publica gratis con GitHub Pages, desde el repositorio `MGcarva/Juego`.
- El registro, las fotos y los ajustes **siguen guardándose solo en ese dispositivo**. La página no envía datos a ningún servidor.
- Cada tablet o navegador tiene su propio registro. Usa siempre el mismo dispositivo, o pasa los datos con un respaldo.
- Para actualizar la página, sube los archivos nuevos al repositorio. En uno o dos minutos se ve el cambio.

**Computador:** haz doble clic en `index.html` y se abre en Chrome, Edge o Firefox.

**Tablet o celular Android (recomendado):**
1. Copia la carpeta `teComunico` completa a la tablet, por ejemplo a `Descargas`.
2. Abre **Chrome** y escribe en la barra de direcciones
   `file:///sdcard/Download/teComunico/index.html`.
   Si Chrome pide permiso para leer archivos, acéptalo.
3. Menú ⋮ → **Agregar a la pantalla principal**, para abrirlo como una app.
4. Si no carga desde `file://`, abre `index.html` desde la app *Archivos* y elige Chrome.

**iPad o iPhone:** Safari no abre bien archivos HTML guardados en el equipo. Hay dos opciones:
- Usa una app con navegador propio que abra archivos locales (por ejemplo *Documents* de Readdle).
- O publica la carpeta en un hosting estático privado. La página no envía datos a ningún lado,
  así que el registro sigue quedando solo en el iPad.

**Voz:** usa la voz en español del dispositivo. Si no suena, instala una voz en
español en *Ajustes → Accesibilidad → Texto a voz* (Android) y elígela en
*Modo adulto → Ajustes*. Busca primero una voz es-CL, luego español latino y luego es-ES.

> Consejo: activa el modo "fijar pantalla" de Android para que el niño no salga de la app,
> y sube el volumen antes de empezar.

---

## 2. Cómo se usa (niño)

- **Tablero:** al tocar un dibujo, la tablet dice la palabra y el dibujo se suma a la
  **barra de frase** de arriba. Al tocar la barra se dice la frase completa
  ("quiero comer"). Con ⌫ se borra el último dibujo y con 🧽 se limpia la frase.
- **Los 8 primeros botones:** quiero · más · terminado · ayuda · comer · tomar · saltar · abrazo fuerte.
- **Posiciones fijas:** cada dibujo vive siempre en la misma casilla. Si se agregan
  más botones, aparecen **abajo**, y los que ya conoce no se mueven.
- **Emociones en el tablero:** contento, enojado, triste, asustado y cansado, además de "me duele".
- **⭐ Quiero hacer:** una segunda página con 24 cosas que podría querer y hoy no logra pedir:
  - actividades: ver tele, tablet, leer cuento, bailar, ir al súper, ir a la plaza, pasear en auto, ir a la casa
  - movimiento y presión: girar, cojines encima, pelota, bicicleta, pintar, piscina, cosquillas, estar tranquilo
  - comida: agua, leche, galleta, fruta, pan, helado
  - personas: mamá, papá

  **Un solo toque dice la frase completa** ("quiero ver tele"). Si antes tocó "quiero" en el
  tablero principal, dice solo "ver tele" para no repetir. La barra de frase se mantiene al
  cambiar de página. En la tablet se ven las 24 tarjetas de una vez (6 columnas). En el
  celular hay que desplazar la pantalla.
- **🎲 Juegos:** al tocar la pestaña aparece un menú con 6 juegos. El botón **◀ Juegos**
  vuelve al menú. Reglas iguales para todos:
  - No hay sonido de error ni mensaje negativo. Si se equivoca, la pieza vuelve o la opción se apaga, y puede intentar de nuevo.
  - Al acertar, la voz dice la palabra. Al terminar, dice "¡Muy bien!".
  - Lo que se arrastra también se puede hacer tocando la pieza y después su lugar.
  - Cada juego recuerda el nivel que elegiste.

  Los juegos:
  - **Figuras:** igual que el de emociones, pero con figuras de colores (círculo, cuadrado,
    triángulo, estrella, corazón y rombo) y sus sombras. Niveles de 2, 3, 4 o 6 figuras.
  - **¿Qué sigue?:** una fila de figuras que se repite, con un "?" al final. Él toca cuál sigue
    entre 3 opciones. Hay tres niveles:
    - Fácil: ⭐🔷⭐🔷…
    - Medio: ⭐⭐🔷 o ⭐🔷🔷
    - Difícil: ⭐🔷❤️
  - **Letras:** el abecedario completo, con Ñ y las vocales en amarillo.
    - Cada letra que toca aparece arriba y la voz dice su nombre ("eme", "a").
    - **🔊 Leer** lee en voz alta lo que escribió.
    - Se pueden escribir hasta **100 letras** (los espacios cuentan). Con un texto largo la letra se achica para que el teclado siga a la vista.
    - **Idiomas:** arriba hay botones Español, English, Português y Русский. Él escribe en español y, al tocar 🔊 Leer, la voz lo dice traducido al idioma elegido (CASA → "house" en inglés, "дом" en ruso). La traducción también aparece en pantalla. Cada letra que toca se dice con su nombre en ese idioma (B = "bee" en inglés).
    - La traducción funciona sin internet, con un diccionario incluido de unas 320 palabras y frases para niños: comida, animales, colores, números, familia, cuerpo, juguetes, lugares y lo que está en el tablero. Se traduce palabra por palabra o por frases conocidas ("tengo hambre" → "I'm hungry"), así que en frases largas el orden puede quedar raro (PERRO AZUL → "dog blue").
    - Si una palabra no está en el diccionario, se dice tal cual y abajo aparece "Sin traducción: …". Puedes agregarla en Modo adulto → Ajustes → Juegos → Traducciones propias, una por línea: `zapallo = pumpkin | abóbora | тыква`.
    - En ruso hay un botón extra para cambiar al teclado cirílico (АБВ) y escribir directamente en ruso.
    - Si el dispositivo no tiene voz en ese idioma, aparece un aviso: se instala en los ajustes de texto a voz del dispositivo. En el registro queda, por ejemplo, `[EN] CASA → house`.
    - También hay botones para espacio, borrar una letra, borrar todo y cambiar a minúsculas.
    - **Palabras para copiar:** abajo hay palabras con dibujo (MAMÁ, SOL, CASA…). Al tocar una,
      queda arriba como modelo. Si la copia bien y toca Leer, la voz la dice con su tilde y "¡Muy bien!".
    - Cambia las palabras en *Modo adulto → Ajustes → Juegos*. Pon su nombre y lo que más le gusta.
  - **Sumas y restas:** solo con números grandes (por ejemplo 3 + 2 = ?) y 3 resultados para elegir.
    - Al tocar la cuenta, la voz la lee.
    - Niveles: sumas hasta 5, sumas hasta 10, restas hasta 5, restas hasta 10, y sumas y restas mezcladas.
    - El resultado y las opciones nunca pasan del máximo del nivel.
  - **Colorear:** se elige un dibujo tocando su miniatura, después un color, y se toca una parte del dibujo: se pinta toda la zona encerrada por líneas (no hace falta pintar con precisión). Las líneas negras nunca se pintan.
    - Al elegir un color, la voz dice su nombre ("azul"), y al pintar suena un tono suave.
    - Hay **24 colores**: rojo, burdeo, rosado, fucsia, naranjo, damasco, amarillo, crema, verde claro, verde, verde oscuro, turquesa, celeste, azul, azul marino, lila, morado, piel, café claro, café, café oscuro, gris claro, gris y negro. En el celular se ven en 2 filas que se deslizan de lado.
    - 🧽 pinta de blanco (borrar una zona). **↶ Deshacer** quita lo último (hasta 6 veces). **🗑 En blanco** deja el dibujo como nuevo.
    - **✔ Terminé** suena la melodía de felicitación, la voz dice "¡Qué lindo!" y queda en el registro. **💾 Guardar** descarga el dibujo pintado como imagen.
    - Si cambia de dibujo y vuelve, lo pintado sigue ahí mientras la página esté abierta. Al cerrarla se pierde (guárdalo antes con 💾).
    - Dibujos (11): tractor en el campo, tractor con fardos, Rayo McQueen, amigos de Cars, animales en la jungla, aviones y nubes, iglesia y calle, y pasados a blanco y negro desde los rompecabezas: Cars, señales de tránsito, tractor azul y Ministerio de Salud.
    - Funciona desde internet (https://mgcarva.github.io/Juego/). Si se abre `index.html` como archivo, el navegador no deja pintar y el juego lo avisa.
  - **🏙️ Melipilla:** una ciudad de bloques (vista desde arriba en diagonal, la cámara no gira) para pasear y conversar con personas.
    - **Para caminar:** tocar el suelo, un edificio o una persona (camina solo hasta ahí); mantener apretada una flecha ↖ ↗ ↙ ↘; o tocar un lugar en la barra de abajo (Casa, Plaza, Súper, Pan, Helados, Feria, Parque, Colegio, Hospital, Bomberos, Catedral). La voz dice "Vamos a la plaza de armas".
    - **Conversar:** al llegar donde una persona, ella saluda en voz alta y aparecen respuestas con dibujo, como en el tablero. Al tocar una, la voz la dice ("pan", "me duele", "contento") y la persona contesta. 🔊 repite lo que dijo la persona y 👋 chao cierra la conversación.
    - **Personas:** mamá (en la casa), cajera del supermercado, panadero, heladera, feriante, enfermera del hospital, profesora del colegio, bombero, un niño en el parque, una señora en la plaza, Don Pedro en la catedral y el guardia de la municipalidad. También hay un perro que pasea por la plaza (al tocarlo dice "guau guau").
    - **Encargos:** mamá pide algo ("¿Me traes pan?"). Si él responde 👍 sí, arriba aparece ⭐ el encargo y una estrella sobre quien lo vende. Lo recibe en la tienda (va a la 🎒 mochila) y al volver donde mamá y tocar "toma", suena la melodía de felicitación. Los encargos van rotando: pan, leche, manzana, helado, agua.
    - Practica pedir cosas, decir cómo se siente (profesora), avisar dolor (enfermera) y avisar hambre o sed (mamá).
    - **El mapa es una versión simplificada del centro**, no un plano real: los lugares existen en Melipilla (Plaza de Armas, Catedral San José, Iglesia San Agustín, Hospital San José, Teatro Serrano, Bomberos, calles Serrano, Ortúzar y Vicuña Mackenna, entre otras), pero están ordenados en cuadras parejas para que sea fácil de recorrer. Si quieres que se parezca más a su barrio o agregar lugares que él conoce, dile a Claude qué hay y dónde.
    - En el registro, cada respuesta queda como "juego melipilla: Panadero – pan" y cada encargo cumplido como completado.
  - **Rompecabezas:** se elige una imagen tocando su miniatura. Las imágenes vienen de tres lugares:
    1. **Carpeta `imagenes/`** (aparecen primero), cada una de **12 piezas**:
       - Forestín
       - Señales de tránsito
       - Ministerio de Salud
       - Cars
       - Rayo McQueen
       - Prohibido botar basura
       - Tractor azul
       - Tractor con carro
       - Forestín en el bosque
       - Tractor azul con animales
       - Chile se prepara (incendios)
       - Señales de tránsito con semáforo
       - El abecedario

       El tablero respeta la forma de la imagen sin recortarla: las verticales quedan en 4 filas × 3 columnas y las horizontales o cuadradas en 3 × 4.
    2. **Dibujos de emoji:** perro, gato, león, auto, tren, manzana, mariposa, cohete, pez, casa.
    3. **Fotos subidas a los símbolos** (por ejemplo, la de mamá).
    - Para los dibujos y las fotos se elige el nivel: 2, 4, 6, 8, 9 o 12 piezas. Las de la carpeta traen su número fijo, que se cambia en `imagenes/lista.js`.
    - El tablero muestra la imagen muy suave de fondo como pista. Se puede apagar con **💡**.
    - **Sonidos:** suenan solo en el rompecabezas y siempre a volumen bajo, porque es él quien mueve la pieza:
      - un tono corto al tomar una pieza (arrastrándola o tocándola),
      - un "clic" de dos notas al dejarla en su lugar,
      - una melodía corta de felicitación al terminar, seguida de la voz ("¡Muy bien! tractor azul").

      Si se equivoca, no suena nada. Se apagan en *Modo adulto → Ajustes → Juegos*; si lo notas incómodo con los sonidos, apágalos.
    - En la tablet todo cabe en la pantalla sin desplazar. En un celular, los de 8 o más piezas obligan a bajar un poco la pantalla para que las piezas no queden menores a 64 px. Arrastrar una pieza nunca mueve la página.
- **Juego de emociones (cada cara con su sombra):** arriba hay sombras de caras y abajo las caras de colores.
  - Él arrastra cada cara a su sombra. También puede tocar la cara y luego la sombra.
  - Al acertar, la cara queda puesta y la voz dice la emoción.
  - Al equivocarse, la cara vuelve a su lugar, sin sonido ni mensaje negativo.
  - Niveles de 2, 3, 4 o 6 caras: contento, triste, enojado, asustado, sorprendido y cansado.
  - Como todas las caras tienen el mismo contorno redondo, la "sombra" es la cara oscura con
    los rasgos en gris (cejas, ojos, boca). Así lo que se compara es la expresión, que es
    justamente lo que se quiere enseñar.
  - Conviene empezar con 2 caras (contento y triste) y subir cuando las reconozca sin ayuda.
- **Agenda:** muestra PRIMERO y DESPUÉS en grande y, abajo, todo el día. Cada tarjeta
  tiene su botón "✓ Terminado". La rutina incluye una **pausa de movimiento**.
- No hay animaciones ni sonidos sorpresivos. Solo suena cuando él toca algo (la voz y, en el rompecabezas, los sonidos suaves que se pueden apagar).

## 3. Registro para el adulto (sin interrumpir)

Cada toque queda guardado con **fecha, hora, símbolo, contexto y tipo**:

- **Espontáneo:** es lo que se guarda por defecto.
- **Con ayuda:** toca el botón **🤝 Con ayuda** de la barra de abajo.
  - Si él tocó algo en los últimos 30 segundos, ese toque queda "con ayuda". Aparece un botón *Deshacer*.
  - Si no hubo toque reciente, el **próximo** toque queda "con ayuda".
- **Contexto:** se elige abajo (Casa, Comida, Colegio, Terapia, etc.) y se aplica a los toques siguientes.
- **Registro manual:** en *Modo adulto → Registro*, para cuando usó el tablero de papel
  o pidió algo sin la tablet. Basta un toque por cada vez.

Entender "con ayuda": le mostraste el dibujo, se lo apuntaste, le guiaste la mano o
lo modelaste justo antes.

## 4. Modo adulto

Mantén presionado **🔒 Adulto** por 2 segundos. Con un toque corto no entra, para que
el niño no llegue ahí por accidente. Con teclado, Enter pide una confirmación.

| Panel | Qué puedes hacer |
|---|---|
| 📊 Registro y resumen | Ver los indicadores, la comparación **semana 1 vs semana 2**, el gráfico por día, los más usados, las tablas por semana y por contexto. Exportar CSV, copiar o compartir el resumen. Borrar registros erróneos. |
| 🧩 Símbolos | Elegir la página (Tablero principal o Quiero hacer). Mover símbolos (toca uno y luego la casilla de destino), elegir cuántos botones se ven (4 a 24) o pasar a modo completo, agregar, ocultar y eliminar símbolos, cambiar la palabra o la frase de un toque, pasar un símbolo a la otra página, subir fotos o pictogramas. |
| 📅 Agenda | Armar la agenda de hoy (agregar, ordenar, quitar), guardarla como rutina diaria y crear tarjetas nuevas con foto. |
| ⏰ Recordatorios | Agua y comida, cada X minutos o a horas fijas, con horario. Aviso visual a pantalla completa. La voz es opcional y viene apagada. |
| ⚙️ Ajustes y respaldo | Voz y velocidad, columnas (del tablero principal y de "Quiero hacer"), palabras para copiar del juego de letras, contextos, imprimir material con tus fotos, exportar e importar un respaldo. |

**Si ya venías usando el tablero:** al abrir esta versión, los símbolos nuevos (asustado,
cansado y las 24 tarjetas de "Quiero hacer") se suman solos. **Los que el niño ya conoce
no cambian de lugar**, y el registro, las fotos y los ajustes se mantienen.

**Recordatorios:** solo funcionan con la página abierta y la pantalla encendida
(intenta mantenerla encendida). Al aparecer el aviso, registra "Listo", "En 10 minutos"
o "No quiso". Esto se ve en el resumen.

## 5. Cómo cambiar símbolos por pictogramas ARASAAC o fotos

Los dibujos actuales son **provisorios**: emoji, 4 dibujos propios
(`svg:saltar`, `svg:columpio`, `svg:abrazo`, `svg:terminado`) y las 6 caras del juego
(`svg:cara_contento`, `svg:cara_triste`, `svg:cara_enojado`, `svg:cara_asustado`,
`svg:cara_sorprendido`, `svg:cara_cansado`). Si quieres que el tablero use las mismas caras
que el juego, escribe por ejemplo `svg:cara_contento` en el campo emoji. Hay tres formas de
reemplazarlos. Si hay más de una, gana la primera de esta lista:

1. **Subir una imagen en la tablet:** *Modo adulto → Símbolos* → abre el símbolo →
   **📷 Subir foto o pictograma**. Se guarda en el navegador (IndexedDB),
   achicada a 512 px. Los PNG mantienen el fondo transparente.
2. **Escribir una ruta:** en el mismo panel, campo *ruta*, por ejemplo `assets/fotos/vaso-azul.jpg`.
3. **Automático:** guarda `assets/pictogramas/<id>.png`. El tablero lo usa sin configurar nada.
   La lista de ids está en `assets/pictogramas/LEEME.txt` (por ejemplo `comer.png`, `me_duele.png`,
   `ag_pausa_mov.png`).

Para descargar pictogramas ARASAAC, entra a https://arasaac.org, busca la palabra y
descarga el PNG. Luego súbelo o guárdalo con el nombre del id.

Las fotos reales (su vaso, su columpio) suelen funcionar mejor al principio con
niños pequeños. Pregúntale a la fonoaudióloga.

### Atribución obligatoria si usas pictogramas ARASAAC

> Los símbolos pictográficos utilizados son propiedad del Gobierno de Aragón y han sido
> creados por Sergio Palao para ARASAAC (https://arasaac.org), que los distribuye bajo
> Licencia Creative Commons BY-NC-SA.

Esto significa:
- Debes citar al autor y la fuente.
- **No se pueden usar con fines comerciales.**
- Si compartes material hecho con ellos, debe ir con la misma licencia.

El PDF ya incluye esta nota al pie. Si imprimes desde la app con tus pictogramas,
la nota sale igual.

## 6. Material imprimible

`material-imprimible.pdf` (carta, vertical). **Al imprimir, elige "Tamaño real" o
"100 %"**, no "Ajustar a la página".

1. Tablero de 8 símbolos, con tira "YO DIGO" para armar frases con velcro.
2. Tablero completo, con las mismas posiciones que la tablet en 4 columnas.
3. Tablero "Quiero hacer…", con las mismas posiciones que la tablet en 6 columnas.
4. Tarjetas recortables (6 hojas, incluidas las de "Quiero hacer"). Recorta por la línea punteada, plastifica y pega velcro suave atrás.
5. Agenda primero / después, con caja TERMINADO y tira chica para el colegio.
6. Agenda "mi día": 8 espacios en dos tiras.
7. **Juego de sombras en papel:** arriba, una base con 6 sombras (con velcro áspero); abajo, 6 caras para recortar (con velcro suave).
8. Hoja de registro semanal en papel (E = espontáneo, A = con ayuda).
9. Guía de 1 página para la familia y el colegio.

Si cambias símbolos o subes fotos, en *Ajustes → 🖨️ Ver e imprimir material*
puedes regenerar todo con tus imágenes y elegir "Guardar como PDF".

> En el PDF entregado, los emoji salen con el estilo de Windows. En la tablet se ven
> con el estilo de Android o iOS, así que pueden verse algo distintos. Al cambiar por
> pictogramas ARASAAC o fotos, papel y pantalla quedan iguales.

## 7. Exportar datos para la fonoaudióloga y la terapeuta ocupacional

En *Modo adulto → Registro y resumen*:

- **⬇️ Descargar CSV:** un archivo con columnas
  `fecha;hora;dia;simbolo_id;simbolo;tipo;contexto;origen;nota`.
  Usa punto y coma y codificación UTF-8 con BOM, así Excel en español lo abre directo en columnas.
  - `origen` puede ser: `tablero` (toque), `adulto` (registro manual), `frase` (dijo una frase de 2 o más dibujos), `agenda`, `recordatorio` o `juego`.
  - En los juegos, cada intento queda con `nota` = `correcto` o `error: …`.
  - El `simbolo_id` dice el juego, con estos formatos:
    - Emociones: `emo_contento`, y `juego_emociones` al terminar.
    - Los demás: `figuras:estrella`, `patrones:AAB`, `numeros:3 + 2`, `letras:MAMÁ` o `rompecabezas:perro`.
    - `…:fin` cuando terminó el juego. En Letras, `letras:fin` es cada vez que tocó Leer, y la `nota` es lo que escribió.
- En el resumen hay una tabla **"Juegos"** con intentos, correctos, % de aciertos y juegos completados.
  - Debajo aparece **lo que escribió y leyó** en el juego de letras.
  - También está la tabla de aciertos por emoción. Si el % sube con los días, está reconociendo mejor las emociones.
  - Los juegos no cuentan en el % espontáneo de comunicación: van aparte.
- **📋 Copiar resumen en texto:** un resumen listo para pegar en un correo o WhatsApp.
  Incluye totales, % espontáneo, los más usados, el resumen por semana, semana 1 vs 2,
  las necesidades pedidas espontáneamente, los recordatorios y los contextos.
  Si la copia automática falla, el texto queda visible abajo para copiarlo a mano.
- **📤 Compartir:** aparece solo si el dispositivo lo permite (Android) y envía el texto a otra app.
- **💾 Respaldo (.json)**, en *Ajustes*: guarda configuración, registro y fotos.
  **Hazlo una vez por semana**, porque si se borran los datos del navegador, se pierde todo.

## 8. ¿Cómo saber en dos semanas si le sirve?

El primer uso registrado marca el día 1. En *Registro y resumen*, la tabla
**"¿Está funcionando? Semana 1 vs semana 2"** compara estos indicadores:

- usos por día
- **% de usos espontáneos** (el más importante)
- símbolos distintos usados por su cuenta
- frases de 2 o más símbolos
- pedidos espontáneos de comer, tomar, baño o "me duele"
- días con uso

Buenas señales: sube el % espontáneo, usa más símbolos solo, aparecen frases, o pide
agua o comida sin recordatorio. Si no hay cambios, no significa que no sirva: puede
necesitar más modelado o ajustar los símbolos. Revisa los datos con la fonoaudióloga.

Para que los datos sirvan:
- Usa el tablero **todos los días**, en momentos con algo que pedir: comida, juego, pausas de movimiento.
- **Modela** tocando tú los dibujos mientras hablas.
- Marca "con ayuda" de forma consistente.

## 9. Detalles técnicos

- Un solo `index.html` (HTML + CSS + JavaScript), sin librerías ni recursos externos.
  El código está comentado en español y ordenado en 13 secciones numeradas.
- Datos guardados:
  - configuración y registro en `localStorage` (`tecomunico.config.v1`, `tecomunico.registro.v1`)
  - imágenes en IndexedDB (`tecomunico`)
- Accesibilidad:
  - objetivos táctiles de 64 px o más
  - foco visible de 4 px
  - texto oscuro sobre fondos claros (contraste AA o mejor)
  - sin animaciones ni transiciones
  - la categoría se ve por color de borde y además por posición y texto
- Para ver el material imprimible directamente, abre `index.html?imprimir=1`.
- Lo que no hace:
  - no funciona sin JavaScript
  - los recordatorios no suenan con la app cerrada
  - no sincroniza entre dispositivos (para pasar datos, usa el respaldo .json)
- El perfil sensorial descrito en la guía viene de la observación de la familia y **no es un diagnóstico**.
