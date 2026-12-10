"""Animated controls guide. Diagrams use the game's actual character sprites."""
import math
import pygame as pg
from screens.art import player, drone, TEAL, ICE, ORANGE, DIM, PANEL

TOPICS=('move','generator','doorway','danger','escape')
PERIOD=5.0

def position(points, progress):
    progress=max(0,min(progress,1))*(len(points)-1)
    i=min(int(progress),len(points)-2)
    f=progress-i
    return tuple(round(a+(b-a)*f) for a,b in zip(points[i],points[i+1]))

def draw_guide(app):
    s=app.canvas
    index=app.slide
    topic=TOPICS[index]
    phase=(app.slide_time%PERIOD)/PERIOD
    app.text(app.t('guide'),42,66,18,TEAL)
    app.text(app.t('guide_'+topic),42,95,36)
    app.text(f'{index+1} / {len(TOPICS)}',849,96,27,DIM)
    for i in range(len(TOPICS)):
        pg.draw.rect(s,TEAL if i<=index else '#344b60',(42+i*180,151,170,4))
    app.text(app.t('tip_'+topic),42,171,21,ICE)
    # Draw large pixel-art demos in an isolated, scaled scene.
    stage=pg.Surface((448,109))
    stage.fill('#142638')
    for y in range(4):
        for x in range(16):
            pg.draw.rect(stage,'#21394b' if (x+y)%2 else '#263e50',(x*28,y*28,27,27))
    def machine(x,y,label,on):
        c=TEAL if on else '#efb568'
        pg.draw.rect(stage,'#101e2b',(x-13,y-13,26,27),border_radius=3)
        pg.draw.rect(stage,c,(x-13,y-13,26,27),2,border_radius=3)
        letter=app.fonts[18].render(label,True,c)
        stage.blit(letter,letter.get_rect(center=(x,y)))
    def route(points,color):
        pg.draw.lines(stage,color,False,points,2)
    key=''
    if index==0:
        points=[(76,76),(144,76),(212,76),(212,48),(212,20),(280,20),(348,20)]
        route(points,'#567d84')
        p=position(points,(phase-.08)/.78)
        player(stage,*p)
        key='W / ↑' if .34<phase<.60 else 'D / →'
    elif index==1:
        p=position([(87,62),(194,62)],(phase-.04)/.34)
        on=phase>.49
        route([(220,62),(260,62),(280,40),(340,40)],TEAL if on else '#546268')
        machine(220,62,'+' if on else 'G',on)
        if on:
            pg.draw.circle(stage,TEAL,(220,62),15+int(24*((phase-.49)*3%1)),1)
        player(stage,*p)
        key='E' if .35<phase else 'D / →'
        stage.blit(app.fonts[18].render('1 / 3' if on else '0 / 3',True,ICE),(346,25))
    elif index==2:
        # Two corridors share crossings at either end. Closing the gate forces a detour.
        pg.draw.rect(stage,'#101d2a',(133,39,165,33))
        pg.draw.rect(stage,'#42556a',(133,39,165,33),2)
        closed=phase>.40
        p=position([(184,24),(245,24)],phase/.32)
        for j in range(4):
            pg.draw.rect(stage,ORANGE,(207+j*4,11,2,23 if closed else 4))
        points=[(94,24),(94,85),(304,85),(304,24),(265,24)]
        if closed:route(points,'#a76e51')
        d=position(points,(phase-.43)/.59)
        drone(stage,*d,app.slide_time)
        player(stage,*p)
        key='E' if phase>.32 else 'D / →'
    elif index==3:
        p=position([(190,59),(310,59),(350,59)],(phase-.46)/.47)
        d=position([(55,59),(121,59),(153,59)],phase/.52)
        near=abs(p[0]-d[0])<110
        for r in (18,27,36):
            pg.draw.circle(stage,ORANGE if near else '#44586a',d,r,1)
        drone(stage,*d,app.slide_time)
        player(stage,*p)
        key='D / →'
    else:
        on=phase>.29
        machine(118,59,'+' if on else 'G',on)
        p=position([(145,59),(329,59)],(phase-.40)/.46)
        machine(335,59,'E',on)
        if on:route([(152,71),(317,71)],'#5c9c8f')
        player(stage,*p)
        stage.blit(app.fonts[18].render('3 / 3' if on else '2 / 3',True,TEAL),(55,14))
        key='E' if phase<.4 else 'D / →'
    s.blit(pg.transform.scale2x(stage),(42,219))
    app.text(app.t('demo_keys')+'   '+key,44,454,21,TEAL)
    if app.autoplay:
        pg.draw.rect(s,'#334957',(620,472,275,3))
        pg.draw.rect(s,TEAL,(620,472,int(275*min(1,app.slide_time/PERIOD)),3))
    # Primary action first for keyboard focus.
    app.action('start' if index==len(TOPICS)-1 else 'next',238,513,204,app.begin if index==len(TOPICS)-1 else lambda:app.step(1))
    if index:app.action('prev',42,513,180,lambda:app.step(-1))
    else:app.go('back',42,513,180,'menu')
    app.action('manual_mode' if app.autoplay else 'auto_mode',455,513,210,app.toggle_auto)
    if index<len(TOPICS)-1:app.action('skip_guide',680,513,255,app.begin)
    app.text(app.t('guide_nav'),43,570,15,DIM)
