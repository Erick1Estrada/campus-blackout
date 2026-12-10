"""Four-directional paths. Each step costs one."""
from collections import deque
from heapq import heappop, heappush
from time import perf_counter_ns
from statistics import median

def neighbors(grid, pos):
    x, y = pos
    for a, b in ((x+1,y),(x,y+1),(x-1,y),(x,y-1)):
        if 0 <= b < len(grid) and 0 <= a < len(grid[b]) and grid[b][a] != '#':
            yield a, b

def result(parent, order, goal):
    path = []
    node = goal if goal in parent else None
    while node is not None:
        path.append(node)
        node = parent[node]
    return {'path':path[::-1], 'visited':order}

def bfs(grid, start, goal):
    queue = deque([start])
    parent = {start:None}
    order = []
    while queue:
        current = queue.popleft()
        order.append(current)
        if current == goal:
            break
        for nxt in neighbors(grid,current):
            if nxt not in parent:
                parent[nxt] = current
                queue.append(nxt)
    return result(parent,order,goal)

def astar(grid, start, goal):
    def h(p):
        return abs(p[0]-goal[0]) + abs(p[1]-goal[1])
    queue = [(h(start), h(start), 0, start)]
    cost, parent, order = {start:0}, {start:None}, []
    while queue:
        _, _, steps, current = heappop(queue)
        if steps != cost[current]:
            continue
        order.append(current)
        if current == goal:
            break
        for nxt in neighbors(grid,current):
            g = steps+1
            if g < cost.get(nxt,float('inf')):
                parent[nxt], cost[nxt] = current, g
                heappush(queue,(g+h(nxt), h(nxt), g, nxt))
    return result(parent,order,goal)

def measure(grid,start,goal):
    metrics = {}
    for name,search in [('BFS',bfs),('A*',astar)]:
        times = []
        for _ in range(9):
            before = perf_counter_ns()
            answer = search(grid,start,goal)
            times.append((perf_counter_ns()-before)/1000)
        metrics[name] = dict(answer, us=median(times))
    return metrics

def benchmark():
    rows = []
    for n in (8,16,24,32):
        grid = ['.'*n for _ in range(n)]
        for y in range(1,n-1):
            # Walls with alternating gaps leave connected passages.
            grid[y] = ''.join('#' if x%5 == 3 and y != (1 if x%2 else n-2) else '.' for x in range(n))
        pair = measure(grid,(0,0),(n-1,n-1))
        rows.append({'n':n, **{k:v['us'] for k,v in pair.items()}})
    return rows
