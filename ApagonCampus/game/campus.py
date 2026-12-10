from algorithms.search import astar, neighbors
PLAN = (
    '###################',
    '#P....#....G......#',
    '#..G..#...........#',
    '#.....D.....#.....#',
    '#.....#.....#.....#',
    '#.....#.....#.....#',
    '#...........#.....#',
    '#..#####.####.###.#',
    '#.............G...#',
    '#....#............#',
    '#E...#...........R#',
    '###################',
)
class Campus:
    def __init__(self):
        self.player, self.drone, self.exit = (1,1),(17,10),(1,10)
        self.generators = {(x,y) for y,row in enumerate(PLAN) for x,c in enumerate(row) if c=='G'}
        self.facing=(1,0)
        self.activation_time={}
        self.active, self.closed = set(), set()
        self.seconds, self.tick, self.outcome = 0., 0., None
        self.snapshot = self.capture()
    def grid(self):
        return [''.join('#' if (x,y) in self.closed else c for x,c in enumerate(row)) for y,row in enumerate(PLAN)]
    def capture(self):
        return {'grid':self.grid(),'start':self.drone,'goal':self.player,'door':bool(self.closed)}
    def check(self):
        if self.player == self.drone:
            self.outcome = 'lost'
        elif self.player == self.exit and self.active == self.generators:
            self.outcome = 'won'
    def move(self, dx, dy):
        if self.outcome: return
        self.facing=(dx,dy)
        target = self.player[0]+dx,self.player[1]+dy
        if target in neighbors(self.grid(),self.player):
            self.player = target
            self.check()
    def interact(self):
        if self.outcome: return
        x,y = self.player
        near = [(x,y),(x+1,y),(x-1,y),(x,y+1),(x,y-1)]
        for p in near:
            if p in self.generators and p not in self.active:
                self.active.add(p)
                self.activation_time[p]=self.seconds
                self.check()
                return
            if PLAN[p[1]][p[0]] == 'D' and p not in (self.player,self.drone):
                if p in self.closed: self.closed.remove(p)
                else:
                    self.closed.add(p)
                    self.snapshot = self.capture()
                return
    def update(self,dt):
        if self.outcome: return
        self.seconds += dt
        self.tick += dt
        if self.tick >= .64:
            self.tick %= .64
            path = astar(self.grid(),self.drone,self.player)['path']
            if len(path)>1: self.drone=path[1]
            self.check()
