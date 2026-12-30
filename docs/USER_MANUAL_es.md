# PyAmIDE 1.0.0 — manual de usuario

**Autor:** Jarek Karaszewski · <jaroslaw.karaszewski@gmail.com>

Este manual también existe en formato AmigaGuide. El programa lo abre en el idioma elegido en los ajustes
(polaco, inglés, alemán, francés, español).

PyAmIDE es un editor y entorno para escribir programas en MicroPython en el Amiga.

## 1. Qué necesitas

- un Amiga con 68020 o superior (p. ej. A1200), AmigaOS 3.0 o posterior
- para internet (paquetes, chat IA): una pila TCP/IP con `bsdsocket.library`
- para el chat IA por HTTPS: AmiSSL 6.2 o posterior, un procesador rápido y al menos 8 MB de memoria Fast

## 2. Instalación

1. Abre el cajón `PyAmIDE-Install`.
2. Ejecuta `Install` (doble clic o `Execute Install` en el Shell).
3. El instalador no pregunta nada. Por defecto el programa va a `SYS:PyAmIDE`; otro cajón: `Execute Install Work:PyAmIDE`.

### MicroPython y AmiSSL

El paquete PyAmIDE no incluye MicroPython ni AmiSSL. Si faltan y el Amiga tiene TCP/IP en marcha, el
instalador los descarga él mismo (hasta 6 MB):

- MicroPython 1.28 de Aminet,
- AmiSSL 6 de Aminet; después se abre el instalador de AmiSSL (hace falta `C:Installer` de los discos de AmigaOS),
- MicroPython 1.29 de GitHub (solo cuando funcionan AmiSSL y la asignación `AmiSSL:`).

Sin red, descarga tú los archivos y ponlos en `PyAmIDE-Install/src` antes de ejecutar `Install`:

| Versión | De dónde | Qué archivo | Guardar como |
|---|---|---|---|
| 1.28 (por defecto), Fabrice Labatut | Aminet, `micropython.lha` | `micropython/micropython` | `src/micropython128` |
| 1.29, Simon Dick | GitHub, archivo `.lha` | `micropython.standard` del archivo | `src/micropython129` |

1.28: https://aminet.net/package/dev/lang/micropython

MicroPython for AmigaOS (m68k), by Fabrice Labatut: a port of MicroPython 1.28 for AmigaOS 3.0 or higher and a 68020 or better. It includes networking, HTTPS through AmiSSL, ARexx and native AmigaOS requesters. MIT licence.

Aminet: dev/lang/micropython.lha

Source: https://github.com/OoZe1911/micropython-amiga-port

La nueva entrega de la versión 1.28 aporta números de coma flotante de doble precisión, `time.ticks_ms()` y `ticks_us()` que funcionan y la verificación de certificados TLS. Para HTTPS necesita AmiSSL 6.2 o posterior (AmiSSL 5 ya no sirve), y el reloj del Amiga debe estar en hora; si no, se rechazan certificados válidos.

1.29: https://github.com/sidick/micropython/releases/tag/v1.29.0-amiga

AmiSSL 6 (solo para HTTPS; la versión 1.28 necesita 6.2 o posterior): https://aminet.net/package/util/libs/AmiSSL-v6-OS3

Tras la instalación, los mismos archivos se pueden copiar directamente a `SYS:PyAmIDE/lib`. Las ventanas,
los gráficos y `asyncio` necesitan 1.29.

**¿Sin pila TCP/IP?** AmiTCP 3.0b2, gratuito, está en Aminet:
https://aminet.net/package/comm/net/AmiTCP-bin-30b2
Descomprímelo, abre el cajón y ejecuta `Install_AmiTCP`. Necesitas un controlador SANA-II para la tarjeta de
red (o un módem) y las direcciones de tu red.

### Espacio en disco

| Qué | Cuánto |
|---|---|
| PyAmIDE con las dos versiones de MicroPython | unos 2 MB |
| AmiSSL 6 (en `SYS:AmiSSL`) | unos 6 MB |
| espacio libre durante la instalación con descargas | unos 30 MB |

### Idioma del instalador

El instalador pregunta primero el idioma (polaco, inglés, alemán, francés, español), muestra sus mensajes en
él y lo fija en PyAmIDE si aún no hay archivo de ajustes. En el Shell, `Execute Install SYS:PyAmIDE es`
(`pl`, `en`, `de`, `fr`) omite la pregunta.

### Disquete de instalación

