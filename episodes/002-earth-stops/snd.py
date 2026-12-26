import numpy as np,soundfile as sf,json
from r import B,A,E_,LN,T
SR=48000;N=int(T*SR);m=np.zeros(N+SR*3);fx=np.zeros(N+SR*3);rng=np.random.default_rng(1)
def add(b,t,x,g=1):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:len(b)-i];b[i:i+len(x)]+=x*g
tt=lambda d:np.arange(int(d*SR))/SR
def pl(f,d=.5):
    t=tt(d);return(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*12)+.15*np.sin(8*np.pi*f*t)*np.exp(-t*25))*np.exp(-t*7)*np.minimum(1,t*400)
def sw(f0,f1,d,k=6):
    t=tt(d);f=f0*(f1/f0)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*k/d*.5)*np.minimum(1,t*300)*np.minimum(1,(d-t)*200)
def ns(d,lo,hi):
    n=rng.standard_normal(int(d*SR));F=np.fft.rfft(n);q=np.fft.rfftfreq(len(n),1/SR);F[(q<lo)|(q>hi)]=0;n=np.fft.irfft(F,len(n));return n/np.abs(n).max()
hz=lambda n:440*2**((n-69)/12)
# 80 beats fill the whole length exactly, so the loop is seamless
nb=80;be=T/nb;ch=[(48,[72,76,79,76]),(45,[72,76,81,76]),(41,[69,72,77,72]),(43,[71,74,79,74])]
for b in range(nb):
    r,n=ch[(b//4)%4];t=b*be
    for h in(0,1):
        k=(b*2+h)%8
        if k in(0,1,3,4,6,7):add(m,t+h*be/2,pl(hz(n[(b*2+h)%4]),.35),.15)
    x=tt(.3);add(m,t+(be/2 if b%2 else 0),np.sin(2*np.pi*hz(r-(0 if b%4<3 else 5))*x)*np.exp(-x*8)*np.minimum(1,x*200),.4)
    if b%2==0:add(m,t,sw(140,45,.18),.5)
    else:add(m,t,ns(.08,1500,9000)*np.exp(-tt(.08)*50),.17)
    add(m,t+be/2,ns(.03,6000,15000)*np.exp(-tt(.03)*110),.08)
for b in B[1:]:
    if b<T:d=.34;x=tt(d);add(fx,b-.2,ns(d,500,6000)*np.sin(np.pi*x/d)**2,.3)
P=lambda t,f=500,g=.3:add(fx,t,sw(f,f*2,.09),g)
def wind(t,d,g,lo=250,hi=2600):x=tt(d);add(fx,t,ns(d,lo,hi)*np.sin(np.pi*x/d)**.6*(.75+.25*np.sin(2*np.pi*2.3*x)),g)
x=tt(.42);add(fx,0,np.sin(2*np.pi*(240*x+260*x*x))*.5*np.minimum(1,x*100),.22)            # spinning up
add(fx,.42,sw(900,120,.4,3),.35);add(fx,.44,sw(150,38,.4),1.);add(fx,.44,ns(.14,200,3500)*np.exp(-tt(.14)*30),.4)
P(A(1)+.02);P(B[1]+.05);add(fx,B[1]+.95,sw(250,1100,.35,2),.35);wind(B[1]+.95,.8,.2)
P(B[2]+.12,350);D=E_(3)-A(3)-.1;x=tt(D);add(fx,A(3)+.2,np.sin(2*np.pi*(70*x+115/D*x*x))*np.minimum(1,x)*np.minimum(1,(D-x)*6),.13)   # engine rise
P(A(4),700)
wind(B[3],B[4]-B[3],.3,300,4000);add(fx,B[3]+.12,sw(130,32,.6),1.);add(fx,B[3]+.12,ns(.4,80,1500)*np.exp(-tt(.4)*9),.5)     # sonic boom
wind(B[4],B[5]-B[4],.17,1500,8000);
for q,w in((.15,.14),(.38,.34)):x=tt(w);add(fx,B[4]+q,(np.sign(np.sin(2*np.pi*392*x))+np.sign(np.sin(2*np.pi*494*x)))*np.minimum(1,x*90)*np.minimum(1,(w-x)*40),.045)   # taxi horn
P(A(6)+1.3);wind(B[5],B[6]-B[5],.32,200,2200);P(A(8)+.1,350);add(fx,A(8)+.6,sw(300,1300,.45,1),.25)
x=tt(B[7]-B[6]);d=x[-1];add(fx,B[6],ns(B[7]-B[6],60,1300)[:len(x)]*(x/d)**1.5*np.minimum(1,(d-x)*12),.6)       # wave
for i,f in enumerate((1047,1319,1568,2093)):add(fx,B[7]+.1+i*.09,pl(f,1.1),.17)
P(A(11)+.4);x=tt(.8);add(fx,B[8]+.05,np.sin(2*np.pi*(150*x+190*x*x))*np.minimum(1,x*20)*np.minimum(1,(.8-x)*10),.16);P(B[8]+.05)
x=tt(1.);add(fx,A(13)+.3,ns(1.,300,1800)*np.sin(np.pi*x)**2,.14)
x=tt(T-A(14));add(fx,A(14),np.sin(2*np.pi*(110*x+80*x*x))*(x/x[-1]),.16)
v,sr=sf.read('voice.wav');v=np.interp(np.arange(N)/SR,np.arange(len(v))/sr,v)
en=np.convolve(np.abs(v)[::480],np.ones(25)/25,'same');en=np.interp(np.arange(N),np.arange(len(en))*480,en);dk=1-.5*np.clip(en/.08,0,1)
m[:SR*3]+=m[N:N+SR*3]
o=v*1.0+m[:N]*.42*dk+fx[:N]*.5;o/=np.abs(o).max()*1.05;sf.write('mix.wav',np.stack([o,o],1),SR)
