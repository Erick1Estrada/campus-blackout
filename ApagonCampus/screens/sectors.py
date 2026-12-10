"""Campus materials, functional lighting and proximity display."""
from functools import lru_cache
import math
import pygame as pg
from game.campus import PLAN

TILE=39
ORIGIN=(30,74)
CIRCUITS=((3,2),(11,1),(14,8))
def sector(x,y):
    return 0 if x<7 and y<7 else (1 if y<7 else 2)

@lru_cache(maxsize=2)
def architecture():
    surface=pg.Surface((19*TILE,12*TILE))
    for y,row in enumerate(PLAN):
        for x,c in enumerate(row):
            box=pg.Rect(x*TILE,y*TILE,TILE,TILE)
            tile=surface.subsurface(box)
            zone=sector(x,y)
            shade=(x+y)%2
            floors=[[(42,44,56),(46,48,59)],[(30,49,67),(32,52,71)],[(33,53,52),(36,57,54)]]
            tile.fill(floors[zone][shade])
            if c!='#':
                pg.draw.line(tile,'#172a33',(0,38),(38,38))
                if zone==0:
                    for k in (10,24):pg.draw.line(tile,'#37333f',(0,k),(38,k))
                    for k in range(3):pg.draw.line(tile,'#504755',((x*11+k*13)%36,4+k*11),((x*11+k*13)%36+3,4+k*11))
                elif zone==1:
                    pg.draw.lines(tile,'#344c65',False,[(4,0),(4,12),(9,17),(9,38)])
                    for i in (3,33):pg.draw.circle(tile,'#67808e',(i,34),1)
                else:
                    pg.draw.lines(tile,'#425d56',False,[(0,4),(12,4),(17,0)])
                    if (x*3+y)%5==0:
                        for k in range(4):pg.draw.ellipse(tile,'#546b54',(5+k*6,28-(k%2)*4,5,2))
                continue
            tile.fill('#263644')
            pg.draw.rect(tile,'#172735',(2,4,35,31))
            pg.draw.line(tile,'#77878a',(0,1),(38,1),2)
            if zone==0:
                # Individual books in two timber shelves.
                books=['#84614f','#526b72','#996f5c','#677581','#897952']
                for h in (6,20):
                    for i in range(7):
                        n=(x*5+y+i*7+h)%len(books);height=7+(i+x)%4
                        pg.draw.rect(tile,books[n],(3+i*5,h+10-height,4,height))
                        pg.draw.line(tile,'#b1a084',(3+i*5,h+8),(5+i*5,h+8))
                    pg.draw.rect(tile,'#8b715e',(1,h+11,37,2))
            elif zone==1:
                pg.draw.rect(tile,'#586c7c',(3,5,32,23))
                pg.draw.rect(tile,'#172e3a',(5,7,28,17))
                for k in range(4):
                    pg.draw.line(tile,'#548d90',(8,9+k*3),(11+(x+y+k*7)%18,9+k*3))
                for i in range(7):pg.draw.line(tile,'#798797',(4+i*5,31),(6+i*5,31))
            else:
                for j in (7,27):
                    pg.draw.line(tile,'#758a83',(j,3),(j,34),4)
                    pg.draw.line(tile,'#3d5655',(j+2,3),(j+2,34))
                for i in range(9):
                    a=(x*11+y*5+i*7)%31;b=(i*5+x)%27
                    pg.draw.ellipse(tile,['#344e45','#50735a','#698568'][i%3],(a,b,8,5))
    return surface

def power(s,g,t,font):
    for i,(x,y) in enumerate(CIRCUITS):
        ox,oy=ORIGIN;cx=ox+x*TILE+19;cy=oy+y*TILE+19
        on=(x,y) in g.active
        color='#79f1c8' if on else '#ffc06f'
        # Each generator feeds its own overhead circuit.
        anchor=ox+(1 if i==0 else (9 if i==1 else 17))*TILE+19
        end=oy+(1 if i!=2 else 10)*TILE+19
        path=[(cx,cy),(cx,end),(anchor,end)]
        pg.draw.lines(s,'#16272e',False,path,6)
        pg.draw.lines(s,'#538a78' if on else '#4b4d48',False,path,2)
        if on:
            progress=(t*.85+i)%1
            for a,b in zip(path,path[1:]):
                pg.draw.circle(s,color,(int(a[0]+(b[0]-a[0])*progress),int(a[1]+(b[1]-a[1])*progress)),2)
        pg.draw.rect(s,'#11242d',(cx-15,cy-14,30,29),border_radius=4)
        pg.draw.rect(s,color,(cx-15,cy-14,30,29),2,border_radius=4)
        s.blit(font.render('+' if on else 'G',True,color),(cx-6,cy-14))
        for k in range(3):pg.draw.rect(s,color if (on or k==int(t*3)%3) else '#49544e',(cx-9+7*k,cy+9,4,2))
        if on:
            when=g.activation_time.get((x,y),-10)
            age=g.seconds-when
            if 0<=age<.85:pg.draw.circle(s,color,(cx,cy),int(17+39*age),1)

def radar(s,g,t):
    x,y=861,452
    pane=pg.Rect(x-73,y-54,146,108)
    pg.draw.rect(s,'#102331',pane,border_radius=7)
    for r in (15,32,46):pg.draw.circle(s,'#2f565c',(x,y),r,1)
    pg.draw.line(s,'#26474e',(x-53,y),(x+53,y))
    pg.draw.line(s,'#26474e',(x,y-48),(x,y+48))
    pg.draw.line(s,'#457e76',(x,y),(x+int(46*math.cos(t)),y+int(46*math.sin(t))))
    dx=g.drone[0]-g.player[0];dy=g.drone[1]-g.player[1]
    factor=min(5,44/max(1,math.hypot(dx,dy)))
    p=(x+int(dx*factor),y+int(dy*factor))
    pg.draw.circle(s,'#fc9e68',p,4);pg.draw.circle(s,'#76ead4',(x,y),3)

def beam(s,g):
    x,y=g.player
    dx,dy=g.facing
    dist=13
    grid=g.grid()
    while dist<85:
        px=x+(19+dx*dist)//TILE
        py=y+(19+dy*dist)//TILE
        if grid[py][px]=='#':break
        dist+=4
    tile=pg.Surface((190,190),pg.SRCALPHA)
    for fraction,alpha in [(1,17),(.7,23),(.37,27)]:
        spread=int(dist*.26*fraction)
        tip=(95+dist*dx,95+dist*dy)
        pg.draw.polygon(tile,(253,232,155,alpha),[(95,95),(tip[0]+dy*spread,tip[1]-dx*spread),(tip[0]-dy*spread,tip[1]+dx*spread)])
    s.blit(tile,(ORIGIN[0]+x*TILE+19-95,ORIGIN[1]+y*TILE+19-95))
