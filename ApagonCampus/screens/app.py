import json,math,time,webbrowser
import pygame as pg
from data.storage import ROOT,history,save
from algorithms.ranking import rank_wins
from game.campus import Campus
from game.audio import Score
from screens.sectors import radar,sector
from screens.tutorial import draw_guide, TOPICS, PERIOD
from reports.export_html import export
from screens.art import BG,PANEL,TEAL,ICE,DIM,ORANGE,rect,skyline,board,cinematic

class App:
    def __init__(self):
        pg.init()
        self.s=pg.display.set_mode((980,615),pg.RESIZABLE)
        self.canvas=pg.Surface((980,615))
        self.fonts={n:pg.font.SysFont('dejavusans,arial',n) for n in (15,18,21,27,36,54)}
        self.words={k:json.loads((ROOT/'locales'/f'{k}.json').read_text(encoding='utf8')) for k in ('en','es')}
        self.lang='es'
        self.score=Score()
        self.running=True
        self.game=None
        self.records=[]
        self.run=None
        self.page=0
        self.best=False
        self.return_to='menu'
        self.goto('menu')
    def t(self,k):return self.words[self.lang][k]
    def goto(self,scene):
        self.scene=scene
        self.buttons=[]
        self.selected=0
        self.msg=''
        self.replaytime=0
        self.cooldown=0
        if scene=='intro':
            self.slide=0
            self.autoplay=False
            self.slide_time=0.
        if scene=='history': self.records=history()
    def text(self,msg,x,y,size=21,color=ICE):
        self.canvas.blit(self.fonts[size].render(str(msg),True,color),(x,y))
    def btn(self,msg,x,y,w,fn,h=40):
        box=pg.Rect(x,y,w,h)
        focus=len(self.buttons)==self.selected
        self.buttons.append((box,fn))
        pg.draw.rect(self.canvas,TEAL if focus else PANEL,box,border_radius=5)
        if not focus:pg.draw.rect(self.canvas,'#446078',box,1,border_radius=5)
        surf=self.fonts[18].render(msg,True,BG if focus else ICE)
        self.canvas.blit(surf,(x+14,y+(h-surf.get_height())//2))
    def action(self,key,x,y,w,func):
        self.btn(self.t(key),x,y,w,func)
    def go(self,key,x,y,w,scene):
        self.action(key,x,y,w,lambda:self.goto(scene))
    def step(self,direction):
        self.slide=max(0,min(len(TOPICS)-1,self.slide+direction))
        self.slide_time=0.
        self.selected=0
        self.buttons=[]

    def toggle_auto(self):
        self.autoplay=not self.autoplay
        self.slide_time=0.

    def begin(self):
        self.game=Campus()
        self.return_to='menu'
        self.goto('play')
    def finish(self):
        try:self.run=save(self.game)
        except OSError:
            self.goto('failed')
            return
        self.goto('result')
    def report(self):
        try:
            p=export(self.run,self.lang)
            webbrowser.open(p.as_uri())
            self.msg=self.t('saved')+' '+p.name
        except OSError:self.msg=self.t('error')
    def switch(self):
        self.lang='en' if self.lang=='es' else 'es'
        self.msg=''
    def title(self,key):self.text(self.t(key),40,67,36)
    def draw(self):
        s=self.canvas
        s.fill(BG)
        self.buttons=[]
        t=time.monotonic()
        self.text('◈  CAMPUS  /  BLACKOUT',38,17,18,TEAL)
        pg.draw.line(s,'#355368',(30,52),(950,52))
        audio_key='audio_off' if self.score.muted or not self.score.available else 'audio_on'
        self.text(self.t(audio_key),756,19,15,DIM)
        pg.display.set_caption(self.t('title'))
        if self.scene=='menu':
            cinematic(s,pg.Rect(0,55,980,560),t)
            self.text('APAGÓN' if self.lang=='es' else 'CAMPUS',37,93,54)
            self.text('EN EL CAMPUS' if self.lang=='es' else 'BLACKOUT',37,160,54,TEAL)
            self.go('play',40,271,280,'intro')
            self.go('history',40,325,280,'history')
            self.action('quit',40,379,280,self.stop)
            self.btn('Español / English',40,451,230,self.switch)
            self.text(self.t('keyboard'),40,550,18,DIM)
        elif self.scene=='intro':
            draw_guide(self)
        elif self.scene=='play':
            g=self.game
            board(s,g,t,self.fonts[21])
            self.text(self.t('generators'),786,93,18,DIM)
            self.text(f'{len(g.active)} / 3',786,122,36,TEAL)
            self.text(self.t('time'),786,217,18,DIM)
            self.text(f'{g.seconds:.1f} s',786,250,27)
            self.text(self.t('open' if len(g.active)==3 else 'closed'),785,357,18,TEAL if len(g.active)==3 else ORANGE)
            for i in range(3):
                rect(s,TEAL if i<len(g.active) else '#314958',(790+i*44,179,36,5))
            radar(s,g,t)
            self.text(self.t(['library','lab','garden'][sector(*g.player)]),786,512,18,DIM)
            self.text(self.t('controls'),30,558,18)
        elif self.scene in ('pause','confirm','failed'):
            failed=self.scene=='failed'
            self.title({'pause':'pause','confirm':'confirm','failed':'results'}[self.scene])
            if self.scene=='pause':
                self.go('resume',40,190,300,'play')
                self.go('abandon',40,247,300,'confirm')
            elif failed:
                self.text(self.t('error'),40,140,18,ORANGE)
                self.action('saveagain',40,215,320,self.finish)
            else:
                self.text(self.t('unsaved'),40,140,21)
                self.go('resume',40,215,300,'play')
                self.go('abandon',40,272,300,'menu')
        elif self.scene=='result':
            r=self.run
            self.title(r['outcome'])
            self.text(r['date'].replace('T',' '),42,128,18,DIM)
            self.text(f"{self.t('generators')}   {r['generators']}/3       {self.t('time')}   {r['seconds']:.2f} s",42,185,27,TEAL)
            self.go('compare',42,275,305,'replay')
            self.action('report',42,327,305,self.report)
            self.action('retry',42,379,305,self.begin)
            self.go('back' if self.return_to=='history' else 'menu',42,431,305,self.return_to)
            skyline(s,pg.Rect(459,155,486,322),t)
            self.text(self.msg,42,530,18,DIM)
        elif self.scene=='replay': self.draw_replay()
        elif self.scene=='history': self.draw_history()
        w,h=self.s.get_size()
        self.scale=min(w/980,h/615)
        self.offset=((w-int(980*self.scale))//2,(h-int(615*self.scale))//2)
        self.s.fill(BG)
        self.s.blit(pg.transform.scale(s,(max(1,int(980*self.scale)),max(1,int(615*self.scale)))),self.offset)
    def draw_replay(self):
        self.title('compare')
        self.text(self.t('snapshot'),40,120,18,DIM)
        snap=self.run['snapshot']
        for i,name in enumerate(['BFS','A*']):
            a=45+i*468;b=203;size=20;color=[TEAL,ORANGE][i]
            self.text(name,a,155,27,color)
            data=self.run['metrics'][name]
            n=min(int(self.replaytime*55),len(data['visited']))
            explored={tuple(p) for p in data['visited'][:n]}
            for y,row in enumerate(snap['grid']):
                for x,c in enumerate(row):
                    fill='#30495d' if c=='#' else ('#49717c' if (x,y) in explored else '#162838')
                    rect(self.canvas,fill,(a+x*size,b+y*size,size-1,size-1))
            points=[(a+x*size+10,b+y*size+10) for x,y in data['path']]
            if n==len(data['visited']) and len(points)>1:pg.draw.lines(self.canvas,color,False,points,3)
            for (x,y),symbol in [(snap['start'],'D'),(snap['goal'],'P')]:self.text(symbol,a+x*size+3,b+y*size,15,ICE)
            self.text(f"{self.t('cells')}: {n}   ·   {self.t('steps')}: {len(points)-1 if points else '—'}",a,455,18)
        self.text(self.t('legend'),45,495,18,DIM)
        self.action('again',45,541,170,lambda:setattr(self,'replaytime',0))
        self.go('back',235,541,170,'result')
    def draw_history(self):
        self.title('history')
        self.action('all' if self.best else 'rank',40,132,240,self.toggle_history)
        self.text(self.t('rank' if self.best else 'all'),301,138,21,TEAL)
        rows=rank_wins(self.records) if self.best else self.records
        pages=max(1,math.ceil(len(rows)/5))
        self.page=min(self.page,pages-1)
        if not self.records:self.text(self.t('empty'),40,228)
        elif not rows:self.text('0',40,228)
        for i,r in enumerate(rows[5*self.page:5*self.page+5]):
            label=f"{i+1+self.page*5:02}     {r['date'].replace('T',' ')}     ·     {self.t(r['outcome'])}     ·     {r['seconds']:.2f} s"
            self.btn(label,40,193+52*i,900,lambda run=r:self.open_record(run))
        if self.page>0:self.action('prev',40,487,155,lambda:self.turn(-1))
        if self.page+1<pages:self.action('next',212,487,155,lambda:self.turn(1))
        self.text(f'{self.page+1} / {pages}',400,490,18,DIM)
        self.go('menu',40,549,250,'menu')
    def turn(self,d):self.page+=d;self.selected=0
    def toggle_history(self):self.best=not self.best;self.page=0;self.selected=0
    def open_record(self,r):self.run=r;self.return_to='history';self.goto('result')
    def stop(self):self.running=False
    def event(self,e):
        if e.type==pg.QUIT:self.stop();return
        if e.type==pg.KEYDOWN:
            if e.key==pg.K_m:
                self.score.muted=not self.score.muted
                return
            if self.scene=='intro' and e.key in (pg.K_LEFT,pg.K_RIGHT):
                self.step(1 if e.key==pg.K_RIGHT else -1)
                return
            if self.scene=='play':
                if e.key==pg.K_ESCAPE:self.goto('pause')
                elif e.key==pg.K_e:self.game.interact()
                elif e.key in DIRECTIONS:
                    self.game.move(*DIRECTIONS[e.key])
                    self.cooldown=.16
                return
            if e.key==pg.K_ESCAPE:
                dest={'intro':'menu','history':'menu','pause':'play','confirm':'pause','replay':'result','result':self.return_to}.get(self.scene)
                if dest:self.goto(dest)
                return
            if self.buttons:
                if e.key in (pg.K_DOWN,pg.K_UP):self.selected=(self.selected+(1 if e.key==pg.K_DOWN else -1))%len(self.buttons)
                if e.key in (pg.K_RETURN,pg.K_SPACE):self.buttons[self.selected%len(self.buttons)][1]()
        if e.type in (pg.MOUSEMOTION,pg.MOUSEBUTTONDOWN):
            pos=tuple((p-o)/self.scale for p,o in zip(e.pos,self.offset))
            for i,(box,fn) in enumerate(self.buttons):
                if box.collidepoint(pos):
                    self.selected=i
                    if e.type==pg.MOUSEBUTTONDOWN and e.button==1:fn()
                    break
    def update(self,dt):
        if self.scene=='play':
            self.cooldown-=dt
            if self.cooldown<=0:
                keys=pg.key.get_pressed()
                for k,direction in DIRECTIONS.items():
                    if keys[k]:
                        self.game.move(*direction);self.cooldown=.115;break
            self.game.update(dt)
            if self.game.outcome:self.finish()
        elif self.scene=='intro':
            self.slide_time+=dt
            if self.autoplay and self.slide_time>=PERIOD:
                if self.slide<len(TOPICS)-1:self.step(1)
                else:self.autoplay=False
        elif self.scene=='replay':self.replaytime+=dt
        self.score.update(self.scene,self.game,self.run['outcome'] if self.run else None,dt)
    def loop(self):
        clock=pg.time.Clock()
        while self.running:
            dt=min(clock.tick(60)/1000,.1)
            self.draw()
            for e in pg.event.get():self.event(e)
            self.update(dt)
            pg.display.flip()
        pg.quit()

DIRECTIONS={pg.K_RIGHT:(1,0),pg.K_d:(1,0),pg.K_LEFT:(-1,0),pg.K_a:(-1,0),pg.K_UP:(0,-1),pg.K_w:(0,-1),pg.K_DOWN:(0,1),pg.K_s:(0,1)}
