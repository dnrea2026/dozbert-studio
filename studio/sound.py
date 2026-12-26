"""Music and effects, all synthesised, so nothing is copyrighted.
In an episode folder: from sound import *; X=Mix(T); X.music(...); X.cuts(B); X.fx(t, sound, gain); X.finish()
Sounds: pl(freq,dur) pluck, sw(f0,f1,dur,decay) sweep, ns(dur,lo,hi) filtered noise, hz(midi note)."""
import numpy as np,soundfile as sf
SR=48000;rng=np.random.default_rng(1)
tt=lambda d:np.arange(int(d*SR))/SR
def pl(f,d=.5):
    t=tt(d);return(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*12)+.15*np.sin(8*np.pi*f*t)*np.exp(-t*25))*np.exp(-t*7)*np.minimum(1,t*400)
def sw(f0,f1,d,k=6):
    t=tt(d);f=f0*(f1/f0)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*k/d*.5)*np.minimum(1,t*300)*np.minimum(1,(d-t)*200)
def ns(d,lo,hi):
    n=rng.standard_normal(int(d*SR));F=np.fft.rfft(n);q=np.fft.rfftfreq(len(n),1/SR);F[(q<lo)|(q>hi)]=0;n=np.fft.irfft(F,len(n));return n/np.abs(n).max()
hz=lambda n:440*2**((n-69)/12)
MINOR=[(45,[69,72,76,72]),(41,[69,72,77,72]),(43,[67,71,74,71]),(40,[68,71,76,74])]
MAJOR=[(48,[72,76,79,76]),(45,[72,76,81,76]),(41,[69,72,77,72]),(43,[71,74,79,74])]
class Mix:
    def __init__(s,T):s.T=T;s.N=int(T*SR);s.m=np.zeros(s.N+SR*3);s.f=np.zeros(s.N+SR*3)
    def _add(s,b,t,x,g):
        i=int(t*SR)
        if i<0:x=x[-i:];i=0
        x=x[:len(b)-i];b[i:i+len(x)]+=x*g
    def fx(s,t,x,g=.3):s._add(s.f,t,x,g)
    def pop(s,t,f=500,g=.3):s.fx(t,sw(f,f*2,.09),g)
    def hit(s,t,g=1.):s.fx(t,sw(150,38,.4),g);s.fx(t,ns(.12,200,3200)*np.exp(-tt(.12)*35),g*.4)
    def whoosh(s,t,d=.34,g=.3,lo=500,hi=6000):s.fx(t,ns(d,lo,hi)*np.sin(np.pi*tt(d)/d)**2,g)
    def wind(s,t,d,g=.25,lo=250,hi=2600):x=tt(d);s.fx(t,ns(d,lo,hi)*np.sin(np.pi*x/d)**.6*(.75+.25*np.sin(2*np.pi*2.3*x)),g)
    def cuts(s,B):
        for b in B[1:]:
            if b<s.T:s.whoosh(b-.2)
    def music(s,chords=MAJOR,bpm=145,skip=(2,5),off=True):
        """Beats are rounded to whole groups of 16, so the end meets the start. Change chords, bpm and skip every episode."""
        nb=max(16,round(s.T*bpm/60/16)*16);be=s.T/nb
        for b in range(nb):
            r,n=chords[(b//4)%len(chords)];t=b*be
            for h in(0,1):
                k=(b*2+h)%8
                if k not in skip:s._add(s.m,t+h*be/2,pl(hz(n[(b*2+h)%len(n)]),.4),.15)
            x=tt(.35);s._add(s.m,t+(be/2 if b%2 and off else 0),np.sin(2*np.pi*hz(r)*x)*np.exp(-x*7)*np.minimum(1,x*200),.4)
            if b%2==0:s._add(s.m,t,sw(140,45,.18),.5)
            else:s._add(s.m,t,ns(.08,1500,9000)*np.exp(-tt(.08)*50),.17)
            s._add(s.m,t+be/2,ns(.03,6000,15000)*np.exp(-tt(.03)*110),.08)
    def finish(s,voice='voice.wav'):
        N=s.N;v,sr=sf.read(voice);v=np.interp(np.arange(N)/SR,np.arange(len(v))/sr,v)
        e=np.convolve(np.abs(v)[::480],np.ones(25)/25,'same');e=np.interp(np.arange(N),np.arange(len(e))*480,e);dk=1-.5*np.clip(e/.08,0,1)
        s.m[:SR*3]+=s.m[N:N+SR*3];o=v+s.m[:N]*.42*dk+s.f[:N]*.5;o/=np.abs(o).max()*1.05;sf.write('mix.wav',np.stack([o,o],1),SR)
