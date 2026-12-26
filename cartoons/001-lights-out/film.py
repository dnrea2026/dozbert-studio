import sys;sys.path.insert(0,'../../studio')
from toon import *
BX,BY=960,880;SX,SY=1180,640;WARM='FFCB66'
EV={}                                             # scene -> [(time, sound, gain)] for snd.py
def ev(i,*a):EV.setdefault(i,[]).extend(a)
snore=lambda t:max(0,sin(2*pi*t/3.2))
def D(c,t,x=740,y=588,**k):
    k.setdefault('bubble',snore(t));doz(c,x,y+4*sin(2*pi*t/3.2),.72,t,**k)
def nose(x=SX,y=SY,s=.9):return(x+1*s,y-9*s)
def fl(t,x,y,a=16,b=12):return(x+a*sin(t*2.3)+a*.5*sin(t*5.1),y+b*cos(t*2.9)+b*.4*sin(t*6.3))
def L(p,k=.95,r=430):return(p[0],p[1],r,WARM,k)
def feathers(c,t,n,x0,y0,seed=1,v=1.):
    """burst at t=0, then slow swinging fall"""
    if t<=0:return
    R=random.Random(seed)
    for i in range(n):
        a=R.uniform(-pi,0);sp=R.uniform(150,620)*v;k=1-exp(-t*3.2);x=x0+cos(a)*sp*k+46*sin(t*1.7+i);y=y0+sin(a)*sp*.8*k+R.uniform(38,74)*t*min(1,t);
        if y<930:feather(c,x,y,R.uniform(.45,.95),50*sin(t*1.7+i)+i*30)
def puffs(c,t,x,y,n=8,r=90,col='E9E4FA',seed=2,d=.7):
    if 0<t<d:
        R=random.Random(seed);u=t/d
        for i in range(n):a=i*2*pi/n+R.random();q=r*eo(u)*R.uniform(.7,1.2);c.drawCircle(x+q*cos(a),y+q*sin(a)*.7,r*.36*(1-u)+4,P(col,.85*(1-u)))
def pow_(c,t,x,y,s=1.):
    if 0<t<.22:
        u=t/.22;R=random.Random(int(x));p=[];
        for i in range(20):a=i*pi/10;q=(150 if i%2 else 78)*s*(.6+.6*eo(u));p.append((x+q*cos(a),y+q*sin(a)))
        k=path(('m',*p[0]),*p[1:],'z');c.drawPath(k,P('FFFFFF',1-u*.5));c.drawPath(k,P('FFD23F',1-u*.5,9))
# 1 ---------------------------------------------------------------- title
T1='LIGHTS OUT'
def s1(c,t):
    cam=Cam(960,kf(t,(0,250),(7,470),(11,600)),kf(t,(0,.74),(7,.86),(11,1.12)))
    def pos(t):
        u=cl((t-1.4)/3.4);return(lerp(150,1800,u),250+60*sin(u*18)) if t<4.8 else (lerp(1800,2100,(t-4.8)/1.),250-160*(t-4.8))
    def w(c):bed_back(c,BX,BY);D(c,t);sheep(c,SX,SY,.9,t,lid=.55,legs=None,arms=None,mouth_='smile',look=(0,3),head=(0,2*sin(t*1.7)));bed_front(c,BX,BY,1,t)
    stage(c,cam,t,w)
    f=1-sm((t-7.2)/1.2);p=pos(t);x0=745-T1.__len__()*41
    for i,ch in enumerate(T1):
        x=x0+i*92+20;k=cl((p[0]-x+30)/120) if t<4.8 else 1.;fk=1 if k<1 or t>5 else .75+.25*sin(t*40);wob=8*sin(t*2+i)*k
        if k>0:text(c,ch,x,265+wob,190,'FFD54A',.55*k*f,blur=26,mode=PLUS);text(c,ch,x,265+wob,190,mix(rgb('6B6BA8'),rgb('FFF3B8'),k),f*k*fk,22)
        text(c,ch,x,265+wob,190,'4A4C8C',.35*(1-k)*f*sm(t/1.),0)
    text(c,'a Sheep & Dozbert cartoon',765,400,52,'FFFFFF',f*sm((t-4.8)/.8),12)
    if t<6:ff(c,p,t,1.7,trail=pos)
    c.drawColor(I('000000',1-sm(t/1.6)))
ev(0,(1.4,'fly',.5),*[(1.55+i*.31,'ding%d'%i,.5) for i in range(10) if i!=6],(4.9,'title',.7))
# 2 ---------------------------------------------------------------- going to bed
def s2(c,t):
    cam=Cam(kf(t,(0,960),(8,1000),(14,1110)),kf(t,(0,600),(14,615)),kf(t,(0,1.12),(8,1.25),(14,1.75)))
    def pos(t):
        q=kf(t,(6.,(2080,250)),(7.6,(1560,330)),(8.7,(1290,420)),(9.6,(1330,520)),(10.4,nose()));k=1-sm((t-9.6)/.8);return(q[0]+44*k*sin(t*7),q[1]+36*k*cos(t*9)-3)
    p=pos(t);fluff=t<2.4;hit=abs(sin(t*pi*2.2)) if fluff else 0;y=kf(t,(2.4,470),(2.9,430),(3.35,SY+16,ei),(3.7,SY));lid=kf(t,(3.8,.1),(5.,1.));sq=.12*exp(-max(0,t-3.35)*5)*cos(max(0,t-3.35)*16) if t>3.35 else 0
    l1=kf(t,(11.4,1.),(11.75,.0));l2=kf(t,(12.3,1.),(12.55,.0));lids=(lid,lid) if t<11.4 else(l2,l1)
    def w(c):
        bed_back(c,BX,BY,1,(1,1),(0,.14*hit+(.3*exp(-(t-3.35)*4)*cos((t-3.35)*14) if t>3.35 else 0)));D(c,t)
        if t<3.35:sheep(c,SX,y,.9,t,look=(0,12) if fluff else(0,0),legs='air' if t>2.4 else None,arms=((-60,110+50*hit),(70,160-50*hit)) if fluff else((-170,-80),(170,-80)),mouth_='smile' if fluff else 'grin',lid=.25 if fluff else 0,blink=False,sq=.05*hit)
        else:sheep(c,SX,y,.9,t,look=look_at(SX,SY,.9,*p) if t>11.3 else(0,0),lids=lids,legs=None,arms=None,mouth_='tiny' if t<10.4 else('flat' if t<11.4 else 'flat'),sq=sq,brow=0 if t>11.4 else None,head=(0,3*sin(t*2)))
        bed_front(c,BX,BY,1,t)
    stage(c,cam,t,w,[L(p)] if t>6 else[],(lambda c:ff(c,p,t,kf(t,(9.8,.85),(10.4,.58)),trail=pos if t<10.6 else None,mood='happy')) if t>6 else None)
    puffs(c,t-3.35,*cam.pt(SX,700),10,220)
ev(1,*[(.12+i*.4545,'pat',.6) for i in range(5)],(2.45,'jump',.5),(3.35,'flop',.9),(4.6,'sigh',.5),(6.2,'fly',.6),(7.6,'fly',.5),(10.4,'land',.7),(11.45,'eye1',.7),(12.35,'eye2',.7))
# 3 ---------------------------------------------------------------- nose to nose
def s3(c,t):
    cam=Cam(1180,618,2.15+.03*t,0,0 if t<10.4 else 9*exp(-(t-10.4)*6),t);n=nose()
    def pos(t):
        if t<4.2:return(n[0],n[1]-6*abs(sin(t*pi*2))*(t>1.2))
        if t<5.4:u=(t-4.2)/1.2;return(n[0]+640*eo(u),n[1]-330*u+60*sin(u*22)*(1-u))
        if t<9.0:return kf(t,(6.9,(1800,300)),(7.6,(1390,470)),(8.1,(1010,480)),(8.55,(1180,440)),(9.,n))
        if t<10.4:return(n[0],n[1]-3*abs(sin(t*12)))
        u=t-10.4;return(n[0]+260*eo(u*2)+14*sin(t*4),n[1]-130*eo(u*2)+12*cos(t*5))
    p=pos(t);bl=.55+.45*(sin(t*pi*2)>0) if t<4.2 else 1.;inh=kf(t,(3.,0.),(4.05,1.),(4.2,1.),(4.3,0.));blow=4.2<t<4.9
    lid=kf(t,(.8,.05),(2.2,.42),(3.,.42),(3.4,.1),(4.9,.1),(5.5,1.),(8.9,1.),(9.3,.5),(9.9,.35),(10.3,.35),(10.36,1.),(11.3,1.),(11.9,.45))
    slap=kf(t,(9.75,0.),(10.15,.35),(10.4,1.,ei),(11.,1.),(11.4,0.));a2=(lerp(190,14,slap),lerp(150,-14,slap)-150*(slap>0)*sin(pi*cl((t-9.75)/.5))*(t<10.25))
    def w(c):
        bed_back(c,BX,BY);D(c,t)
        sheep(c,SX,SY,.9,t,look=look_at(SX,SY,.9,*p,m=19) if t<11.2 else(0,0),lid=lid,legs=None,puff=1+.12*inh,cheek=2.2*inh,mouth_='flat' if t<3 else('tiny' if inh>.02 and not blow else('o' if blow else('smile' if 5<t<9 else('wavy' if t<10.4 else 'flat')))),brow=.7 if 1.2<t<4.9 or 9.2<t<10.4 else(0 if t<9 else .5),blink=False,
            arms=(None,a2) if t>9.75 and t<11.45 else None,armw=20,sq=.13*exp(-(t-10.4)*7)*cos((t-10.4)*22) if t>10.4 else -.03*inh,head=(0,-5*inh),red=.0)
        if 10.4<t:
            k=1-sm((t-12.4)/1.);c.save();c.translate(*n);c.rotate(-10)
            for q in((-13,-8,11,8),(4,-8,28,8)):c.drawOval(skia.Rect.MakeLTRB(*q),P('F2688F',.7*k))
            c.restore()
        bed_front(c,BX,BY,1,t)
    def g(c):
        ff(c,p,t,kf(t,(4.2,.58),(4.6,.85),(8.5,.85),(9.,.58),(10.4,.58),(10.7,.85)),bl,trail=pos if 4.2<t<9 else None,mood='happy')
        if blow:
            for i in range(7):u=((t-4.2)*2.6+i/7)%1;c.drawCircle(n[0]+20+300*u,n[1]+34-130*u+14*sin(i*3+t*20),6+20*u,P('FFFFFF',.4*(1-u)))
        pow_(c,t-10.4,n[0],n[1],.8)
    stage(c,cam,t,w,[(*p,300+110*bl,WARM,.9*bl)],g,fg=0)
