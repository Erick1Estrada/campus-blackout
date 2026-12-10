# Apagón en el campus / Campus Blackout

## Español

**Windows x64** · Extrae el ZIP completo en una carpeta en la que puedas escribir. Con Python 3.11, 3.12, 3.13 o 3.14 de 64 bits y pip instalados, abre **JUGAR.bat**. La primera vez se instala la rueda incluida en la carpeta local .runtime. El arranque, el juego y los reportes funcionan sin internet. El paquete no incluye el intérprete de Python.

**Otros sistemas** · Con Python y pygame-ce instalados, ejecuta `python main.py` desde esta carpeta. Para preparar el entorno con internet usa `python -m pip install -r requirements.txt`.

**Juega** · Usa flechas o WASD. Pulsa E al lado de una G para encenderla, o junto a la puerta rayada para abrirla o cerrarla. Esc pausa el tiempo. Activa las tres G y alcanza la casilla E antes de que el dron naranja te atrape. Usa las flechas y Enter o el ratón para el menú. Cambia de idioma desde el menú principal.

**Para exponer** · Enciende el generador cercano. Cruza la puerta rayada del pasillo superior y ciérrala desde la casilla siguiente. Al terminar, pulsa *Repetir búsqueda*. Las dos animaciones usan el mismo mapa congelado al cerrar la puerta, con idéntico origen y objetivo. Si nunca cierras la puerta usan el inicio de la partida. En *Historial* puedes abrir una partida y generar su HTML incluso después de reiniciar. La opción *Mejores tiempos* ordena las victorias.

**Cómo leer los resultados** · BFS usa una cola FIFO; A* prioriza pasos recorridos más distancia Manhattan. El mapa tiene cuatro direcciones y todos los pasos cuestan uno. Se cuenta cada casilla extraída para procesarla, incluida la meta. La longitud de ruta cuenta movimientos. El reporte de cada partida guarda la mediana de nueve mediciones en microsegundos sin dibujo. Las barras corresponden a la persecución. Las líneas corresponden a cuatro cuadrículas sintéticas separadas de 8, 16, 24 y 32 casillas por lado. Los tiempos dependen del equipo. Insertion Sort inserta cada victoria en su posición según el tiempo activo.

## English

**Windows x64** · Extract the entire ZIP into a writable folder. With 64-bit Python 3.11–3.14 and pip installed, double-click **JUGAR.bat**. On first launch it installs the bundled matching wheel into .runtime. Launch, gameplay and reports work offline. Python itself is required separately.

**Other systems** · With Python and pygame-ce installed, run `python main.py` from this folder. To prepare the environment online, run `python -m pip install -r requirements.txt`.

**Play** · Move with WASD or the arrows. Press E next to a G to power it up, or beside the striped door to toggle it. Esc pauses the timer. Activate all three generators and reach the E tile before the orange drone catches you. Use the mouse or arrows and Enter in the menus. Switch languages in the main menu.

**Demo** · Activate the nearest generator. Walk through the striped door in the upper corridor, then close it from the next tile. After the run, choose *Replay search*. Both animations use the same frozen map, start and goal. The last door closure is replayed, or the initial chase if the door stayed open. Open a saved run in *History* to generate its bilingual offline HTML. *Best times* ranks victories by active play time.

**Metrics** · BFS uses a FIFO queue. A* uses steps taken plus Manhattan distance. All four directions cost one step. Expanded cells include the goal. Route length counts moves. Times are medians of nine searches in microseconds, excluding drawing. Bars represent the chase; lines compare four separate synthetic grids with sides of 8, 16, 24 and 32. Times depend on hardware. Insertion Sort inserts each winning run in ascending active-time order.

## Carpetas / Project files

    ApagonCampus/
    ├── JUGAR.bat                Inicio en Windows / Windows launcher
    ├── launch_windows.py        Instalación local / Bundled dependency setup
    ├── main.py                  Entrada / Game entry point
    ├── requirements.txt         Dependencia / Dependency
    ├── wheels/                  Pygame para Windows / Offline Windows packages
    ├── screens/
    │   ├── app.py               Menú, controles, partida, historial, repetición / Screens and input
    │   └── art.py               Pixel art, tablero y animación / Art, map and animation
    ├── game/campus.py           Mapa, puertas, colisiones, objetivos / Rules and map
    ├── algorithms/
    │   ├── search.py            BFS, A*, mediciones / Searches and benchmarks
    │   └── ranking.py           Insertion Sort de victorias / Winning-run ranking
    ├── locales/
    │   ├── es.json              Español / Spanish
    │   └── en.json              Inglés / English
    ├── data/
    │   ├── storage.py           Lectura y escritura / Save and load
    │   └── runs/                Un JSON por partida / One JSON per run
    └── reports/
        ├── export_html.py       Generador / Exporter
        ├── template.html        Diseño bilingüe / Bilingual template
        └── generated/           Reportes exportados / Exported reports


## Música / Music

Pulsa M en cualquier pantalla para silenciar o activar la música. La introducción acompaña al menú. En el campus suena el tema de exploración; al acercarse el dron a cinco casillas de distancia Manhattan entra el tema de alerta. A siete casillas vuelve la exploración. La derrota tiene un cierre musical propio. Las pistas y efectos originales están en assets/music/ y se controlan desde game/audio.py.

Press M on any screen to mute or unmute. The intro plays in the menu. The exploration and alert themes crossfade when the drone approaches within five Manhattan steps or retreats to seven. Losing triggers a separate musical ending. The original tracks and sound effects are stored in assets/music/ and controlled by game/audio.py.

La linterna sigue tu dirección. Los cables de cada generador se iluminan al activarlo. El punto naranja del radar sigue al dron. Con auriculares estéreo se aprecia de qué lado se acerca. M silencia también los efectos de puerta, generador y victoria.

The flashlight follows your facing direction. Generator conduits light up when powered. The orange radar contact tracks the drone. Stereo headphones reveal the direction of its rotor. M also mutes the door, generator and victory cues.

## Tutorial animado / Animated tutorial

Al elegir Jugar aparecen cinco demostraciones animadas. Usa ← y → o los botones para cambiar de diapositiva. Pase automático cambia de página cada cinco segundos. La última espera a que pulses Entrar al campus. Saltar y jugar inicia la partida inmediatamente.

Choose Play to see five animated demonstrations. Use ← and → or the buttons to change slides. Auto-advance changes pages every five seconds. The last page waits for Enter campus. Skip and play starts a run immediately.
