"""Score and effects for LIGHTS OUT, all synthesised here. Events come from film.EV."""
import numpy as np,soundfile as sf
from film import S,EV
SR=48000;rng=np.random.default_rng(4);B=[0]
for d,_ in S:B.append(B[-1]+d)
T=B[-1];N=int(T*SR);mus=np.zeros(N+SR*6);fx=np.zeros(N+SR*6);dry=np.zeros(N+SR*6)
tt=lambda d:np.arange(int(d*SR))/SR;hz=lambda n:440*2**((n-69)/12);pi=np.pi
def add(b,t,x,g=1.):
    i=int(t*SR);x=x[max(0,-i):];i=max(i,0);x=x[:len(b)-i];b[i:i+len(x)]+=x*g
def env(t,a,d,r=.05):return np.minimum(1,t/max(a,1e-4))*np.exp(-t*d)*np.minimum(1,np.maximum(0,(t[-1]-t)/r))
def cel(n,d=1.6):f=hz(n);t=tt(d);return(np.sin(2*pi*f*t)+.4*np.sin(2*pi*f*3*t)*np.exp(-t*9)+.22*np.sin(2*pi*f*5.4*t)*np.exp(-t*16))*env(t,.002,3.2)
def piz(n,d=.4):
    f=hz(n);t=tt(d);return sum(np.sin(2*pi*f*k*t)/k*np.exp(-t*(7+4*k)) for k in range(1,7))*env(t,.002,2)
def bas(n,d=.5):f=hz(n);t=tt(d);return(np.sin(2*pi*f*t)+.5*np.sin(4*pi*f*t)*np.exp(-t*8)+.25*np.sin(6*pi*f*t)*np.exp(-t*12))*env(t,.004,5)
def pad(ns,d,a=.6,br=5):
    t=tt(d);o=np.zeros(len(t))
    for n in ns:
        for dt in(-.05,.04):f=hz(n+dt);o+=sum(np.sin(2*pi*f*k*t+k*n)/k**1.7 for k in range(1,br))
    return o/len(ns)*np.minimum(1,t/a)*np.minimum(1,(t[-1]-t)/min(a*1.4,d*.45))
def flt(n,d):f=hz(n);t=tt(d);v=1+.006*np.sin(2*pi*5.4*t)*np.minimum(1,t*3);ph=2*pi*np.cumsum(f*v)/SR;return(np.sin(ph)+.22*np.sin(2*ph)+.06*np.sin(3*ph))*np.minimum(1,t/.05)*np.minimum(1,(t[-1]-t)/.09)
def tub(n,d):f=hz(n);t=tt(d);return sum(np.sin(2*pi*f*k*t)*(.8**k) for k in range(1,7))*np.minimum(1,t/.03)*np.minimum(1,(t[-1]-t)/.08)*.5
def ns(d,lo,hi):
    n=rng.standard_normal(int(d*SR));F=np.fft.rfft(n);q=np.fft.rfftfreq(len(n),1/SR);F[(q<lo)|(q>hi)]=0;n=np.fft.irfft(F,len(n));return n/np.abs(n).max()
def swp(f0,f1,d,k=0.,p=1.):t=tt(d);f=f0*(f1/f0)**((t/d)**p);return np.sin(2*pi*np.cumsum(f)/SR)*np.exp(-t*k)*np.minimum(1,t*200)*np.minimum(1,(d-t)*60)
def voice(F0,d,form=((700,1.),(1150,.7),(2600,.25)),trem=0,rough=0.):
    """little creature voice: F0 = list of pitches across the sound"""
    t=tt(d);f=np.interp(t/d,np.linspace(0,1,len(F0)),F0)*(1+.012*np.sin(2*pi*6*t));ph=2*pi*np.cumsum(f)/SR;o=np.zeros(len(t));m=np.mean(F0)
    for k in range(1,28):
        fr=k*m
        if fr<7000:o+=np.sin(k*ph)*sum(g*np.exp(-((fr-c)/(170+c*.09))**2) for c,g in form)
    if trem:o*=.55+.45*np.sin(2*pi*trem*t)
    return o/np.abs(o).max()*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.07)