ev(2,*[(i*1.,'blink',.5) for i in range(4)],(3.,'inhale',.6),(4.2,'blow',.9),(5.4,'sigh',.4),(6.9,'fly',.6),(9.,'land',.6),(9.75,'rise',.4),(10.4,'slap',1.),(12.,'huh',.5))
# 4 ---------------------------------------------------------------- under the blanket
def s4(c,t):
    cam=Cam(1080,610,1.42,0,14*(6.4<t<9.2)*abs(sin(t*3)),t);up=kf(t,(.4,0.),(1.2,1.),(9.3,1.),(9.55,0.));inside=5.1<t<9.4
    def pos(t):
        if t<5.1:return kf(t,(0,(1440,500)),(1.6,(1500,430)),(2.6,(1260,360)),(3.4,(980,470)),(4.2,(1350,640)),(4.7,(1500,740)),(5.1,(1420,790)))
        if t<9.4:return(1180+110*sin(t*5.3)+30*sin(t*11),740+56*cos(t*6.1))
        return kf(t,(9.4,(1180,640)),(9.9,(1300,380)),(12.,(1360,430)))
    p=pos(t);R=random.Random(int(t*9));k=1. if 6.4<t<9.2 else 0
    bump=[(220,lerp(0,165,up),lerp(120,150,up))]
    if k:bump+=[(220+R.uniform(-170,170),R.uniform(60,190),60),(220+R.uniform(-200,200),R.uniform(30,150),52)]
    if up>.95 and not k:bump[0]=(220,165+4*sin(t*2),150)
    def inner(c):
        if inside:
            q=(p[0]-BX,p[1]-BY);c.drawPaint(P('FFFFFF',1,sh=rad(*q,430,[('FFF2A0',1),('FFC85A',.95),('E58A4A',.75),('A65A5A',.2)],[0,.3,.65,1])));c.save();c.translate(220+16*sin(t*31)*k,-196+10*cos(t*27)*k);c.scale(.86,.86);c.rotate(9*sin(t*17)*k);w=P('5B3560',.92)
            for i in range(12):a=i*pi/6;c.drawCircle(120*cos(a),84*sin(a),50,w)
            c.drawOval(oval(0,0,130,90),w);c.drawOval(oval(0,-20,86,96),P('3A2148'))
            for d in(-1,1):c.drawOval(oval(d*106,-54,34,17),P('3A2148'));c.drawOval(oval(d*35,-44,30,35),P('FFFFFF'));l=look_at(1180,684,.86,*p)[(d+1)//2];c.drawCircle(d*35+l[0],-44+l[1],11,P(INK))
            c.restore();firefly(c,*q,.9,t)
    def w(c):
        bed_back(c,BX,BY);D(c,t)
        if up<.5:sheep(c,SX,SY,.9,t,look=look_at(SX,SY,.9,*p) if t<9.5 or t>10.6 else(0,0),lid=.3 if t<1 else .38,legs=None,arms=((-90,40),(90,40)) if t<1 else(None if t<10.7 else(None,kf(t,(10.7,(120,60)),(11.1,(150,10)),(11.5,(150,-150))))),mouth_='flat' if t<10.9 else 'smirk',brow=.7,puff=1. if t<9 else 1.12,blink=False,tilt=0,sq=.1*exp(-(t-9.55)*5)*cos((t-9.55)*18) if t>9.55 else 0)
        if t>11.1:slipper(c,SX+135,SY-kf(t,(11.1,-20.),(11.5,128.,bk)),.92,12)
        bed_front(c,BX,BY,1,t,bump,inner=inner)
    def g(c):
        if not inside:ff(c,p,t,.85,trail=pos)
        else:glow(c,*p,520,'FFB74A',.42)
        ting(c,SX+165,SY-270,t-11.55,1.2)
    stage(c,cam,t,w,[L(p,.95,560 if inside else 430)],g,fg=0)
ev(3,(.4,'cloth',.8),(2.4,'sigh',.4),(3.4,'fly',.5),(5.1,'zip',.7),(5.5,'huh',.4),*[(6.4+i*.31,'thump',.8) for i in range(9)],(9.3,'cloth',.9),(9.55,'pop',.8),(11.1,'rise',.5),(11.55,'ting',1.))
# 5 ---------------------------------------------------------------- slipper
HIT=[(1.9,1180,560),(3.5,640,430),(5.3,1330,420),(7.0,740,570)]
FL=[8.3+i*.22 for i in range(14)]
def s5(c,t):
    fr=8.1<t<11.5;last=max([h[0] for h in HIT if h[0]<=t]+[f for f in FL if f<=t]+([14.9] if t>14.9 else[])+[-9]);cam=Cam(kf(t,(0,1000),(7,900),(8.2,960),(12,1040),(14.2,1100)),kf(t,(0,560),(8,540),(14,560)),kf(t,(0,1.05),(6.4,1.12),(8,1.),(12.,1.3),(14.2,1.55)),0,26*exp(-(t-last)*8),t)
    def pos(t):
        if t<7.4:
            K=[(0,(1420,420)),(1.7,(1180,556)),(2.1,(1000,380)),(3.3,(640,430)),(3.65,(900,330)),(5.1,(1330,420)),(5.45,(1050,330)),(6.8,(740,560)),(7.15,(960,350)),(7.4,(1000,330))];q=kf(t,*K);return(q[0]+9*sin(t*9),q[1]+9*cos(t*11))
        if t<11.5:return(960+330*sin(t*8.3),430+130*sin(t*13))
        return kf(t,(11.5,(1200,330)),(12.4,(1246,300)),(20,(1246,300)))
    p=pos(t);H=next((h for h in HIT if t<h[0]+.45),None);tiltS=0;hx,hy=150,-150;sx,sy=1010,500
    if H and not fr:
        u=t-H[0];wd=sm((u+1.)/.75);sx=lerp(1010,H[1]+(-190 if H[1]>900 else 190),wd) if u<.45 else 1010;d=1 if H[1]>sx else -1;sy=500-60*sin(pi*cl((u+.35)/.35));a=kf(u,(-.9,0.),(-.2,1.),(0,-1.,ei),(.45,-1.))
        hx,hy=d*lerp(170,120,a*.5+.5),lerp(60,-190,a*.5+.5);sa=d*lerp(105,-35,a*.5+.5);tiltS=d*lerp(.22,-.18,a*.5+.5)
    else:sa=20;d=1
    if t>11.5:
        sx,sy=1110,505;br=abs(sin(t*4.5));r=kf(t,(13.,0.),(14.5,1.),(14.9,-1.,ei),(15.1,-1.));hx,hy=(128,-118) if t<13.4 else(lerp(150,24,cl(-r)),lerp(-118,-215,cl(r)) if r>0 else lerp(-118,-120,-r));sa=8 if r>=0 else -70*(-r)
    ko=t>14.9;fall=cl((t-15.4)/.5);y=sy+170*ei(fall);prt=cl((t-7.0)*30)*(1-sm((t-12)/4))
    def w(c):
        bed_back(c,BX+(8*sin(t*70)*exp(-(t-5.3)*7) if t>5.3 else 0),BY,1,(1,1 if t<1.9 else .0));D(c,t,sq=(.28*exp(-(t-7)*6)*cos((t-7)*20) if t>7 else 0),print_=prt,bubble=snore(t) if not 7<t<8.6 else 0)
        if t>1.9:c.save();c.translate(1182,640);c.drawPath(path(('m',-170,-10),(-120,-44,120,-40,170,-6),(190,40,150,66),(0,80,-150,66),(-196,40,-170,-10),'z'),P(INK,1,16));c.drawPath(path(('m',-170,-10),(-120,-44,120,-40,170,-6),(190,40,150,66),(0,80,-150,66),(-196,40,-170,-10),'z'),P('D9D0F2'));c.restore()
        if fr:
            c.save();c.translate(960,470);R=random.Random(int(t*15))
            for i in range(16):a=R.uniform(0,2*pi);q=R.uniform(60,330);r=R.uniform(70,150);c.drawCircle(q*cos(a),q*.55*sin(a),r,P('D7CFF0',.5))
            for i in range(9):a=R.uniform(0,2*pi);q=R.uniform(140,360);c.save();c.translate(q*cos(a),q*.5*sin(a));slipper(c,0,60,.8,R.uniform(0,360));c.restore()
            a=t*21;sheep(c,120*sin(a*.7),30*cos(a),.85,t,look=(R.uniform(-14,14),R.uniform(-14,14)),mouth_='grit',legs='air',arms=((-170,R.uniform(-160,80)),(170,R.uniform(-160,80))),tilt=.5*sin(a),blink=False,pr=8,brow=.8);c.restore()
        elif not ko or fall<1:
            sheep(c,sx,y,.9,t,look=look_at(sx,y,.9,*p,flip=1) if not ko else(0,0),legs='stand' if fall==0 else 'air',mouth_='grit' if H else('ah' if t<13.2 else('smirk' if t<14.9 else 'wavy')),arms=((-140,60 if t<11.5 else 70+16*sin(t*9)),(hx,hy)),bend=(20,-24),tilt=tiltS+fall*.5,sq=(.03*sin(t*9) if 11.5<t<14.5 else 0)+(.2*exp(-(t-14.9)*7)*cos((t-14.9)*24) if ko else 0),brow=.9 if not ko else -.4,lid=.12 if t<11.5 else(.3 if not ko else .55),blink=False,drag=(0,0))
        if not fr and fall==0:c.save();c.translate(sx,y);c.scale(.9,.9);c.rotate((tiltS)*57.3);slipper(c,hx,hy+14,.95,sa);c.restore()
        if fall>=1:sheep(c,SX-40,SY+6,.9,t,lid=.5,look=(12*cos(t*8),12*sin(t*8)),mouth_='wavy',legs=None,arms=None,tilt=.2,blink=False,brow=-.5)
        bed_front(c,BX,BY,1,t)
        for i,(h,x,yy) in enumerate(HIT):puffs(c,t-h,x,yy,9,130,seed=i)
        feathers(c,t-1.9,26,1180,580,3);feathers(c,t-9,40,960,430,5,1.3);feathers(c,t-10.6,34,960,430,7,1.2)
    def g(c):
        if not(t>11.5 and t>15.4):ff(c,p if t<11.6 or t>14.95 else(sx+.9*hx-8+16*cos(0),y+.9*(hy+14)-168),t,.95,trail=pos if t<12 else None) if t<14.9 else None
        if t>14.9:q=fl(t,lerp(1240,1040,sm((t-14.9)/.6)),lerp(330,330,1));ff(c,q,t,.95)
        for h,x,yy in HIT:pow_(c,t-h,x,yy,1.1)
        pow_(c,t-14.9,sx,y-90,1.2)
        if t>15.1:
            for i in range(5):a=t*4+i*2*pi/5;X=(sx if fall<1 else SX-40)+130*cos(a);star5(c,X,(y if fall<1 else SY)-130+34*sin(a),20,t*3)
    stage(c,cam,t,w,[L(p if t<14.9 else(1140,330),.95,480)],g)
for h in HIT:ev(4,(h[0]-.4,'whoosh',.6),(h[0],'whack',1.))
ev(4,(1.95,'featherpop',.8),(5.35,'boing',.6),(7.02,'splat',.9),*[(f,'whack2',.65) for f in FL],(11.6,'pant',.6),(12.4,'land',.6),(13.1,'rise',.6),(14.9,'whack',1.),(14.95,'boing',.8),(15.4,'fall',.6),(15.9,'flop',.7),(15.3,'birds',.6))
# 6 ---------------------------------------------------------------- stalking with a jar
def s6(c,t):
    big=(1180,430,330);X=kf(t,(0,150),(6.8,900),(8.6,900));ST=(t%.68)/.68;walk=t<6.8;ph=t*pi*2/1.36;hop=cl((t-9.)/.55);cam=Cam(kf(t,(0,820),(9,1010),(12,1180)),kf(t,(0,560),(10,600),(12.5,590)),kf(t,(0,1.02),(9,1.16),(11.2,1.75)))
    def pos(t):
        if t<9.55:return(1290+16*sin(t*2),640+14*sin(t*3.1))
        return(1290+13*sin(t*6),688+10*cos(t*8))
    p=pos(t);sx=X if hop==0 else lerp(900,1290,hop);sy=716 if hop==0 else 716-260*sin(pi*hop);got=t>9.55
    if got:sx,sy=1165,716
    low=.10*sin(ph*2)*walk;peek=sm((t-7.)/.5)-sm((t-8.6)/.3)
    def w(c):
        c.save();c.translate(1290,905);limb(c,0,0,6,-190,14,'4F9A62',9)
        for i in range(7):a=i*2*pi/7+.1*sin(t);c.drawOval(oval(6+40*cos(a),-205+40*sin(a),26,26),P(INK,1,9));
        for i in range(7):a=i*2*pi/7+.1*sin(t);c.drawOval(oval(6+40*cos(a),-205+40*sin(a),26,26),P('FF9DBB'))
        c.drawCircle(6,-205,24,P('FFD84D'));c.restore()
        J=(1290,700);k=dict(look=look_at(sx,sy,1,*p),brow=.6)
        if not got:
            a=((-90,20),(96,-20)) if walk else(((-120,-40),(120,-40)) if hop==0 else((60,40),(150,30)));sheep(c,sx,sy+20*peek*0-10*abs(sin(ph))*walk,1.,t,legs='tip' if walk else('air' if hop>0 else 'stand'),ph=ph,arms=a,mouth_='smirk' if t<8.6 else 'grin',lid=.35 if t<8.6 else 0,tilt=.10*sin(ph)*walk+(.25*(hop<1) if hop>0 else 0),sq=low*.4+.14*sm((t-8.55)/.4)*(hop==0),blink=False,**k);jx,jy=(sx+118,sy-52) if hop==0 else(sx+150,sy+10);jar(c,jx,jy-10*abs(sin(ph))*walk,.8,18 if hop==0 else 180,0)
        else:
            u=t-9.55;sheep(c,sx,sy,1.,t,legs='stand',arms=((-60,64),(118,-30)),bend=(24,-20),mouth_='grin',lid=0,look=look_at(sx,sy,1,*p) if t<11.4 else(0,0),brow=-.3,blink=t>11.4,sq=.16*exp(-u*6)*cos(u*18),ear=10*sin(t*8)*exp(-u));jar(c,1290,690+26*exp(-u*6)*cos(u*18),1.05,3*sin(t*9),1,1)
    def g(c):
        if not got:ff(c,p,t,1.)
        else:firefly(c,p[0],p[1],.85,t,1,1 if sin(t*2)>0 else -1);glow(c,*p,330,'FFC83B',.5);glow(c,*p,110,'FFF6A0',.5);ting(c,1340,612,t-11.,1.1)
    stage(c,cam,t,w,[L(p,1.,560)],g,moon_=big,tree_=None,amb=(.42,.47,.86))
    dx=(cam.x-960)*1.9
    R=random.Random(3)
    for i in range(46):
        x=(R.uniform(0,2300)-dx)%2300-190;h=R.uniform(240,440)*(1-.45*sm((t-8.8)/.6));b=22*sin(t*1.3+i)+R.uniform(-40,40);w_=R.uniform(12,22);c.drawPath(path(('m',x-w_,1090),(x-w_*.3,1090-h*.6,x+b,1090-h),(x+w_,1090-h*.55,x+w_,1090),'z'),P('0B1030'))
ev(5,*[(i*.68+.05,'tip%d'%(i%4),.7) for i in range(10)],(7.,'rise',.3),(8.6,'inhale',.3),(9.,'jump',.7),(9.55,'clink',.6),(9.62,'pop',.6),(11.,'ting',.9),(10.2,'proud',.7))
# 7 ---------------------------------------------------------------- jar at bedtime
def s7(c,t):
    cam=Cam(kf(t,(0,1180),(5.4,1200),(9,1260),(11.4,1150)),600,kf(t,(0,1.3),(5.4,1.4),(9.4,1.72),(10.6,1.3)),0,3*sm((t-8.8)/1.2)*(t<10.4)*3+22*exp(-abs(t-10.4)*5)*(t>10.4),t)
    J=(1590,800);cap=sm((t-3.6)/.7)>.9;dark=sm((t-4.6)/.4)*(1-sm((t-7.6)/.6));rat=kf(t,(7.4,0.),(10.3,1.))*(t<10.4);boom=t>10.4
    pul=.75+.25*sin(t*5) if t<4.6 else 1;lit=(1-dark)*pul+rat*.5;jx,jy=J[0]+rat*13*sin(t*63),J[1]-abs(rat*26*sin(t*19))
    def pos(t):
        if not t>10.4:return(jx+12*sin(t*6),jy+9*cos(t*7))
        u=t-10.4;return(J[0]-420*eo(u*.8)+90*sin(u*9)*exp(-u),J[1]-470*eo(u*1.1)+60*cos(u*9)*exp(-u))
    p=pos(t);hand=kf(t,(2.4,(100,60)),(3.0,(-330,-110)),(3.35,(-330,-120)),(4.0,(330,40)),(4.6,(440,80)),(5.1,(100,60)));lid=kf(t,(.2,.9),(.6,1.),(1.7,1.),(2.,.35),(4.7,.35),(5.5,1.),(8.,1.),(8.4,.25),(10.3,.0));capon=t>11.05
    def capat(x,y,s,r=0):c.save();c.translate(x,y);c.scale(s,s);c.rotate(r);capp(c,t);c.restore()
    def w(c):
        r=skia.Rect.MakeLTRB(1510,866,1690,892);c.drawRRect(skia.RRect.MakeRectXY(r,10,10),P(INK,1,14));c.drawRRect(skia.RRect.MakeRectXY(r,10,10),P('8A5136'));limb(c,1540,890,1532,960,0,'6B3A28',16);limb(c,1660,890,1668,960,0,'6B3A28',16)
        bed_back(c,BX,BY);D(c,t,cap=t<3.2)
        sheep(c,SX,SY,.9,t,look=look_at(SX,SY,.9,*((jx,jy) if not boom else p)) if t>1.8 else(0,0),lid=lid,legs=None,arms=None,mouth_='tiny' if t<1.8 or 5<t<8 else('smirk' if t<5 else('wavy' if t<10.4 else 'o')),blink=False,brow=.6 if 1.8<t<5 else(None if t<8 else -.6),er=(30,35) if not boom else(33,39),pr=11 if not boom else 7,red=.0,steam=2 if t>12 else 0)
        if 2.4<t<5.1:limb(c,SX+80*(1 if hand[0]>0 else -1),SY+10,SX+hand[0]*.9,SY+hand[1]*.9,-60 if hand[0]>0 else 50,'5E4C8C',20)
        if not boom:
            jar(c,jx,jy,1.05,rat*7*sin(t*41),1,lit)
            if 3.2<t<4.1 and not cap:capat(SX+hand[0]*.9,SY+hand[1]*.9+90*.6,.62,10)
            elif t>=3.2:
                hop=rat*60*abs(sin(t*13));capat(jx,jy+62-hop,.62,rat*14*sin(t*17))
        else:
            u=t-10.4;c.save();c.translate(J[0],J[1])
            for i in range(9):R=random.Random(i);a=R.uniform(-pi,0);q=560*u*R.uniform(.5,1);c.drawPath(path(('m',q*cos(a),q*sin(a)+620*u*u),(q*cos(a)+22,q*sin(a)+620*u*u+8),(q*cos(a)+6,q*sin(a)+620*u*u+26),'z'),P('DFF3FF',.8))
            c.restore()
            if not capon:v=u/.65;capat(lerp(jx,SX,v),lerp(jy,SY-20,v)-330*sin(pi*v),lerp(.62,.72,v),360*v)
            else:v=t-11.05;c.save();c.translate(SX,SY+24);c.scale(.62*(1+.25*exp(-v*7)*cos(v*22)),.62*(1-.25*exp(-v*7)*cos(v*22)));capp(c,t);c.restore()
        bed_front(c,BX,BY,1,t)
    def g(c):
        if not boom:
            firefly(c,p[0],p[1]+4,.8,t) if lit>.3 and t<3.6 else None;k=lit if t<4.6 else(1-dark);glow(c,jx,jy,(300+260*rat),'FFC83B',.55*k)
            if t>7.6:
                for i in range(8):a=i*pi/4+t*.7;c.drawPath(path(('m',jx,jy),(jx+cos(a-.1)*900*rat,jy+sin(a-.1)*900*rat),(jx+cos(a+.1)*900*rat,jy+sin(a+.1)*900*rat),'z'),P('FFE07A',.13*rat,mode=PLUS))
        else:ff(c,p,t,1.,trail=pos if t<12 else None);pow_(c,t-10.4,*J,2.)
    stage(c,cam,t,w,[(jx,jy,560+300*rat,WARM,.95*lit) if not boom else L(p,1.,520)],g)
ev(6,(.6,'sigh',.4),*[(.2+i*1.256,'blink',.35) for i in range(4)],(1.9,'eye1',.5),(2.5,'whoosh',.4),(3.2,'pop',.5),(4.1,'cloth',.6),(5.5,'sigh',.5),(7.5,'rattle',.8),(10.4,'burst',1.),(11.05,'flop',.8),(12.,'steam',.8))
# 8 ---------------------------------------------------------------- the chase
SP=880
def s8(c,t):
    X=t*SP;bounce=cl((t-6.2)/2.6);air=0<bounce<1;lake=t>11.4;log=cl((t-2.55)/.7)
    base=700;y=base;tl=.12
    if 0<log<1:y=base-190*sin(pi*log)
    if air:y=base-560*sin(pi*bounce)
    slow=air;walk=11.4<t<13.7;sink=cl((t-14.9)/.5);sx=860+60*sin(t*1.3);ph=t*15
    if lake:y=690+(10*abs(sin(ph)) if t<13.4 else 0);sx=kf(t,(11.4,870),(13.6,960))
    cam=Cam(960,540 if not air else 540-130*sin(pi*bounce),1.+.16*sm((t-13.6)/.8)*1.,.0,5*(not air and t<13.4),t)
    def pos(t):return(sx+430+60*sin(t*3.1),(y-120 if air else 560)+90*sin(t*4.3)) if t<13.6 else kf(t,(13.6,(sx+420,520)),(14.4,(sx+250,520)),(17,(sx+250,470)))
    p=pos(t);v=SP if t<13.4 else SP*max(0,1-(t-13.4)*3)
    m=(1100,370,300) if 5.8<t<9.2 else MOON
    if lake:X=11.4*SP+ (t-11.4)*SP if t<13.4 else 13.4*SP
    def world(c):
        c.save()
        if not lake:
            off=X%1200
            for k in range(-1,3):c.save();c.translate(k*1200-off,0);c.drawRect(skia.Rect.MakeLTRB(0,860,1201,1400),P('3F7F5A',sh=lin(0,850,0,1200,['7CC078','3F8A60','1B4040'])));R=random.Random(5);[c.drawPath(path(('m',x,880+yy),(x-10,866+yy,x-18,858+yy)),P('A6DE8C',.6,4)) for x,yy in [(R.uniform(0,1200),R.uniform(0,160)) for _ in range(46)]];c.restore()
            for tx in(700,2300,4100,8900):
                q=(tx*1.0-X)+960
                if -500<q<2400:tree(c,q,880,.9+.2*sin(tx),t,-14)
            q=2.95*SP-X+860
            if -300<q<2300:c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(q-110,800,q+110,880),40,40),P(INK,1,16));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(q-110,800,q+110,880),40,40),P('8A5136',sh=lin(0,800,0,880,['B97B52','6B3A28'])));c.drawOval(oval(q+92,840,22,38),P('E8B98A'));c.drawOval(oval(q+92,840,11,20),P('B97B52',1,4))
            q=6.2*SP-X+880;sqz=.45*exp(-abs(t-6.25)*9)
            if -300<q<2300:
                c.save();c.translate(q,885);c.scale(1+sqz*.4,1-sqz);limb(c,0,0,0,-70,0,'F3E3C8',56);pth=path(('m',-150,-60),(-140,-190,140,-190,150,-60),(0,-30,-150,-60),'z');shape(c,pth,'E5484D',10,sh=lin(0,-170,0,-40,['FF7A6B','C62F45']))
                for a,b,r in((-70,-100,20),(10,-130,26),(80,-90,18)):c.drawCircle(a,b,r,P('FFF3E0'))
                c.restore()
        else:
            sh=11.4*SP+250-X
            c.drawRect(skia.Rect.MakeLTRB(-600,858,2600,1500),P('2F5FA8',sh=lin(0,858,0,1300,['7FB0E6','3A6FB8','1B2F70'])))
            R=random.Random(9)
            for i in range(60):x=(R.uniform(0,2600)-X*.9)%2600-300;yy=R.uniform(880,1200);c.drawLine(x,yy,x+R.uniform(40,170),yy,P('DCEBFF',.35+.2*sin(t*3+i),4))
            if sh>-900:c.drawPath(path(('m',sh-1800,858),(sh,858),(sh+60,900,sh-40,1000,sh+20,1500),(sh-1800,1500),'z'),P('3F8A60'))
        c.restore()
        if not lake and not air:c.drawOval(oval(sx,884,150,18),P('07041A',.4,blur=9))
        look=look_at(sx,y,1,*p) if t<13.6 else((0,18) if t<14.3 else(0,0))
        if sink<1:
            c.save()
            if lake:c.clipRect(skia.Rect.MakeLTRB(-600,-900,2600,872+(0 if t<14.9 else 0)))
            sheep(c,sx,y+(330*ei(sink)),1.,t,look=look,legs=('air' if air or 0<log<1 else 'run') if t<13.5 else 'stand',ph=ph,arms=((-160,-60+60*sin(ph)),(165,-90+40*cos(ph))) if t<13.5 and not air else(((-190,-110+30*sin(t*9)),(190,-110-30*sin(t*9))) if air else((-120,70),(120,70)) if t<14.5 else((-110,70),(130,-120+16*sin(t*18)))),tilt=(.16+.05*sin(ph)) if t<13.5 and not air else(.5*sin(bounce*2*pi) if air else 0),mouth_='grit' if t<6.2 or 8.8<t<13.5 else('ah' if air else('flat' if t<14.5 else 'smile')),brow=.8 if t<13.5 and not air else -.5,drag=(26,0) if t<13.4 else(0,0),blink=False,lid=0 if t<14.4 else .3);c.restore()
        if lake and t<13.6:
            for i in range(10):u=(t*3.2+i*.1)%1;c.drawCircle(sx-40-190*u,872-110*sin(pi*u)*(.5+.5*sin(i*2.)**2),11*(1-u)+3,P('E6F4FF',.9))
        if not lake and not air:
            for i in range(6):u=(t*3+i/6)%1;c.drawCircle(sx-110-200*u,872-34*u,26*(1-u)+6,P('CFE6C8',.5*(1-u)))
        if sink>0:
            u=(t-15.05)
            for i in range(22):R=random.Random(i);a=R.uniform(-2.7,-.45);q=R.uniform(260,760);k=max(0,u);c.drawCircle(sx+q*cos(a)*k,870+q*sin(a)*k*1.5+1100*k*k,R.uniform(6,18),P('E6F4FF',.9 if k and 870+q*sin(a)*k*1.5+1100*k*k<880 else 0))
            for i in range(3):r=60+260*cl(u-.2*i);c.drawOval(oval(sx,880,r*1.6,r*.22),P('FFFFFF',.7*(1-cl((u-.2*i)/1.6))*(u>.2*i),5))
            if t>15.9:
                for i in range(4):u2=(t*1.6+i*.27)%1;c.drawCircle(sx-30+i*20,880-26*u2,5+7*u2,P('FFFFFF',.8*(1-u2),3))
    def g(c):
        ff(c,p,t,1.1,trail=lambda q:(pos(q)[0]-(t-q)*v*.8,pos(q)[1]))
        if lake:
            for i in range(12):yy=884+i*22;w_=(40+i*9)*(1+.3*sin(t*4+i));c.drawLine(1500-w_,yy,1500+w_,yy,P('FFF1C4',.34-.02*i,8,mode=PLUS))
            glow(c,p[0],930,170,'FFC83B',.25)
    # sky and hills scroll through a fake camera
    cc=Cam(cam.x,cam.y,cam.z,0,0,0)
    stage(c,cc,t,world,[L(p,.9,520)],g,moon_=m,tree_=None,gnd=False,fg=0,hill=False,amb=(.55,.6,.95)) if False else None
    sky(c,0,0,1);c.save();cc.on(c,.35)
    for x,yy,r,q in STARS:c.drawCircle((x-X*.02+500)%2920-500,yy,r,P('FFFFFF',.6+.4*sin(t*2+q)))
    moon(c,*m,t);c.restore()
    hills(c,0,cam.y-540,t,run=X*.8)
    c.saveLayer();c.save();cam.on(c);world(c);c.restore();c.saveLayer(None,skia.Paint(BlendMode=MOD));c.drawColor(I((.55,.6,.95)));c.save();cam.on(c);c.drawCircle(*p,560,P(WARM,1,mode=PLUS,sh=rad(*p,560,[(WARM,.9),(WARM,.5),(WARM,.16),(WARM,0)],[0,.3,.65,1])));c.restore();c.restore();c.restore()
    c.save();cam.on(c);g(c);c.restore()
    if not lake:
        grassfg(c,t,X*1.5,-.5,1100,150,60)
        for q in(1.25,4.6,9.9):
            x=960+(q-t)*SP*2.6
            if -400<x<2300:c.drawRect(skia.Rect.MakeLTRB(x-95,-20,x+95,1100),P('080B26',blur=5))
    if not air and t<13.4:
        R=random.Random(int(t*30))
        for i in range(9):yy=R.uniform(40,1040);x=R.uniform(-200,1900);c.drawLine(x,yy,x+R.uniform(160,420),yy,P('FFFFFF',.13,4))
    c.drawPaint(P('000000',sh=rad(W/2,H/2,1250,[('05031A',0),('05031A',0),('05031A',.5)],[0,.55,1])))
