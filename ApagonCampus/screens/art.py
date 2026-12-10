import math
from functools import lru_cache
import pygame as pg

BG='#0b1526'
PANEL='#172c40'
TEAL='#68ead9'
ICE='#eef8ec'
DIM='#a4bdcb'
ORANGE='#ff9c59'
def rect(s,c,r): pg.draw.rect(s,c,r)
def drone(s,x,y,t,scale=1):
    a=scale
    for side in [-1,1]:
        rect(s,'#547184',(x+side*10*a-4*a,y-4*a,8*a,4*a))
        pg.draw.line(s,ICE,(x+side*10*a-5*a,y-6*a),(x+side*10*a+int((4+2*math.sin(t*25))*a),y-6*a),max(1,a))
    rect(s,'#803b30',(x-7*a,y-5*a,14*a,10*a))
    rect(s,ORANGE,(x-5*a,y-2*a,10*a,3*a))
def player(s,x,y):
    rect(s,'#08121b',(x-8,y+5,17,7))
    rect(s,'#287b80',(x-7,y-3,14,12))
    rect(s,'#102331',(x-7,y+8,5,4))
    rect(s,'#102331',(x+2,y+8,5,4))
    rect(s,'#dfb486',(x-4,y-8,9,7))
    rect(s,TEAL,(x-6,y-12,12,6))
    rect(s,'#b2f1dc',(x-6,y-12,8,2))
    rect(s,'#bc8d57',(x-9,y-2,4,8))
    rect(s,ICE,(x+6,y,4,3))
    rect(s,ICE,(x-1,y-7,7,3))