kick=lambda:swp(150,42,.22,9);snr=lambda:ns(.13,900,9000)*np.exp(-tt(.13)*28);hat=lambda:ns(.04,6000,15000)*np.exp(-tt(.04)*90);tik=lambda:swp(1900,1400,.03,60)
baa=lambda d=.6,p=300:voice([p*1.05,p,p*.86],d,trem=13)
def bell(ns_,g=.3,dt=.07):
    o=np.zeros(int((len(ns_)*dt+1.8)*SR))
    for i,n in enumerate(ns_):add(o,i*dt,cel(n),1)
    return o*g*2
def buzz(d=.7):t=tt(d);return np.sin(2*pi*np.cumsum(210+40*np.sin(2*pi*7*t))/SR)*(.6+.4*np.sin(2*pi*31*t))*np.sin(pi*t/d)
def whack(b=1.):o=swp(210,45,.3,10)*1.;n=ns(.12,400,7000)*np.exp(-tt(.12)*38);o[:len(n)]+=n*.9;return o*b
SCALE=[72,74,76,79,81,84,86,88,91,93]
def sfx(n):
    if n.startswith('ding'):return bell([SCALE[int(n[4:])]],.35)
    if n.startswith('tip'):return piz([52,57,55,60][int(n[3:])],.3)*.9
    if n.startswith('eyes'):return swp(500+90*int(n[4:]),900+90*int(n[4:]),.07,8)
    return {'fly':lambda:buzz(.9)*.35+0*tt(.9),'title':lambda:bell([72,76,79,84,88,91],.3,.06),'pat':lambda:ns(.12,120,1400)*np.exp(-tt(.12)*26),'jump':lambda:swp(260,760,.3,2),'flop':lambda:np.r_[ns(.3,80,1100)*np.exp(-tt(.3)*11)],
    'sigh':lambda:voice([330,300,220],.8,((500,1),(900,.4),(2400,.1)))*.5,'land':lambda:bell([96],.3),'eye1':lambda:swp(420,1300,.07,3),'eye2':lambda:swp(520,1600,.07,3),'blink':lambda:bell([91],.16),
    'inhale':lambda:ns(1.,500,3000)*(tt(1.)/1.)**2*.7,'blow':lambda:ns(.75,350,5000)*np.exp(-tt(.75)*4),'slap':lambda:whack(.6)+0*tt(.3),'rise':lambda:swp(240,620,.4,1),'huh':lambda:voice([250,330],.28,((500,1),(1400,.5))),
    'cloth':lambda:ns(.45,300,4500)*np.sin(pi*tt(.45)/.45)**2,'zip':lambda:swp(1700,500,.4,2)*.7,'thump':lambda:swp(130,55,.18,14)+0,'pop':lambda:swp(380,1100,.09,6),'ting':lambda:bell([98,103],.32,.03),
    'whoosh':lambda:ns(.4,400,5000)*np.sin(pi*tt(.4)/.4)**3,'whack':lambda:whack(),'whack2':lambda:whack(.8),'featherpop':lambda:ns(.4,200,3000)*np.exp(-tt(.4)*9),'boing':lambda:np.sin(2*pi*np.cumsum(170+90*np.sin(2*pi*9*tt(.8))*np.exp(-tt(.8)*3))/SR)*np.exp(-tt(.8)*4.5),
    'splat':lambda:ns(.22,120,1800)*np.exp(-tt(.22)*17),'pant':lambda:np.concatenate([ns(.2,700,3200)*np.sin(pi*tt(.2)/.2)*(.7 if i%2 else .4) for i in range(7)]),'fall':lambda:swp(900,260,.5,1),'birds':lambda:np.concatenate([swp(2100+300*(i%3),2900,.09,5) if i%2==0 else np.zeros(4800) for i in range(16)])*.6,
    'clink':lambda:bell([100,105],.4,.02),'proud':lambda:baa(.55,330),'rattle':lambda:np.concatenate([ns(.035,1800,9000)*np.exp(-tt(.035)*80)*(.25+.75*i/40) if i%2 else np.r_[bell([102],.12)[:int(.035*SR)]] for i in range(82)]),
    'burst':lambda:swp(120,34,.9,4)*1.+ns(.9,100,6000)*np.exp(-tt(.9)*5)*.8,'steam':lambda:ns(1.,2500,9000)*np.minimum(1,tt(1.)*6)*np.exp(-tt(1.)*2)*.6,'run':lambda:np.concatenate([np.r_[ns(.05,100,900)*np.exp(-tt(.05)*50),np.zeros(int(.159*SR))] for _ in range(29)]),
    'land2':lambda:ns(.2,80,900)*np.exp(-tt(.2)*18),'mush':lambda:np.sin(2*pi*np.cumsum(110+240*tt(.7)+60*np.sin(2*pi*11*tt(.7)))/SR)*np.exp(-tt(.7)*2.5),'slide':lambda:swp(500,1300,1.1,.6),'splashrun':lambda:np.concatenate([ns(.105,600,7000)*np.exp(-tt(.105)*24) for _ in range(19)]),
    'skid':lambda:ns(.5,500,2500)*np.exp(-tt(.5)*4),'plop':lambda:np.r_[swp(700,140,.16,6),ns(.9,300,6000)*np.exp(-tt(.9)*5)],'bubbles':lambda:np.concatenate([np.r_[swp(300+60*(i*7%5),720+80*(i*3%5),.06,6),np.zeros(int(.07*SR))] for i in range(8)]),
    'splash':lambda:ns(.6,400,6000)*np.exp(-tt(.6)*6),'squish':lambda:np.r_[swp(260,520,.07,3),ns(.09,300,2200)*.5],'shake':lambda:ns(1.4,500,7000)*(.5+.5*np.sin(2*pi*21*tt(1.4)))*np.sin(pi*tt(1.4)/1.4)**.4,'poof':lambda:swp(90,40,.5,7)+ns(.5,200,4500)*np.exp(-tt(.5)*7)*.9,
    'deflate':lambda:swp(900,240,1.,.8)*(.6+.4*np.sin(2*pi*34*tt(1.)))*.6,'idea':lambda:bell([84,91,96],.4,.05),'squeak':lambda:swp(900,1350,.22,2)*.5,'clunk':lambda:whack(.55),'gulp':lambda:np.r_[swp(260,900,.12,1),swp(420,90,.3,5)],'gulp2':lambda:np.r_[swp(200,1500,.22,.5),swp(300,38,.7,4)],
    'stars':lambda:np.concatenate([bell([84+(i*5)%19],.16)[:int(.11*SR)] for i in range(46)]),'poweroff':lambda:swp(320,40,1.4,1.4),'creak':lambda:swp(300,420,.5,1)*(.5+.5*np.sign(np.sin(2*pi*38*tt(.5))))*.6,'heart':lambda:np.concatenate([np.r_[swp(85,40,.16,10),np.zeros(int(.09*SR)),swp(75,38,.16,12)*.7,np.zeros(int(.42*SR))] for _ in range(7)]),
    'rattle2':lambda:np.concatenate([ns(.05,900,5000)*np.exp(-tt(.05)*50) for _ in range(6)]),'glowup':lambda:bell([72,76,79,83,88],.25,.16),'aww':lambda:voice([300,380,340],.7,((450,1),(900,.7))),'click':lambda:whack(.4),
    'starsout':lambda:np.concatenate([bell([79+(i*7)%22],.2)[:int(.085*SR)] for i in range(54)]),'moonpop':lambda:swp(180,520,.3,2)+0,'cheer':lambda:baa(.7,350),'dawn':lambda:0*tt(.1),'yawn':lambda:voice([210,330,300,170],1.7,((650,1),(1050,.7),(2300,.2))),
    'birds2':lambda:np.concatenate([np.r_[swp(2600+400*(i%3),3500-300*(i%2),.08,4),np.zeros(int((.05 if i%4 else .4)*SR))] for i in range(26)])*.5,'sunpop':lambda:bell([79,84,88],.3,.08),'twitch':lambda:piz(40,.2),'whackbig':lambda:whack(1.2),'theend':lambda:bell([72,79,84,88],.3,.14),'blinkoff':lambda:swp(1300,500,.12,4)}[n]()