ev(7,(0,'run',.6),(2.55,'jump',.6),(3.25,'land2',.6),(6.2,'mush',1.),(6.5,'slide',.6),(8.8,'land2',.8),(11.5,'splashrun',.8),(13.5,'skid',.5),(14.3,'huh',.5),(14.95,'plop',1.),(16.,'bubbles',.7))
# 9 ---------------------------------------------------------------- wet
def s9(c,t):
    cam=Cam(960,590,kf(t,(0,1.25),(3,1.3),(9,1.36),(14,1.7)),0,16*(5.4<t<6.8),t);rise=sm((t-.8)/.8);out=t>2.2;x=kf(t,(2.2,1330),(4.2,960));sh=5.4<t<6.8;poof=t>6.8;u=t-6.8;puff=1. if not poof else kf(u,(0,.8),(.18,2.15,eo),(1.6,2.1),(2.5,1.08));wet=1. if not poof else 0;idea=t>10.2
    pf=(x+20,310) if idea else fl(t,x+(250 if t>4 else 60),470 if t>2.2 else 560,30,20)
    if t>9.2:pf=mix(fl(t,x+250,470,30,20),(x+4,612-222),sm((t-9.4)/.8))
    def w(c):
        c.drawPath(path(('m',1130,905),(1500,880,2900,888),(2900,1500),(1000,1500),(1180,1100,1130,905),'z'),P('2F5FA8',sh=lin(0,880,0,1300,['7FB0E6','3A6FB8','1B2F70'])))
        for i in range(10):yy=920+i*17;c.drawLine(1330-60-i*8+14*sin(t*3+i),yy,1390+i*9+14*sin(t*3+i),yy,P('FFFFFF',.22,4))
        if not out:
            c.save();c.clipRect(skia.Rect.MakeLTRB(0,0,2900,925));yy=1130-215*rise;sheep(c,1330,yy,.95,t,wet=1,legs=None,arms=None,lid=.42,mouth_='flat',look=(0,0) if t<1.6 else look_at(1330,yy,.95,*pf),brow=.3,blink=t>1.5);c.restore();c.drawOval(oval(1330,925,120+20*sin(t*3),14),P('FFFFFF',.6,5));c.drawOval(oval(1330,925,190+20*sin(t*3+1),22),P('FFFFFF',.3,4))
            if rise>.5:c.save();c.translate(1310,yy-128);c.drawOval(oval(0,0,56,15),P(INK,1,8));c.drawOval(oval(0,0,56,15),P('58B368'));c.drawCircle(18,-14,13,P('FF9DBB'));c.restore()
        else:
            ph=t*8;wk=t<4.2;jt=(26*sin(t*60) if sh else 0);sheep(c,x+jt*.4,720,.95 if not poof else .95,t,wet=wet,puff=puff,legs='run' if wk else 'stand',ph=-ph*.8,arms=((-86,96+10*sin(ph)),(86,96-10*sin(ph))) if not idea else((-110,60),(110,-150+8*sin(t*8))),lid=(.45 if t<5.2 else(1 if sh else 0)) if not idea else 0,mouth_=('sad' if t<5.2 else('wavy' if sh else('o' if u<1.8 else 'flat'))) if not idea else 'grin',tilt=.24*sin(t*46) if sh else(.05*sin(ph) if wk else .012*sin(t*40)*(t<5.4)),look=(0,0) if not 7.2<t<8.2 else((14*sin(t*7),0)),brow=-.5 if not idea else .8,blink=not sh,er=(30,35),pr=11 if not poof or u>1.9 else 6,ear=20*sin(t*50) if sh else 0,sq=.1*exp(-u*4)*cos(u*16) if poof else 0)
            if not poof:
                for i in range(6):q=(t*1.4+i/6)%1;c.drawCircle(x-80+i*32,740+140*q,6*(1-q)+2,P('BFE4FF',.9))
            if sh:
                R=random.Random(int(t*30))
                for i in range(46):a=R.uniform(0,2*pi);q=R.uniform(120,430);c.drawCircle(x+q*cos(a),690+q*.8*sin(a),R.uniform(4,12),P('DDF1FF',.9))
            if 0<u<.6:puffs(c,u,x,690,16,330,'FFFFFF',4,.6)
    def g(c):
        ff(c,pf,t,1.,flip=-1 if not idea and t>4 else 1)
        if idea:
            k=sm((t-10.2)/.2);glow(c,*pf,420*k+1,'FFE98A',.5*k)
            for i in range(10):a=i*pi/5+t*.8;c.drawLine(pf[0]+64*cos(a),pf[1]+64*sin(a),pf[0]+(100+14*sin(t*9+i))*cos(a),pf[1]+(100+14*sin(t*9+i))*sin(a),P('FFF3A8',k,8))
    stage(c,cam,t,w,[L(pf,1.,520)],g,tree_=(330,900,1.02))
