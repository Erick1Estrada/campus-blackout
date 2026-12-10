# Campus Blackout

A blackout has left the campus in darkness. Restore power to three generators and reach the exit while a security drone tracks you through the corridors. Close a gate behind you and watch the drone find another route.

Built for the Algorithm Analysis course at Universidad Central del Ecuador. The game, animated tutorial, and HTML reports are available in English and Spanish.

## Requirements

- **Windows offline launcher:** 64-bit Windows on an x64 PC, with 64-bit Python 3.11, 3.12, 3.13, or 3.14 and pip installed.
- **Game dependency:** pygame-ce 2.5.8. The project includes the Windows packages in `wheels/` so the launcher can install the matching version offline.
- **Local storage:** Extract the project into a folder where you can save files. Runs are saved as JSON, and a web browser opens the HTML reports.

## Run the game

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

## How to play

1. **Restore power.** Approach a generator marked **G** and press **E**. Its cable lights up and the counter advances. Activate all three.
2. **Evade the drone.** Watch the orange contact on the radar and listen for the chase music. Cross a sliding gate, move one tile past it, and press **E** to close it behind you. The drone recalculates its route.
3. **Escape.** Once the counter reads **3/3**, walk onto the exit tile marked **E** to win. If the drone reaches your tile first, the run ends.

| Control | Action |
| --- | --- |
| WASD or arrow keys | Move one tile at a time |
| E | Activate a nearby generator or toggle an adjacent gate |
| Esc | Pause the run |
| M | Mute or unmute music and sound effects |

## Replay, algorithms, and reports

After a run, choose **Replay search** to watch BFS and A* explore the same saved map with the same start and goal. The game saves the chase when you close a gate. If you finish without closing one, it uses the starting positions.

| Algorithm | Role in the game |
| --- | --- |
| A* | Guides the drone using distance traveled plus Manhattan distance to the player. |
| Breadth-first search (BFS) | Finds a shortest route on the four-directional grid and provides a comparison for A*. |
| Insertion sort | Ranks winning runs by active play time in **History → Best times**. |

Choose **Open HTML report** from the results screen or reopen a run in **History**. The report compares expanded cells for the saved chase and plots median search times across four test grid sizes. Saved runs are in `data/runs/` and exported reports are in `reports/generated/`.

## Team members

- Jericó David Andrade Espinoza
- Erick Steven Estrada Morales
- Christian Alejandro Castillo Núñez
- Nahomy Isabel Cisneros Guamaní