for i,E in EV.items():
    for t,n,g in E:
        if n not in('vac','cricketstop'):add(fx,B[i]+t,sfx(n),g*.42)
import shots
for i,L in shots.SH.items():
    for a,m,K in L:
        if m=='whip':add(fx,B[i]+a-.03,sfx('whoosh'),.16)
# snoring, crickets, engine
def snr_(d=1.35):t=tt(d);r=ns(d,70,420)*(.45+.55*np.maximum(0,np.sin(2*pi*24*t)));return r*np.sin(pi*t/d)**1.3
for i in(0,1,2,3,4,5,6,9,12):
    if i==5:continue
    for k in range(int(S[i][0]/3.2)+1):
        if k*3.2+1.5<S[i][0]:add(fx,B[i]+k*3.2+.15,snr_(),.16);add(fx,B[i]+k*3.2+1.95,swp(720,560,.8,1.2)*np.sin(pi*tt(.8)/.8),.035)
cr=np.zeros(N);t=np.arange(N)/SR
for f,r,p in((4300,.93,0),(4850,1.21,.4),(3900,.71,.7)):
    g=((t*r+p)%1);cr+=np.sin(2*pi*f*t)*(g<.32)*(np.sin(2*pi*27*t)>0)*np.sin(pi*np.clip(g/.32,0,1))