ev(8,(.8,'bubbles',.5),(2.3,'splash',.5),*[(2.4+i*.4,'squish',.6) for i in range(5)],(5.4,'shake',.9),(6.8,'poof',1.),(8.4,'deflate',.6),(10.2,'idea',1.),(11.6,'proud',.6))
# 10 --------------------------------------------------------------- the machine
VX,VY=470,760;NZ=(735,560)
def vac(c,t,on,fill,lvl,rev=0,press=0):
    j=on*5;c.save();c.translate(VX+j*sin(t*71),VY+j*cos(t*63));k=1+.55*fill+.03*on*sin(t*40)
    for d in(-1,1):c.drawCircle(d*104,112,40,P(INK));c.drawCircle(d*104,112,30,P('4A4570'));c.drawCircle(d*104,112,12,P('C9C3E8'))
    c.save();c.translate(0,20);c.scale(k,k)
    p=path(('m',-120,80),(-180,-20,-150,-150,0,-160),(150,-150,180,-20,120,80),(60,104,-60,104,-120,80),'z');shape(c,p,'E2557F',10,sh=rad(50,-90,300,['FF9DB8','E2557F','A12F5E']))
    if fill>0:
        for i in range(12):R=random.Random(i);a=t*2+i;c.drawCircle(R.uniform(-70,70)+14*sin(a),R.uniform(-90,50)+14*cos(a),8,P('FFF3A8',.9*fill,blur=5))
        c.drawPath(p,P('FFE07A',.35*fill))
    c.restore();c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-100,30,100,108),18,18),P(INK,1,12));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-100,30,100,108),18,18),P('F3E9FF'))
    c.drawArc(oval(-46,92,34,34),180,180,False,P('B9AEE0',1,8));a=pi+pi*lvl+.06*sin(t*50)*on;c.drawLine(-46,92,-46+30*cos(a),92+30*sin(a),P('E63950',1,6));c.drawCircle(44,68,24,P(INK));c.drawCircle(44,68,17-3*press,P('5CE07A' if rev else 'E63950'))
    if rev:glow(c,44,68,80,'5CE07A',.6)
    c.restore()
    c.save();ws=on*10;h=path(('m',VX+70+j*sin(t*71),VY-120),(VX+90,VY-330+ws*sin(t*30),NZ[0]-150,NZ[1]+60+ws*sin(t*35),NZ[0]-40,NZ[1]+10));c.drawPath(h,P(INK,1,64));c.drawPath(h,P('6E67A8',1,46));m=skia.Paint(P('8F88C8',1,46));m.setStrokeCap(skia.Paint.kButt_Cap);m.setPathEffect(skia.DashPathEffect.Make([9,15],-t*160*on));c.drawPath(h,m)
    c.translate(*NZ);c.rotate(-24+3*on*sin(t*47));p=path(('m',-50,-26),(30,-34),(96,-74),(96,74),(30,34),(-50,26),'z');shape(c,p,'F0C27B',10,sh=lin(0,-70,0,70,['FFE3A8','C98A45']));c.drawOval(oval(96,0,20,72),P('241538'));c.restore()
