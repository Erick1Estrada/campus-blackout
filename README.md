# Campus Blackout · Apagón en el campus

[Español](#español) · [English](#english) · [Integrantes / Team](#team)

![Menú del videojuego, con el dron patrullando el campus de noche / Game menu with the drone patrolling the campus at night](docs/images/menu.png)

## Español

Un apagón dejó el campus a oscuras. Enciende tres generadores y llega a la salida mientras un dron de seguridad te persigue. Cuando cierras una compuerta, el dron recalcula su camino. Al terminar, puedes reproducir esa misma persecución y ver cómo dos algoritmos encuentran la ruta.

Proyecto de Análisis de Algoritmos de la Universidad Central del Ecuador. El juego, el tutorial animado y los reportes están disponibles en español e inglés.

### Requisitos y ejecución

1. **En Windows x64**, instala Python de 64 bits (3.11, 3.12, 3.13 o 3.14) con pip. Descarga el ZIP y extráelo completo en una carpeta donde puedas guardar archivos.
2. Abre la carpeta que contiene `main.py` y haz doble clic en **JUGAR.bat** (o **PLAY.bat** si se renombró el lanzador). El proyecto incluye pygame-ce 2.5.8 para Windows en `wheels/`, de modo que la instalación de esta dependencia funciona sin internet.
3. Selecciona **Español / English → Jugar**. Recorre el tutorial con **← →** y elige **Entrar al campus**.

Si el lanzador se cierra, escribe `cmd` en la barra de dirección de esa carpeta y ejecuta estos comandos. El primero muestra las versiones instaladas. Sustituye `3.14` en el segundo por la versión compatible que tengas.

```bat
py -0p
py -3.14 launch_windows.py
```

**En otros sistemas**, desde un entorno virtual de Python en la carpeta de `main.py`, instala la dependencia y abre el juego. La descarga inicial de pygame-ce requiere internet. Las partidas y los reportes funcionan sin conexión.

```sh
python -m pip install -r requirements.txt
python main.py
```

### Cómo jugar

| Acción | Control |
| --- | --- |
| Moverte por los pasillos | WASD o flechas |
| Activar un generador **G** o usar una compuerta contigua | **E** |
| Pausar | **Esc** |
| Silenciar o activar música y efectos | **M** |

Acércate a una **G** y pulsa **E**. Cuando se ilumine el cable, busca el siguiente generador. Vigila el punto naranja del radar: si el dron llega a tu casilla, termina la partida. Para ganar distancia, cruza una compuerta y ciérrala desde la casilla siguiente. Cuando el contador marque **3/3**, camina hasta la salida marcada **E** para ganar.

![Partida con un generador encendido, una compuerta cerrada y el radar del dron / Gameplay with a powered generator, a closed gate and the drone radar](docs/images/campus.png)

### Qué muestran los algoritmos

| Algoritmo | Dónde verlo |
| --- | --- |
| **A\*** | El dron elige su siguiente movimiento usando los pasos recorridos y la distancia Manhattan hasta el jugador. |
| **Búsqueda en anchura (BFS)** | En **Repetir búsqueda**, explora por niveles el mismo mapa que A\*. Compara la longitud del camino y las casillas procesadas. |
| **Ordenamiento por inserción** | En **Historial → Mejores tiempos**, coloca cada victoria según su tiempo activo, de menor a mayor. |

La repetición usa el mapa guardado al cerrar una compuerta. Si ninguna se cierra, usa las posiciones iniciales. Elige **Abrir reporte HTML** en los resultados o recupera la partida desde **Historial**. Las barras comparan casillas procesadas durante la persecución y las líneas muestran la mediana del tiempo de búsqueda en cuatro tamaños de cuadrícula. Cada partida se guarda en `data/runs/` como JSON y su reporte se exporta a `reports/generated/`.

![Repetición animada de BFS y A* buscando al mismo jugador / Animated replay of BFS and A* searching for the same player](docs/images/replay.gif)

## English

A blackout has left the campus in darkness. Restore power to three generators and reach the exit while a security drone tracks you through the corridors. Close a gate behind you and watch the drone find another route.

Built for the Algorithm Analysis course at Universidad Central del Ecuador. The game, animated tutorial, and HTML reports are available in English and Spanish.

### Requirements

- **Windows offline launcher:** 64-bit Windows on an x64 PC, with 64-bit Python 3.11, 3.12, 3.13, or 3.14 and pip installed.
- **Game dependency:** pygame-ce 2.5.8. The project includes the Windows packages in `wheels/` so the launcher can install the matching version offline.
- **Local storage:** Extract the project into a folder where you can save files. Runs are saved as JSON, and a web browser opens the HTML reports.

### Run the game

1. Download the repository as a ZIP and extract it.
2. Open the folder containing `main.py` and double-click **JUGAR.bat**. If the launcher has been renamed **PLAY.bat**, double-click that file instead.
3. When the menu opens, use **Español / English** to select your language. Choose **Play** to open the animated tutorial. Use the left and right arrows to review the slides, then select **Enter campus**.

If the launcher window closes before you can read a message, type `cmd` in the project's File Explorer address bar and press Enter. From that terminal, run:

```bat
py -0p
py -3.14 launch_windows.py
```

The first command lists installed Python versions. In the second command, replace `3.14` with your installed supported version if needed.

**Other platforms:** From the folder containing `main.py`, run the following commands in a Python virtual environment. The first command requires internet access to download pygame-ce. Once installed, the game works offline.

```sh
python -m pip install -r requirements.txt
python main.py
```

### How to play

1. **Restore power.** Approach a generator marked **G** and press **E**. Its cable lights up and the counter advances. Activate all three.
2. **Evade the drone.** Watch the orange contact on the radar and listen for the chase music. Cross a sliding gate, move one tile past it, and press **E** to close it behind you. The drone recalculates its route.
3. **Escape.** Once the counter reads **3/3**, walk onto the exit tile marked **E** to win. If the drone reaches your tile first, the run ends.

| Control | Action |
| --- | --- |
| WASD or arrow keys | Move one tile at a time |
| E | Activate a nearby generator or toggle an adjacent gate |
| Esc | Pause the run |
| M | Mute or unmute music and sound effects |

### Replay, algorithms, and reports

After a run, choose **Replay search** to watch BFS and A* explore the same saved map with the same start and goal. The game saves the chase when you close a gate. If you finish without closing one, it uses the starting positions.

| Algorithm | Role in the game |
| --- | --- |
| A* | Guides the drone using distance traveled plus Manhattan distance to the player. |
| Breadth-first search (BFS) | Finds a shortest route on the four-directional grid and provides a comparison for A*. |
| Insertion sort | Ranks winning runs by active play time in **History → Best times**. |

Choose **Open HTML report** from the results screen or reopen a run in **History**. The report compares expanded cells for the saved chase and plots median search times across four test grid sizes. Saved runs are in `data/runs/` and exported reports are in `reports/generated/`.

[Gameplay screenshot](docs/images/campus.png) · [Watch the animated BFS and A* replay](docs/images/replay.gif)

<a id="team"></a>

## Integrantes / Team members


- Jericó David Andrade Espinoza
- Erick Steven Estrada Morales
- Christian Alejandro Castillo Núñez
- Nahomy Isabel Cisneros Guamaní