@lru_cache(maxsize=8)
def panorama(w,h):
    # Draw at half resolution for crisp, consistent pixel edges.
    w,h=w//2,h//2
    scene=pg.Surface((w,h))
    for y in range(h):
        f=y/h
        pg.draw.line(scene,(int(12+72*f),int(22+55*f),int(49+43*f)),(0,y),(w,y))
    for i in range(66):
        x,y=(i*83+7)%w,(i*i*19+5)%max(1,h//2)
        rect(scene,'#98c9ca',(x,y,1+(i%12==0),1))
    moon=(int(w*.77),int(h*.24))
    for r,c in [(18,'#636987'),(15,'#b9b7bb'),(13,'#eae0cf')]:pg.draw.circle(scene,c,moon,r)
    for dx,dy,r in [(-4,4,3),(5,-3,2),(2,8,1)]:pg.draw.circle(scene,'#c5c4bc',(moon[0]+dx,moon[1]+dy),r)
    for layer,color in [(0,'#43445e'),(1,'#293950')]:
        ridge=[(x,int(h*(.54+.11*layer)+12*math.sin(x*.043+layer)+6*math.sin(x*.12))) for x in range(0,w+5,3)]
        pg.draw.polygon(scene,color,[(0,h),*ridge,(w,h)])
    floor=h-20
    for i in range(7):
        x=i*37-9; y=int(h*.69)+i%3*6
        rect(scene,'#13283b',(x,y,35,floor-y))
        rect(scene,'#65818a',(x,y,35,2))
        for j in range(4):
            for k in range(2):rect(scene,'#d4a96a' if (i+j+k)%4==0 else '#315264',(x+j*8+3,y+5+k*9,4,5))
    # Observatory dome, ribs and telescope slit.
    x=int(w*.67);y=int(h*.65);radius=23
    pg.draw.circle(scene,'#233c51',(x,y),radius)
    pg.draw.arc(scene,'#8cacb5',(x-radius,y-radius,2*radius,2*radius),0,math.pi,2)
    pg.draw.arc(scene,'#577c8a',(x-11,y-radius,22,2*radius),0,math.pi,2)
    rect(scene,'#0e2030',(x-26,y,52,floor-y))
    rect(scene,'#73afa9',(x-27,y,54,2))
    for j in range(6):rect(scene,'#436370',(x-21+j*8,y+6,4,8))
    # Concrete entrance with illuminated canopy and wide windows.
    x=12;y=int(h*.75)
    rect(scene,'#0c1d2c',(x,y,73,floor-y))
    rect(scene,'#386271',(x-4,y-4,81,5))
    rect(scene,'#85e8cd',(x-4,y,81,1))
    for i in range(5):
        rect(scene,'#293e4d',(x+4+i*13,y+6,10,15))
        rect(scene,'#b38f64' if i%2 else '#60928e',(x+5+i*13,y+7,8,7))
    rect(scene,'#182d3a',(0,floor,w,20))
    for i in range(42):
        rect(scene,'#36505c',((i*41)%w,floor+(i*13)%20,3+i%6,1))
    return pg.transform.scale2x(scene)

def skyline(s,area,t):
    x,y,w,h=area
    s.blit(panorama(w,h),(x,y))
    clip=s.get_clip()
    s.set_clip(area)
    ground=y+h-40
    px=x+45
    pg.draw.polygon(s,'#56716b',[(px+4,ground-8),(px+104,ground-21),(px+104,ground+2)])
    player(s,px,ground-6)
    dx=x+w//2+int(math.sin(t*.55)*w*.28)
    dy=y+int(h*.43)+int(math.sin(t*2)*5)
    pg.draw.line(s,'#846253',(dx,dy+8),(dx+int(24*math.sin(t)),dy+38))
    drone(s,dx,dy,t,2)
    s.set_clip(clip)

def board(s,g,t,font):
    tile=39;ox=30;oy=74
    from screens.sectors import architecture, power, beam
    s.blit(architecture(),(ox,oy))
    power(s,g,t,font)
    ex,ey=g.exit
    a,b=ox+ex*tile,oy+ey*tile
    light=TEAL if g.active==g.generators else '#dbb175'
    rect(s,'#10212c',(a+3,b+2,33,34))
    pg.draw.rect(s,light,(a+4,b+3,30,32),2)
    s.blit(font.render('E',True,light),(a+11,b+3))
    a,b=ox+6*tile,oy+3*tile
    for j in range(4):rect(s,ORANGE,(a+4+j*8,b+4,4,30 if (6,3) in g.closed else 5))
    beam(s,g)
    def center(pos):return ox+pos[0]*tile+19,oy+pos[1]*tile+19
    for pos,col in [(g.player,(70,187,179)),(g.drone,(235,106,52))]:
        cx,cy=center(pos)
        glow=pg.Surface((98,98),pg.SRCALPHA)
        for rr in range(46,5,-5):
            pg.draw.circle(glow,(*col,4+(46-rr)//2),(49,49),rr)
        s.blit(glow,(cx-49,cy-49))
    player(s,*center(g.player))
    drone(s,*center(g.drone),t)

@lru_cache(maxsize=4)
def key_art(w,h,shade):
    from data.storage import ROOT
    img=pg.image.load(ROOT/'assets'/'art'/'campus.jpg').convert()
    iw,ih=img.get_size()
    scale=max(w/iw,h/ih)
    img=pg.transform.smoothscale(img,(math.ceil(iw*scale),math.ceil(ih*scale)))
    result=pg.Surface((w,h))
    result.blit(img,(-(img.get_width()-w)//2,-(img.get_height()-h)//2))
    if shade:
        overlay=pg.Surface((w,h),pg.SRCALPHA)
        for x in range(w):
            alpha=int(203*max(0,1-x/(w*.66))**.65)
            pg.draw.line(overlay,(7,17,31,alpha),(x,0),(x,h))
        result.blit(overlay,(0,0))
    return result

def cinematic(s,area,t,shade=True):
    x,y,w,h=area
    s.blit(key_art(w,h,shade),(x,y))
    for i in range(18):
        px=int((i*83+t*(2+i%4))%w)
        py=int((i*i*31-t*(2+i%3)+3*math.sin(t+i))%h)
        if px>w*.46:
            light=75+int(25*math.sin(t*1.3+i))
            pg.draw.circle(s,(light+20,light+25,light+18),(x+px,y+py),1)