mk=np.zeros(N)
for i in(0,1,2,3,5,6,8,12):mk[int(B[i]*SR):int(B[i+1]*SR)]=1
mk[int(B[9]*SR):int((B[9]+5)*SR)]=1;mk=np.convolve(mk[::480],np.ones(40)/40,'same');mk=np.interp(np.arange(N),np.arange(len(mk))*480,mk);fx[:N]+=cr*mk*.012
d=15.6;x=tt(d);f=np.interp(x,[0,1.2,5,5.7,9,9.7,14.9,15.6],[40,95,100,135,140,190,215,60]);ph=2*pi*np.cumsum(f)/SR;eng=sum(np.sin(k*ph)/k for k in range(1,9))*.4;w=ns(d,250,3800);lev=np.interp(x,[0,1,5.2,9.6,14.9,15.4,15.6],[0,.45,.55,.8,1.15,1.1,0]);add(fx,B[9]+5,(eng*.35+w*.75)*lev,.34)
# ---- music ----
TH=[(76,2),(79,1),(84,2),(83,1),(81,2),(77,1),(79,3),(76,2),(79,1),(81,2),(74,1),(77,2),(71,1),(72,3)]
CH=[(48,(64,67,72)),(45,(64,69,72)),(41,(65,69,72)),(43,(62,67,71)),(48,(64,67,72)),(50,(65,69,74)),(43,(65,67,71)),(48,(64,67,72))]
def lull(t0,bpm,bars,g=.3,inst=cel,acc=1,start=0,oct=0,full=0):
    be=60/bpm;p=0;end=bars*3
    for n,l in TH*4:
        if p>=start*3 and p<end+start*3:add(mus,t0+(p-start*3)*be,inst(n+oct,l*be*.98+(.6 if inst is cel else 0)) if inst is not cel else cel(n+oct,2.),g)
        p+=l
    for b in range(start,start+bars):
        r,c=CH[b%8];q=t0+(b-start)*3*be
        if acc:add(mus,q,bas(r,1.2),g*.7);[add(mus,q+k*be,piz(n,.5) if not full else cel(n-12,1.),g*.28) for k in(1,2) for n in c]
        add(mus,q-.05,pad([n-12 for n in c]+[r],3*be+.5,.35),g*(.16 if not full else .42))
        if full:
            for k in range(12):add(mus,q+k*be/4,cel([*c,c[0]+12][k%4]+12,.7),g*.22)
            add(mus,q,kick(),g*1.1);add(mus,q,ns(1.2,3000,14000)*np.exp(-tt(1.2)*3.5),g*.10) if b%2==0 else None