SUCK=5.0
def s10(c,t):
    on=sm((t-SUCK)/1.)*(1-sm((t-20.4)/.3));lvl=kf(t,(5,0.),(6,.33),(10,.33),(10.6,.66),(14,.66),(14.6,1.));fill=kf(t,(8.4,0.),(9,.12),(14,.3),(19.6,.75),(20.,1.));mo=(NZ[0]+80,NZ[1]-34);drag=sm((t+.4)/3.4);slx=900+0
    bed=kf(t,(10.8,0.),(13.6,1.,ei));fly_=cl((t-13.2)/2.);gone=kf(t,(19.,0.),(20.1,1.,ei));dk=sm((t-19.7)/.45);bend=150*sm((t-10.4)/1.4)*(1+.1*sin(t*20))*(t<20.4)
    cam=Cam(kf(t,(0,820),(5,900),(10,900),(14.2,980)),kf(t,(0,610),(10,580),(14.5,430)),kf(t,(0,1.12),(5,1.05),(10,1.),(14.5,.80)),.0,on*(3+9*lvl),t)
    ox=-(1-drag)*760
    def pos(t):
        q=fl(t,1290,470,40,30)
        if t<6.2:return q
        u=cl((t-6.2)/2.2);st=q[0]-60*u+50*sin(t*19)*u,q[1]+30*sin(t*23)*u;v=ei(cl((t-7.6)/.85));return mix(st,mo,v)
    p=pos(t);inn=t>8.45
    def w(c):
        bx=1420-250*bed;by=880-20*abs(sin(t*20))*(0<bed<1);
        c.save();c.translate(bx,by);c.rotate(-7*bed*(1+.2*sin(t*18)));c.scale(.62,.62);bed_back(c,0,0);doz(c,-220,-292,.72,t,bubble=snore(t),stretch=0);bed_front(c,0,0,1,t,[(-530,60*bed,120)]) if t<13 else bed_front(c,0,0,1,t);c.restore()
        c.save();c.translate(ox,0);vac(c,t,on,fill,lvl);c.restore()
        if drag<1 or t<4:
            k=sin(t*7);sheep(c,VX+330+ox,705,.86,t,legs='run' if drag<1 else 'stand',ph=t*7,arms=((-150,20),(-130,50)) if drag<1 else((-110,60),(100,60)),mouth_='grit' if drag<1 else 'grin',tilt=.22 if drag<1 else 0,lid=.1,look=(10,0) if drag<1 else look_at(800,705,.86,*p),brow=.7,sq=.04*k*(drag<1),blink=False)
        else:
            aft=t>9.2;hang=t>14.2;X,Y=(NZ[0]-150,NZ[1]+150);sheep(c,X,Y+ (0),.86,t,legs='stand' if not hang else 'air',arms=((-96,10),(125,-120)) if not hang else((60,-150),(125,-120)),look=look_at(X,Y,.86,*(p if not inn else(1200,300 if t>14.5 else 700))),mouth_='grit' if t<8.5 else('grin' if t<10.2 else('o' if t<14 else 'ah')),brow=.9 if t<9.2 else -.8,lid=0,blink=False,er=(30,35) if t<10.4 else(34,40),pr=11 if t<10.4 else 6,tilt=.06*on*sin(t*37)+(.12*sin(t*9) if hang else 0),drag=(-22*on,0))
        # things on their way into the nozzle
        if t>10.2:
            R=random.Random(6)
            for i in range(70):
                t0=R.uniform(10.2,19.2);u=cl((t-t0)/R.uniform(.9,1.6));kd=i%5;x0,y0=R.uniform(900,2300),R.uniform(-150,860);
                if 0<u<1:
                    v=ei(u)*.6+u*.4;x=lerp(x0,mo[0],v);y=lerp(y0,mo[1],v)-90*sin(pi*u)*(1 if i%2 else -1);z=(1-v)*.9+.12
                    if kd==0:feather(c,x,y,z,t*400+i*40)
                    elif kd in(1,2):c.save();c.translate(x,y);c.rotate(t*300+i*30);c.scale(z,z);c.drawPath(path(('m',-24,0),(0,-24,24,0),(0,24,-24,0),'z'),P('6DB46C'));c.restore()
                    elif kd==3:c.save();c.translate(x,y);c.rotate(t*200+i*30);c.scale(z,z);[c.drawCircle(13*cos(a*1.257),13*sin(a*1.257),10,P('FFD3E4')) for a in range(5)];c.drawCircle(0,0,8,P('FFC53B'));c.restore()
                    else:slipper(c,x,y,z*.8,t*500) if i%10==4 else feather(c,x,y,z,t*300)
    S0=Cam(cam.x,cam.y,cam.z)
    def ex(c):pass
    def g(c):
        if not inn:ff(c,p,t,1.,trail=pos if t>6 else None)
        if on>0:
            c.save();c.translate(*mo);c.rotate(-24)
            for i in range(16):
                u=1-(t*1.9+i/16)%1;a=(i*137%100/100-.5)*.75;r=60+720*u;c.drawLine(r*cos(a),r*sin(a),(r+70*u+10)*cos(a*1.05),(r+70*u+10)*sin(a*1.05),P('E6F2FF',.42*on*(1-u)*min(1,u*5)+.05*on,3+5*u,mode=PLUS))
            for i in range(4):u=1-(t*1.3+i/4)%1;c.drawOval(oval(40+560*u,0,20+30*u,30+230*u),P('CFE4FF',.22*on*(1-u),5,mode=PLUS))
            c.restore()
        if fill>0:glow(c,VX,VY-20,220+380*fill,'FFC04A',.5*fill)
    # sky drawn by hand: every star has its own trip
    def sk(c):
        inv=((mo[0]-cam.x)*cam.z+960,(mo[1]-cam.y)*cam.z+540);z=1+(cam.z-1)*.35;mx,my=(inv[0]-960)/z+960+(cam.x-960)*.35,(inv[1]-540)/z+540+(cam.y-540)*.35
        for i,(x,y,r,q) in enumerate(STARS):
            t0=14.4+(i*37%100)/100*4.6;u=(t-t0)/1.1
            if u<=0:a=.55+.45*sin(t*1.6+q);jx=2*sin(t*40+i)*sm((t-14)/1);c.drawCircle(x+jx,y,r,P('FFFFFF',a))
            elif u<1:
                pt=lambda k:(lerp(x,mx,ei(k)*.75+k*.25)+120*sin(pi*k)*(1 if i%2 else -1),lerp(y,my,ei(k)*.75+k*.25)-60*sin(pi*k));a0=pt(max(0,u-.12));b=pt(u);c.drawLine(*a0,*b,P('DCE8FF',.8,r*1.5,mode=PLUS));c.drawCircle(*b,r*1.5,P('FFFFFF'));glow(c,*b,r*9,'BFD4FF',.6)
        M=MOON;wb=sm((t-16.4)/2.4)*(1-gone)
        if gone<1:
            x=lerp(M[0],mx,gone)+8*wb*sin(t*37);y=lerp(M[1],my,gone)+8*wb*cos(t*31);a=atan2(my-M[1],mx-M[0]);st=.35*wb+1.3*sin(pi*cl(gone*1.1));moon(c,x-60*wb,y+20*wb,M[2]*(1-gone*.9),t,1,1+st,1/(1+st*.7),a*57.3)
    sky(c,0,0,1);c.save();cam.on(c,.35);sk(c);c.restore()
    c.save();z=1+(cam.z-1)*.4;c.translate(W/2,H/2);c.scale(z,z);c.translate(-W/2,-H/2);hills(c,cam.x-960,cam.y-540,t);c.restore()
    am=mix((.50,.55,.92),(.30,.33,.62),sm((t-15)/4));c.saveLayer();c.save();cam.on(c);tree(c,-10,900,1.02,t,bend);ground(c,t);w(c);c.restore();c.saveLayer(None,skia.Paint(BlendMode=MOD));c.drawColor(I(am));c.save();cam.on(c)
    for x,y,r,k in(((*p,480,.95),) if not inn else())+((VX,VY-20,300+500*fill,.9*cl(fill*1.6)),):c.drawCircle(x,y,r,P(WARM,1,mode=PLUS,sh=rad(x,y,r,[(WARM,k),(WARM,k*.5),(WARM,k*.16),(WARM,0)],[0,.3,.65,1])))
    c.restore();c.restore();c.restore();c.save();cam.on(c);g(c);c.restore();grassfg(c,t,0,-.9*on*(lvl+.2),1100,130)
    c.drawPaint(P('000000',sh=rad(W/2,H/2,1250,[('05031A',0),('05031A',0),('05031A',.5)],[0,.55,1])))
    if t>20:c.drawColor(I('000000',sm((t-20.1)/.5)))
