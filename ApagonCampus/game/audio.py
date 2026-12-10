"""Two synchronized gameplay layers crossfade as the drone approaches."""
import pygame as pg
from data.storage import ROOT

class Score:
    def __init__(self):
        self.mode=None
        self.muted=False
        self.available=False
        self.mix=0.
        self.danger=False
        try:
            if not pg.mixer.get_init(): pg.mixer.init()
            self.clips={n:pg.mixer.Sound(ROOT/'assets'/'music'/(n+'.ogg')) for n in ('intro','ambient','alert','loss','power','latch','victory','rotor')}
            self.channels=[pg.mixer.Channel(i) for i in range(3)]
            self.fx=pg.mixer.Channel(3)
            self.rotor=pg.mixer.Channel(4)
            self.tracked=None
            self.available=True
        except (pg.error,OSError):
            pass

    def update(self,scene,game,outcome,dt):
        if not self.available:return
        paused=scene in ('pause','confirm')
        mode='play' if scene=='play' or paused else (('loss' if outcome=='lost' else 'victory') if scene=='result' else 'intro')
        base,alert,theme=self.channels
        if mode!=self.mode:
            for channel in self.channels:channel.stop()
            self.fx.stop()
            self.rotor.stop()
            self.tracked=None
            self.mode=mode
            self.mix=0.
            self.danger=False
            if mode=='play':
                base.set_volume(0);alert.set_volume(0)
                self.rotor.set_volume(0)
                self.rotor.play(self.clips['rotor'],-1)
                base.play(self.clips['ambient'],-1)
                alert.play(self.clips['alert'],-1)
            else:
                theme.set_volume(0 if self.muted else .8)
                theme.play(self.clips[mode],0 if mode in ('victory','loss') else -1,fade_ms=150)
        if mode=='play' and game:
            distance=sum(abs(a-b) for a,b in zip(game.player,game.drone))
            state=(len(game.active),frozenset(game.closed))
            if self.tracked and state!=self.tracked and not paused and not self.muted:
                self.fx.set_volume(.65)
                self.fx.play(self.clips['power' if state[0]!=self.tracked[0] else 'latch'])
            self.tracked=state
            strength=0 if paused or self.muted else max(0,1-distance/10)*.78
            pan=max(-1,min(1,(game.drone[0]-game.player[0])/6))
            self.rotor.set_volume(strength*(1-max(0,pan)*.75),strength*(1+min(0,pan)*.75))
            if distance<=5:self.danger=True
            elif distance>=7:self.danger=False
            delta=min(1.,dt*2.8)
            self.mix+=(float(self.danger)-self.mix)*delta
        volume=0 if self.muted else (.3 if paused else .8)
        base.set_volume(volume*(1-self.mix))
        alert.set_volume(volume*self.mix)
        theme.set_volume(volume)
        self.fx.set_volume(0 if self.muted or paused else .65)