AM=[(45,(57,60,64)),(45,(57,60,64)),(50,(57,62,65)),(40,(56,59,64)),(45,(57,60,64)),(41,(57,60,65)),(40,(56,59,64)),(45,(57,60,64))]
MC=[[81,84,83,81,76,76,80,83],[84,83,81,80,81,76,72,76],[77,81,86,81,84,81,77,74],[76,80,83,80,86,83,80,76],[81,84,88,84,83,81,80,81],[77,81,84,81,89,84,81,77],[83,80,76,80,83,86,85,83],[81,76,80,83,81,81,69,None]]
def chase(t0,bpm,secs,g=.24,mel=1,tr=0):
    be=60/bpm;b=0
    while b*4*be<secs-.05:
        r,c=AM[b%8]
        for k in range(4):
            q=t0+(b*4+k)*be
            if q-t0<secs-.02:
                add(mus,q,bas((r if k%2==0 else r-5)+tr,.3),g*1.2);[add(mus,q+be/2,piz(n+tr,.2),g*.42) for n in c];add(mus,q,kick() if k%2==0 else snr(),g*(1.1 if k%2==0 else .5));add(mus,q+be/2,hat(),g*.35)
                if mel:
                    for h in(0,1):
                        n=MC[b%8][k*2+h]
                        if n:add(mus,q+h*be/2,piz(n+tr,.28),g*.9);add(mus,q+h*be/2,cel(n+12+tr,.35),g*.22)
        b+=1