ev(9,(0,'squeak',.6),(1.,'squeak',.6),(2.,'squeak',.6),(3.,'clunk',.8),(5.,'vac',1.),(8.45,'gulp',1.),(9.2,'proud',.5),(10.2,'clunk',.7),(14.3,'clunk',.8),(14.6,'stars',.8),(20.05,'gulp2',1.),(20.4,'poweroff',.9))
# 11 --------------------------------------------------------------- the dark
CR=[(420,700,'frog','7CC26A'),(1500,730,'owl','C79A6B'),(700,820,'bun','F0D9E8'),(1300,850,'frog','8AD0B0'),(1700,560,'owl','B58BC9'),(250,520,'owl','D9A46B'),(700,590,'bun','E8E0D0')]
def crit(c,x,y,kind,col,t,s=1.,happy=0,lid=0.,look=(0,0),body=1):
    c.save();c.translate(x,y);c.scale(s,s)
    if body:
        if kind=='bun':
            for d in(-1,1):c.save();c.rotate(d*14+4*sin(t*3));c.drawOval(oval(d*22,-104,17,52),P(INK,1,14));c.drawOval(oval(d*22,-104,17,52),P(col));c.drawOval(oval(d*22,-100,8,36),P('F49AB5'));c.restore()
        if kind=='owl':
            for d in(-1,1):shape(c,path(('m',d*22,-62),(d*66,-98),(d*62,-34),'z'),col,8)
        if kind=='frog':
            for d in(-1,1):c.drawCircle(d*30,-62,34,P(INK));c.drawCircle(d*30,-62,27,P(col))
        b=path(('m',-66,60),(-84,-90,84,-90,66,60),(20,80,-20,80,-66,60),'z');shape(c,b,col,8,sh=rad(20,-40,140,[mix(rgb(col),(1,1,1),.35),col,mix(rgb(col),(.2,.1,.35),.4)],[0,.5,1]))
        if kind=='owl':c.drawPath(path(('m',-8,-6),(8,-6),(0,12),'z'),P('FFB02E'))
        c.drawPath(path(('m',-16,22),(0,36 if happy else 10,16,22)) if kind!='owl' else path(('m',0,0),(0,0)),P(INK,1,6))
    ey=-62 if kind=='frog' else -26
    for d in(-1,1):
        if lid>=1:c.drawPath(path(('m',d*30-16,ey),(d*30,ey+14,d*30+16,ey)),P(INK,1,6))
        else:eye(c,d*30,ey,20,22,look,lid,9,face=col)
    c.restore()
def eyes_only(c,x,y,s,look,lid,pr,er=(30,35)):
    c.save();c.translate(x,y);c.scale(s,s)
    for d in(-1,1):
        rx,ry=er;h=ry*(1-lid);
        if h>1:c.save();q=skia.Path();q.addRect(skia.Rect.MakeLTRB(-120,-26-ry+2*ry*lid,120,60));c.clipPath(q);c.drawOval(oval(d*36,-26,rx,ry),P('FFFFFF'));c.drawCircle(d*36+look[0],-26+look[1],pr,P('05031A'));c.restore()
    c.restore()
