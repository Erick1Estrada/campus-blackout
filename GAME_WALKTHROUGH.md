# Campus Blackout | Inside a chase

[Watch the 25-second trailer](docs/media/trailer.mp4) · [View the saved run](docs/examples/gate-chase.json) · [Download the HTML report](docs/examples/gate-chase.html)

What happens when you close a gate just before the drone reaches it? Play the clip, then follow the same action from the keyboard input to the search results.

## Follow the code

| Moment | What happens | Source |
| --- | --- | --- |
| You press **E** beside an open gate. | `Campus.interact()` closes the gate and saves a snapshot of the map, the drone's position, and the player's position. | [game/campus.py](game/campus.py) |
| The drone takes its next turn. | `Campus.update()` calls `astar()` with the updated grid. If a route exists and has another step, the drone moves to the second tile in the returned path. The first tile is its current position. | [Drone movement](game/campus.py) · [A* search](algorithms/search.py) |
| The run ends. | `measure()` runs BFS and A* on the saved snapshot. Each algorithm gets the same start, goal, and blocked tiles. The replay shows the order in which each search explored the map. | [Search and timing](algorithms/search.py) |
| You open **History → Best times**. | `rank_wins()` uses insertion sort to place each victory in order of elapsed play time, fastest first. | [algorithms/ranking.py](algorithms/ranking.py) |

## Read the sample result

This recorded test run ended in a victory. The snapshot was taken with a gate closed.

| Search | Steps to the player | Cells processed |
| --- | ---: | ---: |
| BFS | 16 | 107 |
| A* | 16 | 20 |

Both searches found a 16-step route. On this particular map, A* processed 87 fewer cells by using Manhattan distance to guide its search. **Steps** measure how far the drone would travel. **Cells processed** measure how much of the map the algorithm examined to find that route.

Download the [HTML report](docs/examples/gate-chase.html) and open it in a browser to see the charts offline. Its first chart compares the two searches on the saved chase. The timing chart uses four separate test grids. The [JSON file](docs/examples/gate-chase.json) contains the snapshot, paths, visited cells, and timings underlying the report.