`PyAmIDE-floppy.adf` es un disquete de 880 KB con el instalador para disco duro. No contiene MicroPython,
AmiSSL ni archivos de AmigaOS. Arranca el Workbench, mete el disquete y haz doble clic en `Install` (o
`Execute PyAmIDE:Install`). El instalador descarga lo que falta; sin red, dice qué conseguir y dónde copiarlo
(en `SYS:PyAmIDE/lib`).

## 3. El primer programa

PyAmIDE se abre en una ventana sobre Workbench. Una pantalla propia se elige en **Archivo → Ajustes**
("Automática" significa una ventana en Workbench).

Al arrancar aparece una portada sin marco con la versión y el autor. Desaparece tras un segundo
aproximadamente, con un clic o una tecla. **Ayuda → Acerca de** muestra la misma imagen.
**Ayuda → Manual** abre este manual (MultiView).

1. Ejecuta `PyAmIDE`.
2. Escribe `print("Hola")`.
3. Pulsa **F5**. El programa pide un nombre de archivo y muestra el resultado en un panel en la parte baja
   de la ventana. El panel solo aparece si el programa escribe algo (texto o error). Las líneas largas se
   desplazan con el deslizador bajo el texto (flechas `<` `>`, arrastrando) o con **Shift+←/→**. Al
   terminar, **Intro** abre el REPL y **F10** cierra el panel.

### Un A1200 básico (2 MB Chip, sin Fast RAM)

Los programas de texto, el REPL y el depurador funcionan en el IDE como siempre.

Un programa con ventana o pantalla propia (que usa `amigaui`, `OpenWindow` u `OpenScreen`) no cabe en
memoria junto al IDE. Por eso tras F5:

1. PyAmIDE pide guardar las pestañas sin guardar y se cierra,
2. al momento arranca el programa,
3. al cerrarse el programa, PyAmIDE vuelve con el mismo archivo (las demás pestañas ábrelas tú).

Los mensajes y errores del programa aparecen en una ventana aparte "PyAmIDE output". El depurador no
maneja un programa con ventana en esa configuración. Un programa grande tarda en cargarse (Amber cerca de
medio minuto).

El chat IA por `https://` necesita al menos 6 MB de Fast RAM (en la práctica 8 MB). Sin ello el menú
**AI** está en gris. Un modelo en una dirección `http://` (p. ej. en tu red) no desactiva el menú; con
2 MB no se ha probado.

## 4. El editor

- **Completado:** empieza a escribir y pulsa **Tab**.
- **Plantillas:** escribe la abreviatura y pulsa **Tab**.

| Abrev. | Inserta |
|---|---|
| `cls` | una clase |
| `def` | una función |
| `main` | el programa principal |
| `for`, `while` | bucles |
| `try`, `with` | manejo de errores, lectura de archivo |
| `init` | un constructor |
| `req` | un aviso |
| `lib` | una llamada a una biblioteca del Amiga |
| `win` | una ventana con controles: texto, número, lista, deslizadores, casillas, paleta, botones, zoom, tamaño (1.29) |

- **Globo:** deja el ratón sobre una instrucción de Python (p. ej. `print`, `os.listdir`); el tiempo se
  ajusta en **Ajustes → Ayuda tras**, 2 s por defecto. Verás la sintaxis y una descripción (en polaco o
  inglés). Un clic en el globo abre en MultiView una página con un ejemplo.
- **Explorador de símbolos:** **Ver → Explorador de símbolos**. La lista abarca el archivo actual y los
  demás `*.py` de su cajón (sin subcajones). Marca una entrada y elige **Ir a**.
- **Tras un punto:** tras `self.`, un objeto de tu clase, tu módulo del mismo cajón y un nombre de clase
  se ofrecen sus miembros (sin herencia).
- **Ventanas:** **Esc** cierra la ventana de pregunta, los ajustes, la de reemplazar y las ventanas de lista.
- **Tamaño de archivo:** el límite depende de la memoria Fast (64 KB sin Fast); un archivo demasiado
  grande no se carga.
- **Selección:** Shift + flechas, arrastrar con el ratón, doble clic en una palabra.
- **Portapapeles y deshacer:** Ctrl-X, Ctrl-C, Ctrl-V, Ctrl-Z, Ctrl-Y.
- **Reemplazar:** **Ctrl-R**, escribe qué buscar y con qué sustituir, elige **Siguiente**, **Cambiar** o
  **Todo**.
- **Mayúsculas:** **Editar → Texto** pasa la selección a minúsculas o mayúsculas o la invierte (sin
  selección: la palabra bajo el cursor).
- **Docstring:** pon el cursor en una función o clase y elige **Editar → Docstring**. La palabra
  "Summary." queda marcada, al escribir se sustituye. El docstring del script va al principio del archivo.