def s11(c,t):
    c.drawColor(I('020108'));cam=Cam(960,600,kf(t,(0,1.6),(5,1.15),(9.6,1.05),(12.4,1.3),(18,1.2)),0,0,t);lit=sm((t-11.2)/1.6);scare=cl((t-5.2)/.6);sx,sy=960,690
    lid=1. if t<1.2 or 2.1<t<2.25 or 2.5<t<2.62 or 6.7<t<6.8 else 0;lk=kf(t,(2.8,(0,0)),(3.1,(-15,0)),(3.9,(-15,0)),(4.2,(15,0)),(4.9,(15,0)),(5.1,(0,0)),(5.6,(-16,2)),(6.2,(16,2)),(6.9,(-16,-6)),(7.5,(14,-4)),(8.,(0,0)));tr=5*scare*sin(t*55)*(t<11.6)
    hand=kf(t,(11.,(1440,545)),(11.8,(1400,500)),(12.7,(1150,560)),(13.5,(960,662)));p=(hand[0]+3*sin(t*3),hand[1]-6+3*cos(t*4)) if t<13.6 else mix((960,656),nose(960,690,1.),sm((t-13.6)/.7));hap=t>13.2
    if lit<=0:
        c.save();cam.on(c);eyes_only(c,sx+tr,sy-18,1.,lk,lid,11-5*scare,(30+4*scare,35+5*scare))
        for i,(x,y,k,col) in enumerate(CR):
            t0=5.2+i*.36
            if t>t0:l=1-cl((t-t0)/.12);l=1. if (t*.8+i*.37)%2.3<.1 else l;dx=(960-x)*.02;eyes_only(c,x,y+(36 if k!='frog' else 0)*0-(0 if k!='frog' else 36),.74,(dx*.6+3*sin(t*2+i),4),l,8,(20/.74*.74*1.35,22*1.35))
        c.restore();return
    def w(c):
        c.save();c.translate(650,-60);vac(c,t,0,.9,1,1 if t>15.6 else 0,1 if t>17.1 else 0);c.restore()
        for i,(x,y,k,col) in enumerate(CR):
            g=sm((t-14.2)/1.6);X=lerp(x,[640,1290,740,1190,1400,530,560][i],g);Y=lerp(y,[770,770,850,850,700,690,850][i],g)
            if i in(5,4,0,1,6):crit(c,X,Y+(-10*abs(sin(t*7+i))*g),k,col,t,1.,hap,0,((960-X)*.012,2))
        sheep(c,sx+tr*(1-lit),sy,1.,t,look=look_at(sx,sy,1,*p),legs='stand',arms=((-40,70),(50 if t<13.6 else 40,72)) if t<15.6 else((-110,70),kf(t,(15.6,(110,64)),(16.4,(190,50)),(17.0,(190,50)),(17.15,(196,74)))),mouth_='wavy' if t<12.4 else 'smile',brow=-.8 if t<14 else 0,er=(34,40) if t<12.6 else(30,35),pr=6 if t<12.2 else 13,blink=t>12.6,ear=-16 if t<12.4 else 0,puff=1.02+.02*sin(t*3))
        for i,(x,y,k,col) in enumerate(CR):
            g=sm((t-14.2)/1.6);X=lerp(x,[640,1290,740,1190,1400,530,560][i],g);Y=lerp(y,[770,770,850,850,700,690,850][i],g)
            if i in(2,3):crit(c,X,Y+(-10*abs(sin(t*7+i))*g),k,col,t,1.,hap,0,((960-X)*.012,-6))
        pass
    def g(c):
        if lit<1:
            c.saveLayerAlpha(None,int(255*(1-lit)));eyes_only(c,sx+tr,sy-18,1.,look_at(sx,sy,1,*p)[1],lid,6,(34,40))
            for i,(x,y,k,col) in enumerate(CR):eyes_only(c,x,y-(36 if k=='frog' else 0),.74,((960-x)*.012,3),0,8,(27,29.7))
            c.restore()
        ff(c,p,t,.95,mood='happy');b=sm((t-15.6)/.4);glow(c,1164,768,130*b+1,'5CE07A',.5*b*(.7+.3*sin(t*9)))
    r=140+760*sm((t-11.2)/3.4);stage(c,cam,t,w,[(*p,r,'FFCF78',lit),(*p,r*1.5,'FF9E4A',.45*lit),(1164,768,150,'5CE07A',.6*sm((t-15.6)/.4))],g,amb=(.02,.02,.05),stars=0,moon_=None,sky_=False,hill=False,tree_=None,fg=0,vig=.4)
ev(10,(1.2,'eye1',.5),(2.8,'cricketstop',.2),(3.1,'creak',.5),(4.2,'creak',.5),*[(5.2+i*.36,'eyes%d'%i,.6) for i in range(7)],(5.4,'heart',.9),(8.6,'rattle2',.6),(11.2,'glowup',.9),(13.6,'land',.5),(14.4,'aww',.6),(15.7,'huh',.4),(17.15,'click',1.))
# 12 --------------------------------------------------------------- the sky comes back
def s12(c,t):
    mo=(960,700);cam=Cam(960,kf(t,(0,600),(3,420),(13,380)),kf(t,(0,1.),(3,.76),(13,.70)),0,14*exp(-t*.9)*(t>.2),t);z=1+(cam.z-1)*.35;m=((mo[0]-cam.x)*cam.z,(mo[1]-cam.y)*cam.z);ox,oy=m[0]/z+960+(cam.x-960)*.35,m[1]/z+540+(cam.y-540)*.35;amb=mix((.05,.05,.12),(.52,.57,.95),sm((t-1.)/3.6))
    sky(c,0,0,1);c.drawColor(I('020108',1-sm((t-.4)/3.)));c.save();cam.on(c,.35)
    au=sm((t-4.5)/3)
    if au>0:
        for k,(col,yy) in enumerate((('5CF2B0',150),('7AD8FF',90),('C08CFF',30))):
            for j in range(100):
                x=-350+j*28;y0=yy+70*sin(x/330+t*.5+k)+24*sin(x/120+t);h=230+70*sin(x/90+t*.9+k);q_=P(col,1,mode=PLUS,sh=lin(0,y0-h,0,y0+30,[(col,0),(col,.24*au),(col,0)],[0,.8,1]));q_.setAntiAlias(False);c.drawRect(skia.Rect.MakeLTRB(x,y0-h,x+28,y0+30),q_)
    for i,(x,y,r,q) in enumerate(STARS):
        t0=.3+(i*37%100)/100*4.6;u=(t-t0)/1.2
        if u>=1:a=.6+.4*sin(t*2+q);c.drawCircle(x,y,r,P('FFFFFF',a));(glow(c,x,y,r*7,'BFD4FF',.6*a) if r>3 else None)
        elif u>0:
            f=lambda k:(lerp(ox,x,eo(k))+220*sin(pi*k)*sin(i),lerp(oy,y,eo(k))-160*sin(pi*k));a0=f(max(0,u-.16));b=f(u);col=['FFFFFF','FFE98A','9BE8FF','FFB3D1'][i%4];c.drawLine(*a0,*b,P(col,.75,r*2,mode=PLUS));c.drawCircle(*b,r*1.8,P('FFFFFF'));glow(c,*b,r*10,col,.6)
    u=cl((t-3.2)/1.3)
    if t>3.2:
        s=1+.32*exp(-(t-4.5)*4)*cos((t-4.5)*14) if t>4.5 else 1;moon(c,lerp(ox,MOON[0],eo(u)),lerp(oy,MOON[1],eo(u))-200*sin(pi*u),MOON[2]*(.1+.9*eo(u))*s,t)
    c.restore();c.save();zz=1+(cam.z-1)*.4;c.translate(W/2,H/2);c.scale(zz,zz);c.translate(-W/2,-H/2);c.saveLayer();hills(c,0,cam.y-540,t);c.saveLayer(None,skia.Paint(BlendMode=MOD));c.drawColor(I(mix((.05,.05,.12),(1,1,1),sm((t-1)/3.5))));c.restore();c.restore();c.restore()
    p=fl(t,1120,520,60,40)
    def w(c):
        c.save();c.translate(1560,885);c.scale(.6,.6);bed_back(c,0,0);doz(c,-220,-292,.72,t,bubble=snore(t));bed_front(c,0,0,1,t);c.restore()
        for i,(x,k,col) in enumerate(((170,'owl','B58BC9'),(310,'frog','7CC26A'),(450,'bun','F0D9E8'),(1210,'bun','E8E0D0'),(1330,'frog','8AD0B0'))):crit(c,x,850-16*abs(sin(t*5+i)),k,col,t,.8,1,0,(3,-10))
        s=dict(look=(-2,-17),mouth_='ah' if t<7 else 'smile',brow=-.7,blink=t>5);sheep(c,625,740-14*abs(sin(t*5))*(t>4.6),.8,t,arms=((-110,60),(120,-130)) if t<4.6 else((-150,-100),(150,-100)),**s)
        c.save();c.translate(490,55);vac(c,t,1. if t<5 else 0,1-sm(t/5)*.98,1,1);c.restore() if True else None
    c.saveLayer();c.save();cam.on(c);tree(c,130,900,1.02,t);ground(c,t);w(c);c.restore();c.saveLayer(None,skia.Paint(BlendMode=MOD));c.drawColor(I(amb));c.save();cam.on(c)
    f=exp(-max(0,t-3.4)*.8);jy=700
    for x,y,r,k,col in((960,jy-200,900,.95*f,'BFD8FF'),(*p,420,.9,WARM)):c.drawCircle(x,y,r,P(col,1,mode=PLUS,sh=rad(x,y,r,[(col,k),(col,k*.55),(col,k*.18),(col,0)],[0,.3,.65,1])))
    c.restore();c.restore();c.restore();c.save();cam.on(c)
    if t<5.4:
        k=min(1,t*4)*(1-sm((t-4.4)/1));X,Y=1225+80,615-34
        for i in range(60):u=(t*2.1+i/60)%1;a=-pi/2-.62+.24*sin(i*2.4)*u;col=['FFFFFF','FFE98A','9BE8FF','FFB3D1'][i%4];c.drawCircle(X+1100*u*cos(a)-0,Y+1100*u*sin(a),5+10*u,P(col,k*(1-u),mode=PLUS))
        glow(c,X,Y,330*k+1,'FFFFFF',.7*k)
    ff(c,p,t,1.);c.restore();grassfg(c,t,0,0,1100,120);c.drawPaint(P('000000',sh=rad(W/2,H/2,1250,[('05031A',0),('05031A',0),('05031A',.45)],[0,.55,1])))
    if t<.25:c.drawColor(I('FFFFFF',1-t/.25))
