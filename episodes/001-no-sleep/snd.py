import numpy as np,soundfile as sf,json
from r import B,A,LN,T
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
# 16 bars-of-4 fill the whole length exactly, so the loop is seamless
be=T/64;ch=[(45,[69,72,76,72]),(41,[69,72,77,72]),(43,[67,71,74,71]),(40,[68,71,76,74])]
for b in range(64):
    r,n=ch[(b//4)%4];t=b*be
    for h in(0,1):
        if (b*2+h)%8 not in(3,):add(m,t+h*be/2,pl(hz(n[(b*2+h)%4]+(12 if(b*2+h)%8==6 else 0))),.16)
    if b%2==0:x=tt(.45);add(m,t,np.sin(2*np.pi*hz(r)*x)*np.exp(-x*5)*np.minimum(1,x*200),.42);add(m,t,sw(130,45,.2),.5)
    else:add(m,t,ns(.09,1500,9000)*np.exp(-tt(.09)*45),.16)
    add(m,t+be/2,ns(.04,6000,15000)*np.exp(-tt(.04)*90),.07)
for b in B[1:8]:
    d=.34;x=tt(d);add(fx,b-.2,ns(d,500,6000)*np.sin(np.pi*x/d)**2,.3)
P=lambda t,f=500,g=.3:add(fx,t,sw(f,f*2,.09),g)
add(fx,0,sw(220,60,.5,8),.6)
for i in(1,2,3,4):P(B[i]+.04)
P(A(1)+.35,350);add(fx,A(2)+1.15,sw(700,160,.45,3),.3)
for i in range(3):P(A(4)+.75+i*.42,380+60*i,.25);add(fx,A(4)+1.5+i*.42,sw(600,250,.18),.22)
for i,d in enumerate((0,.22,.5,.7,.9,1.05)):P(A(6)+d,300+70*i,.28)
x=tt(1.6);add(fx,A(6)+.05,np.sin(2*np.pi*(110*x+3*np.sin(2*np.pi*5*x)/6))*np.sin(np.pi*x/1.6),.16)
add(fx,A(6)+1.72,sw(300,50,.3),.5)
for q in(.55,1.15,1.55,1.95,2.35):add(fx,A(8)+q,ns(.05,1800,7000)*np.exp(-tt(.05)*60),.3)
add(fx,A(9)+.25,ns(.05,1800,7000)*np.exp(-tt(.05)*60),.3)
for i in range(3):add(fx,A(9)+1.1+i*.42,sw(520,500,.13,2),.14)
P(B[5]+.12,300,.3);a=A(11);t=a+.2
while t<LN[11]['b']-.3:
    add(fx,t,ns(.02,2500,8000)*np.exp(-tt(.02)*200),.3);t+=max(.06,.3-.05*(t-a))
add(fx,LN[11]['b']-.3,pl(1318,.9),.3)
x=tt(1.1);add(fx,A(12)+.6,ns(1.1,90,500)*np.sin(np.pi*x/1.1)**2*(.6+.4*np.sin(2*np.pi*24*x)),.22);P(B[6]+.77,500,.25)
add(fx,B[7]+1.12,sw(160,40,.3),1.);add(fx,B[7]+1.12,ns(.1,200,3000)*np.exp(-tt(.1)*50),.4);P(B[7]+1.92,450,.3)
d=.62;x=tt(d);add(fx,T-d,ns(d,300,5000)*(x/d)**2,.28)
v,sr=sf.read('voice.wav');v=np.interp(np.arange(N)/SR,np.arange(len(v))/sr,v)
en=np.convolve(np.abs(v)[::480],np.ones(25)/25,'same');en=np.interp(np.arange(N),np.arange(len(en))*480,en);dk=1-.5*np.clip(en/.08,0,1)
m[:SR*3]+=m[N:N+SR*3]
o=v*1.0+m[:N]*.42*dk+fx[:N]*.5;o/=np.abs(o).max()*1.05;sf.write('mix.wav',np.stack([o,o],1),SR)