def sneak(t0,bpm,secs,g=.26,seq=(45,None,52,None,51,None,50,48),top=(None,69,None,72,None,None,71,None)):
    be=60/bpm;k=0
    while k*be<secs-.05:
        a=seq[k%len(seq)];b=top[(k+ (k//8)%2)%len(top)]
        if a:add(mus,t0+k*be,piz(a,.45),g*1.2);add(mus,t0+k*be,bas(a-12,.3),g*.5)
        if b:add(mus,t0+k*be,piz(b,.3),g*.6)
        if k%2:add(mus,t0+k*be,tik(),g*.25)
        k+=1
lull(.5,92,5,.26);lull(B[1]+.2,92,3,.22,start=5);add(mus,B[1]+6.1,pad([57,60,63],4.2,1.2),.05);sneak(B[1]+10.4,120,3.,.2)
sneak(B[2],120,9.6,.22);sneak(B[2]+11.2,120,1.8,.22)
sneak(B[3]+.0,120,6.2,.2);chase(B[3]+6.4,176,2.9,.2);sneak(B[3]+9.8,120,1.5,.2)
chase(B[4]+.1,152,8.,.2);chase(B[4]+8.1,196,3.35,.25,tr=2);add(mus,B[4]+11.6,pad([57,60,64],1.8,.4),.06);add(mus,B[4]+13.2,pad([56,59,62,65],1.7,1.2),.10)
for i in range(3):add(mus,B[4]+15.9+i*.42,tub([51,50,49][i],.4 if i<2 else .9),.14)
sneak(B[5],176.5,8.5,.17,seq=(45,None,None,None,52,None,None,None,51,None,None,None,50,None,48,None),top=(None,None,69,None,None,None,72,None,None,None,71,None,None,None,68,None));add(mus,B[5]+9.6,bell([69,73,76,81,85],.35,.09),.4)
lull(B[6]+.1,96,4,.2);x=tt(3.);[add(mus,B[6]+7.4+i*.083,piz(52+(i//4)%12,.16),.05+.004*i) for i in range(36)]
for i in range(3):add(mus,B[6]+11.3+i*.4,tub([48,47,46][i],.38 if i<2 else .8),.13)
chase(B[7],184,6.15,.26);add(mus,B[7]+6.25,pad([53,60,65,69,72],2.7,.5,7),.24);[add(mus,B[7]+6.4+i*.16,cel([77,81,84,89,93,96,93,89,84,81,77,72,69,72][i],1.2),.14) for i in range(14)];chase(B[7]+8.85,184,4.6,.26,tr=2)
add(mus,B[7]+14.3,bell([76,75],.2,.25),1.)
for i,(n,l) in enumerate(((52,.55),(51,.55),(50,.55),(49,1.3))):add(mus,B[8]+1.+i*.62,tub(n,l),.13)
sneak(B[8]+3.6,110,1.8,.17);add(mus,B[8]+6.85,pad([60,64,67,72],2.6,.2),.12);sneak(B[8]+9.,130,1.2,.2);add(mus,B[8]+10.25,pad([57,61,64,69],2.6,.15,7),.16);chase(B[8]+11.4,150,1.55,.18)
be=60/112
for b in range(10):add(mus,B[9]+b*be,tub([40,47][b%2],.3),.15);add(mus,B[9]+b*be+be/2,snr(),.05)
t0=B[9]+5.2;k=0;q=0.
while q<14.7:
    st=.27*(1-.45*q/14.7);n=[45,45,57,45,56,45,52,53][k%8]+int(q/3.2)*1;add(mus,t0+q,bas(n-12,.22),.24+.1*q/14.7);add(mus,t0+q,piz(n+12,.2),.10+.1*q/14.7)
    if k%4==0:add(mus,t0+q,kick(),.3)
    k+=1;q+=st
for i in range(4):add(mus,t0+2.8+i*3.,pad([45+i,52+i,57+i,60+i,63+i],3.2,1.,7),.07+.04*i)
add(mus,B[10]+2.,pad([33,34,40],9.,3.),.10);lull(B[10]+11.7,66,2,.24);add(mus,B[10]+11.2,pad([48,55,60,64],6.2,2.),.12)
for i in range(16):add(mus,B[11]+i*.028,cel(60+[0,4,7,12][i%4]+12*(i//4)*1,1.),.12)
lull(B[11]+.45,112,6,.30,flt,1,0,0,1);lull(B[11]+.45,112,6,.2,cel,0,0,12)
lull(B[12]+.2,74,4,.26,start=4)
add(mus,B[13]+.2,pad([48,55,62,64,67],6.4,1.6,6),.14)
for t_,n,l in((1.0,76,.5),(1.5,79,.5),(2.,84,1.),(3.1,83,.35),(3.45,81,.35),(3.8,79,1.),(4.9,81,.3),(5.2,83,.3),(5.5,84,1.1)):add(mus,B[13]+t_,flt(n,l),.17);add(mus,B[13]+t_,cel(n-12,1.),.10)
sneak(B[13]+7.4,112,3.,.24);chase(B[13]+10.9,190,1.45,.26,0)
add(mus,B[14]+2.1,pad([48,55,60,64],3.6,.8),.12);[add(mus,B[14]+3.2+i*.42,cel(n,2.),.16) for i,n in enumerate((79,76,74,72))]
def verb(x,d,w):
    n=int(d*SR);ir=rng.standard_normal((2,n))*np.exp(-np.arange(n)/SR*6.9/d);L=len(x)+n;F=np.fft.rfft(x,L);o=[]
    for c in ir:
        G=np.fft.rfft(c,L);q=np.fft.rfftfreq(L,1/SR);G*=1/(1+(q/5200)**2)*(q>180);y=np.fft.irfft(F*G,L)[:len(x)];o.append(y/np.sqrt((c**2).sum()))
    return np.stack([x+w*y for y in o],1)
M=verb(mus,2.2,.16)[:N];X=verb(fx,1.,.10)[:N]
mute=np.ones(N);a=int((B[9]+20.45)*SR);b=int((B[10]+1.2)*SR);mute[a:b]=0;mute[int((B[13]+13.05)*SR):int((B[14]+.3)*SR)]*=.25;M*=np.convolve(mute[::480],np.ones(20)/20,'same').repeat(480)[:N,None] if N%480==0 else np.interp(np.arange(N),np.arange(len(mute[::480]))*480,np.convolve(mute[::480],np.ones(20)/20,'same'))[:,None]
print('music',np.sqrt((M**2).mean()),'fx',np.sqrt((X**2).mean()))
o=M*.75+X*.85;o=np.tanh(o*1.25);o/=np.abs(o).max()*1.06;sf.write('mix.wav',o.astype(np.float32),SR);print(T)