ev(11,(0,'burst',1.),(0,'starsout',1.),(4.4,'moonpop',1.),(5.2,'cheer',.6))
# 13 --------------------------------------------------------------- night light
def s13(c,t):
    cam=Cam(kf(t,(0,1130),(10,1010)),kf(t,(0,610),(10,570)),kf(t,(0,1.75),(10,1.06)));n=nose();b=.62+.38*sin(2*pi*t/3.2);lid=kf(t,(.4,.35),(1.8,1.));dn=sm((t-7.6)/2.6)*.28
    def w(c):
        bed_back(c,BX,BY)
        crit(c,420+110,560-190,'owl','B58BC9',t,.62,1,1);D(c,t);sheep(c,SX,SY,.9,t,lid=lid,look=look_at(SX,SY,.9,*n),legs=None,arms=None,mouth_='smile',brow=None if t>1.5 else 0,blink=False,head=(0,4*sin(2*pi*t/3.2)));crit(c,965,672,'bun','F0D9E8',t,.62,1,1);bed_front(c,BX,BY,1,t);crit(c,560,818,'frog','7CC26A',t,.6,1,1);crit(c,1400,826,'bun','E8E0D0',t,.6,1,1)
    q=(n[0],n[1]-2+3*sin(2*pi*t/3.2));stage(c,cam,t,w,[(*q,360+60*b,WARM,.55+.35*b)],lambda c:ff(c,q,t,.6,.45+.5*b,mood='sleep'),dawn=dn)
    for i in range(3):
        u=(t*.34+i/3)%1;x,y=cam.pt(SX+90+70*u+16*sin(u*9),SY-120-170*u);text(c,'z',x,y,40+50*u,'FFFFFF',.8*(1-u)*sm((t-2)/1),10)
ev(12,(.4,'sigh',.5))
# 14 --------------------------------------------------------------- morning
def s14(c,t):
    dawn=kf(t,(0,.28),(3.2,1.));sy=kf(t,(.4,900),(5.5,300));cl_=t>6.6;cam=Cam(kf(t,(0,960),(5.6,960),(7.2,1180)),kf(t,(0,560),(5.6,560),(7.2,600)),kf(t,(0,1.),(5.6,1.04),(7.2,2.0),(10.4,2.12),(10.9,1.12))) if t<12.6 else Cam(960,480,1.02,0,40*exp(-(t-12.75)*6)*(t>12.75),t)
    wake=t>2.8;yn=2.8<t<4.6;sun_=(1590,sy,140);sl=(kf(t,(1.2,1.),(1.6,.55),(2.0,1.),(2.6,.45),(4.2,.2)));tw=(t>8) and (t*1.7)%1<.12;hand=kf(t,(9.6,(110,70)),(10.0,(140,40)),(10.5,(160,-160)));smack=t>12.75
    def sun(c):
        x,y,r=sun_;q=1+.02*sin(t*3)
        for i in range(16):a=i*pi/8+t*.12;c.drawPath(path(('m',x,y),(x+2200*cos(a-.07),y+2200*sin(a-.07)),(x+2200*cos(a+.07),y+2200*sin(a+.07)),'z'),P('FFF3B0',.16*dawn))
        glow(c,x,y,700,'FFC45A',.6*dawn);glow(c,x,y,330,'FFF3C0',.8*dawn);c.drawCircle(x,y,r*q,P('FFE36B',sh=rad(x+30,y-40,r*1.5,['FFFBE0','FFE36B','FFB02E'])))
        if t>5:
            for d in(-1,1):c.drawPath(path(('m',x+d*50-20,y-12),(x+d*50,y-36,x+d*50+20,y-12)),P('B5651D',1,9))
            c.drawPath(path(('m',x-46,y+26),(x,y+78,x+46,y+26)),P('B5651D',1,9))
    def w(c):
        up=cl((t-10.9)/.5)*(t>10.9);bed_back(c,BX,BY);
        doz(c,740,588-50*sm((t-2.8)/.5)*(t<12.9),.72,t,lid=1. if t<4.4 else .12,mouth_='o' if t<2.8 else('yawn' if yn else 'smile'),bubble=snore(t) if t<2.5 else 0,arms=None if t<2.8 or t>6 else((-230,-150+10*sin(t*9)),(230,-150-10*sin(t*9))),stretch=0,sq=-.06*sm((t-2.8)/.5)*(t<4.8),look=(0,0) if t<9.8 else(16,-6))
        if t<10.9:
            sheep(c,SX,SY,.9,t,lids=(sl,sl if not tw else .7) ,look=(0,0) if t<9.2 else(-14 if t<9.6 else 0,0),legs=None,arms=None if t<9.8 else(None,hand),mouth_='flat' if t>1.6 else 'smile',red=sm((t-3)/3)*1.,brow=0 if t<9.6 else .9,blink=False,low=.22*sm((t-3)/2),pr=8,er=(33,38),puff=1.1,head=(0,0))
            if t>10.0:slipper(c,SX+.9*160,SY-kf(t,(10.0,-60.),(10.5,136.,bk)),.92,10)
            bed_front(c,BX,BY,1,t)
        else:
            u=t-10.9;x=kf(t,(10.9,1180),(11.5,1130),(12.4,1130),(12.75,1440));y=kf(t,(10.9,560),(11.3,470),(12.3,500),(12.75,330,eo),(13.4,330));a=kf(t,(11.3,0.),(12.3,1.),(12.75,-1.,ei),(13.2,-1.));bed_front(c,BX,BY,1,t) if 0 else None
            hx,hy=lerp(120,-30,a*.5+.5) if a<0 else -30+40*(1-a),lerp(-60,-210,a*.5+.5);sheep(c,x,y,.9,t,look=look_at(x,y,.9,sun_[0],sun_[1]),legs='air' if t>12.45 else 'stand',arms=((-150,30),(hx,hy)),mouth_='grit',red=1.,low=.22,pr=8,er=(33,38),brow=1.,blink=False,tilt=lerp(.25,-.25,a*.5+.5),puff=1.1);c.save();c.translate(x,y);c.scale(.9,.9);c.rotate(lerp(.25,-.25,a*.5+.5)*57.3);slipper(c,hx,hy+14,1.15,lerp(75,-50,a*.5+.5));c.restore();bed_front(c,BX,BY,1,t)
    def g(c):
        if t<3.4:q=(nose()[0]+kf(t,(1.6,0.),(3.4,520.)),nose()[1]-kf(t,(1.6,0.),(3.4,420.)));ff(c,q,t,.85,.7*(1-sm(t/3)),mood='sleep' if t<1.6 else 'happy',halo=1-dawn*.6)
        ting(c,SX+175,SY-262,t-10.5,1.2);pow_(c,t-12.75,sun_[0],sun_[1],2.6)
    sky(c,0,0,1,dawn=dawn);c.save();cam.on(c,.35)
    for x,y,r,q in STARS:c.drawCircle(x,y,r,P('FFFFFF',cl(1-dawn*1.1)*.8))
    moon(c,*MOON,t,cl(1-dawn*1.3));c.restore();c.save();zz=1+(cam.z-1)*(.4 if t<10.9 or cam.z<1.2 else .4);c.translate(W/2,H/2);c.scale(zz,zz);c.translate(-W/2,-H/2);sun(c) if t<12.75 or t<12.9 else None;hills(c,cam.x-960,cam.y-540,t,dawn);c.restore()
    c.saveLayer();c.save();cam.on(c);tree(c,330,900,1.02,t);ground(c,t);w(c);c.restore();c.saveLayer(None,skia.Paint(BlendMode=MOD));c.drawColor(I(mix(AMB,(1,.96,.9),dawn)));c.restore();c.restore();c.save();cam.on(c);g(c);c.restore()
    if dawn>.6:c.drawPaint(P('FFFFFF',1,mode=PLUS,sh=rad(1590,sy,1300,[('FFD98A',.22*dawn),('FFB46A',.07*dawn),('FFB46A',0)])))
    grassfg(c,t,(cam.x-960)*1.4,0,1100,130*cam.z**.5,col=mix(rgb('0E1433'),rgb('1F4A44'),dawn))
    if t>12.95:c.drawColor(I('000000',1 if t>13.02 else .6))
ev(13,(.6,'dawn',.9),(2.8,'yawn',.8),(4.6,'birds2',.7),(5.4,'sunpop',.6),(8.1,'twitch',.5),(9.2,'twitch',.5),(10.0,'rise',.5),(10.5,'ting',1.),(10.9,'jump',.6),(12.3,'whoosh',.9),(12.75,'whackbig',1.),(13.,'poweroff',.8))
# 15 --------------------------------------------------------------- the end
def s15(c,t):
    c.drawColor(I('05031A'));k=sm((t-.9)/.4)
    lid=1. if t<.35 or 1.6<t<1.72 else 0.
    p=kf(t,(.9,(2050,300)),(2.1,(1180,420)),(3.,(960,770)),(6,(960,770)));p=(p[0]+16*sin(t*5),p[1]+10*cos(t*6))
    a=sm((t-2.)/.8)*(1-sm((t-5.2)/.7))
    text(c,'THE END',960,430,230,'FFD54A',.5*a,blur=30,mode=PLUS);text(c,'THE END',960,430,230,'FFF3B8',a,24);text(c,'good night',960,600,64,'CFC7EE',a*sm((t-2.8)/.6))
    if t<2.2:eyes_only(c,960,560,1.2,look_at(960,580,1.2,*p)[0] if t>1 else(0,0),lid,8,(33,38))
    ff(c,p,t,1.6,1-sm((t-5.3)/.5),trail=lambda q:(kf(q,(.9,(2050,300)),(2.1,(1180,420)),(3.,(960,770)))[0]+16*sin(q*5),kf(q,(.9,(2050,300)),(2.1,(1180,420)),(3.,(960,770)))[1]+10*cos(q*6))) if t>.8 and t<5.9 else None
ev(14,(.35,'eye1',.6),(1.,'fly',.6),(2.1,'theend',.8),(5.4,'blinkoff',.6))
S=[(11,s1),(13.6,s2),(13,s3),(12.4,s4),(17.6,s5),(12.6,s6),(13,s7),(16.8,s8),(13,s9),(21.2,s10),(17.8,s11),(10,s12),(10.4,s13),(13.6,s14),(6.4,s15)]
if __name__=='__main__':render(S)