- **Barra de herramientas:** de arriba abajo: nuevo, abrir, guardar, deshacer, rehacer, cortar, copiar,
  pegar, buscar, reemplazar, ejecutar, terminal.
- **Barra inferior:** línea, columna, número de líneas y caracteres.

### Pestañas y archivos
Los archivos abiertos están en la barra de pestañas. Un clic en el nombre (o **Ctrl-T**) cambia de
pestaña, **×** (o **Ctrl-W**) la cierra, `*` indica cambios sin guardar. **Archivo → Archivos recientes**
muestra los 8 últimos. Las pestañas sin guardar se copian cada 30 s aproximadamente al cajón del programa;
tras un cuelgue el IDE pregunta si recuperarlas.
**Archivo → Guardar como** propone el nombre del archivo actual; antes de sobrescribir otro archivo existente, el IDE pregunta.

### Moverse por el código
- **Shift+F4** salta a la definición de la palabra bajo el cursor, **Shift+F3** muestra sus usos.
- **Editar → Navegación y proyecto:** buscar y reemplazar en todas las pestañas y `*.py` del cajón. Los
  archivos cambiados se abren en pestañas y hay que guardarlos.
- **Ctrl-B** pone un marcador (`#`), **Ctrl-U** salta al siguiente.
- **Shift+F6** pliega o despliega un bloque (`+`); un clic justo tras el número de línea hace lo mismo.
- **Ctrl-/** comenta o descomenta la línea o las líneas marcadas.
- El paréntesis junto al cursor y su pareja se resaltan.

### Errores y depurador
Tras un error el IDE salta a la línea correcta y muestra el mensaje en la barra inferior.
**Programa → Comprobar sintaxis** revisa el archivo sin ejecutarlo.

Un punto de parada se pone con **Ctrl-P** o un clic en el número de línea; **Shift+F5** inicia el
depurador. Sin puntos de parada se detiene en la primera línea. Órdenes en el panel de salida:

| Escribe | Acción |
|---|---|
| Intro | una instrucción, también dentro de funciones |
| `n` | línea siguiente sin entrar en funciones |
| `r` | hasta volver de la función |
| `c` | seguir hasta el siguiente punto de parada |
| `v` | variables locales y globales |
| `p expresión` | calcular y mostrar |
| `b 12` | poner o quitar un punto de parada en la línea 12 |
| `l` | código alrededor de la línea actual |
| `q` | salir |

La lista completa de teclas está en la ayuda integrada (**F1**).

## 5. Menús

| Menú | Contenido |
|---|---|
| Archivo | nuevo, abrir, archivos recientes, guardar, guardar como, pestañas, ajustes, salir |
| Editar | deshacer, rehacer, selección, portapapeles, buscar, reemplazar, comentar, ir a línea, Navegación y proyecto, Texto, Docstring |
| Ver | barra de herramientas, terminal REPL, terminal en ventana propia, explorador de símbolos, marcadores y plegado |
| Plantillas | trozos de código listos |
| Programa | ejecutar, comprobar sintaxis, depurar, Herramientas (capítulo 12), punto de parada, elección de MicroPython 1.29 o 1.28, explorador de ejemplos |
| Paquetes | lista de bibliotecas, instalar por nombre o desde archivo, borrar |
| AI | chat, insertar código, corregir el último error, nueva conversación |
| Ayuda | manual, teclas, acerca de |

## 6. Ejemplos

Menú **Programa → Explorador de ejemplos**. Un clic en una entrada muestra la descripción, los requisitos
y el nombre del archivo. **Abrir** carga el código en el editor, **Ejecutar** lo arranca al momento.
Si un ejemplo necesita la versión 1.29, **Ejecutar** cambia a ella; se vuelve a la 1.28 en el menú **Programa**. Las
primeras líneas de cada ejemplo dicen qué versión de MicroPython usa.

| Archivo | Qué hace | Requiere |
|---|---|---|
| `editor.py` | editor de texto con búsqueda y ajuste de línea | 1.29 |
| `paint.py` | pintar, guardar IFF | 1.29 |
| `modplayer.py` | reproductor MOD | 1.29, Paula, memoria Chip |
| `iiot_dashboard.py` | gráficas de datos MQTT (con modo demo) | 1.29, TCP/IP y broker para datos en vivo |
| `calculator.py` | calculadora | 1.29 |
| `clock.py` | reloj | 1.29 |
| `timer.py` | cronómetro y temporizador | 1.29 |
| `iffview.py` | visor de imágenes IFF | 1.29 |
| `filemanager.py` | gestor de archivos | 1.29 |
| `chart.py` | gráfica desde CSV | 1.29 |
| `hexview.py` | visor hexadecimal | 1.29 |
| `mqtt_client.py` | cliente MQTT | TCP/IP, broker |
| `nettool.py` | DNS, escáner de puertos, TCP | TCP/IP |
| `passwords.py` | gestor de contraseñas (ejemplo, sin auditar) | 1.28 o 1.29 |
| `todo.py`, `contacts.py`, `budget.py` | tareas, direcciones, presupuesto | 1.28 o 1.29 |
| `find_in_files.py`, `duplicates.py`, `backup.py` | trabajo con archivos | 1.28 o 1.29 |
| `webserver.py` | servidor web | TCP/IP |
| `download.py` | descarga por http/https | TCP/IP, AmiSSL para https |
| `chat.py` | chat en la red local | TCP/IP, otro ordenador |
| `ntp_clock.py` | hora desde internet | TCP/IP |
| `sysinfo.py` | datos del ordenador | 1.28 o 1.29 |
| `unitconv.py` | conversor de unidades | 1.28 o 1.29 |
| `csvview.py`, `jsonview.py`, `logview.py` | visores de CSV, JSON y registros | 1.29 |
| `diskusage.py` | qué ocupa espacio en el disco | 1.29 |
| `renamer.py` | renombrar muchos archivos a la vez | 1.28 o 1.29 |
| `calendar_view.py`, `snake.py`, `mines.py` | calendario, serpiente, buscaminas | 1.29 |

### IoT

| Archivo | Qué hace | Requiere |
|---|---|---|
| `modbus_client.py` | leer y escribir registros Modbus TCP | TCP/IP, dispositivo o simulador |
| `modbus_server.py` | simulador de dispositivo Modbus TCP | TCP/IP |
| `sensor_logger.py` | datos MQTT a un CSV con alarmas | TCP/IP, broker |
| `thermostat.py` | termostato de zonas de calefacción (datos simulados) | 1.29 |
| `tasmota.py` | enchufes y relés Tasmota | TCP/IP, dispositivo |
| `rest_sensor.py` | lecturas del Amiga como JSON por HTTP | TCP/IP |
| `host_monitor.py` | comprueba si los equipos de la red responden | TCP/IP |
| `lora_decoder.py` | decodificador de datos LoRaWAN (Cayenne LPP) | 1.28 o 1.29 |
| `gps_nmea.py` | posición GPS desde archivo o puerto serie | 1.28 o 1.29 |

## 7. Qué es de MicroPython y qué de PyAmIDE

No todo lo que importan los ejemplos pertenece a MicroPython.

| Módulo | Origen | Para qué |
|---|---|---|
| `time`, `sys`, `os`, `gc`, `socket`, `struct` y otros estándar | versión de MicroPython | Python normal |
| `amiga`, `_amiga` | MicroPython 1.29 | acceso a bibliotecas y memoria del Amiga |
| `amigalite` | **PyAmIDE** | sustituto ligero de `amiga`, carga más rápido |
| `amigaui` | **PyAmIDE** | ventanas, menús y eventos sencillos |

`amigaui` y `amigalite` están escritos en Python, sin ensamblador ni C. Necesitan MicroPython 1.29. En el
paquete están compilados como `amigaui.mpy` y `amigalite.mpy`.

El ejemplo que los necesita lo dice en su cabecera.

Los programas lanzados desde PyAmIDE encuentran estas bibliotecas solos. Tu programa fuera de PyAmIDE
necesita ambos archivos `.mpy` en su cajón (el cajón `examples` ya los tiene). `amigaui` necesita
`amigalite`.

En tu programa `import amiga` funciona solo con la versión 1.29. `import amigalite as amiga` arranca más
rápido pero necesita el archivo de PyAmIDE; las funciones fuera de su lista se cargan de `amiga`.

## 8. Bibliotecas

Menú **Paquetes → Lista de bibliotecas**: elige una entrada y pulsa **Instalar**. **Otro nombre** permite
escribir un paquete que no está en la lista. Las bibliotecas vienen de micropython-lib; no todas se han
probado en el Amiga.

## 9. Chat IA

1. **F7** abre el chat.
2. Escribe una pregunta y pulsa **F7** otra vez.
3. **F9** inserta el código de la respuesta en el programa. Antes una ventana muestra los cambios: las
   líneas `-` desaparecerán, las `+` se añadirán. **Aplicar** acepta, **Cancelar** los descarta.

**AI → Corregir el último error** (o el botón **[ IA: corregir ]** en la cabecera del panel de salida)
envía al chat el error de la última ejecución.

El modelo por defecto es gratuito (OVHcloud, 2 preguntas por minuto). Otro se configura en
**Archivo → Ajustes**. La pregunta va junto con el código al servidor elegido.

**El modelo gratuito sin clave** (servidor `.ovh.`, campo de clave vacío) admite hasta 1000 caracteres. El
IDE envía entonces solo la última pregunta y añade el código si tiene hasta 600 caracteres (el archivo
entero o el bloque marcado). La conversación anterior no se envía. Con clave no hay límite.

**Archivo → Ajustes → Código de IA** elige dónde se inserta el código: preguntar, al principio del archivo
o tras el bloque del cursor.

### Perfiles de modelos y una aplicación entera
En **Ajustes** el campo **Perfil** guarda hasta 8 modelos. Nuevo: pulsa `+`, escribe dirección, nombre y
clave, luego **Guardar**. `-` borra el perfil elegido.

**AI → Crear una aplicación** pide una descripción, muestra la lista de archivos y pide un cajón (un
nombre solo va a `projekty/` junto al programa). El IDE no sobrescribe un cajón existente.
**AI → Crear archivos de la respuesta** vuelve a guardar desde la última respuesta.

### Colores
**Ajustes → Colores**: Auto, Sistema, Oscuro, Claro. Los temas actúan desde 16 colores de pantalla, del
todo desde 256.

## 10. Terminal REPL y salida del programa

**F10** (o **Ver → Terminal REPL**) abre MicroPython en la parte baja de la ventana. Un clic en el
terminal le da el teclado, un clic en el texto vuelve al editor. Arrastra la barra "REPL" para cambiar la
altura. **F10** oculta el terminal, Python sigue y recuerda las variables. Tras salir de Python (Ctrl-D)
**Intro** lo arranca de nuevo. **Ver → Terminal en ventana propia** lo pasa a su propia ventana.

## 11. Cuando algo no funciona

| Síntoma | Qué hacer |
|---|---|
| chat: "https necesita AmiSSL 5/6" | instala AmiSSL, revisa la asignación `AmiSSL:` |
| el chat espera mucho | en un A1200 básico HTTPS prácticamente no funciona |
| "No hay portapapeles" | hacen falta `DEVS:clipboard.device` y la asignación `CLIPS:` |
| "Falta SYS:Utilities/MultiView" | el globo abre la ayuda con MultiView de Workbench |
| un programa con ventana no arranca | elige MicroPython 1.29 |

## 12. Herramientas y proyectos

Menú **Programa → Herramientas**. Cada herramienta trabaja con el archivo abierto en el editor y el IDE
vuelve al cerrarla. Funcionan en un A1200 básico. Sus ventanas usan el idioma elegido en los ajustes.

| Herramienta | Para qué |
|---|---|
| Proyecto | New, Open, Docs, Version, Package |
| Diseñador de ventanas | colocar botones, textos, campos y casillas con el ratón; Make code guarda el programa |
| Editor gráfico | dibujar en pantalla propia con su paleta, fotogramas de animación, guardar en .py |
| Historial del archivo | las 5 últimas versiones de un archivo, comparar y restaurar |
| Medir velocidad | tiempo de las funciones de un programa; Return cierra el resultado |
| Empaquetar programa | un cajón listo para entregar, con MicroPython y un icono |

### Proyecto

Elige el tipo (Console, Window, Game, IoT) y pulsa **New**. Se crea un cajón:

| Elemento | Contenido |
|---|---|
| `main.py` | arranque del programa |
| `app/` | módulos y número de versión |
| `tests/` | comprobaciones, se ejecutan con F5 |
| `docs/` | documentación |
| `project.ini`, `README.md`, `CHANGELOG.md` | descripción e historial |

**Docs** crea `docs/API.md` a partir de los docstrings. **Version** pide el nuevo número y la descripción
del cambio. **Package** crea un paquete. Para comprimir en LhA hace falta `C:LhA`.

## 13. Licencia

PyAmIDE se publica con la licencia MIT, © 2026 Jarek Karaszewski. El texto completo está en el archivo `LICENSE`, junto al programa. Las versiones de MicroPython y AmiSSL no forman parte del paquete y tienen sus propias licencias.

## Autor

PyAmIDE es obra de Jarek Karaszewski. ¿Una idea o un fallo? Escríbeme, cada aviso ayuda a mejorar PyAmIDE: <jaroslaw.karaszewski@gmail.com>
