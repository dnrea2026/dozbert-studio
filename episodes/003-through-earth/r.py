import sys;sys.path.insert(0,'../../studio')
from dozbert import *
T,LN,B=load();A=lambda i:LN[i]['a']
WH=(1,1,1);YE=hx('FFE036')
def globe(c,x,y,r,p=None,spots=1):
    ell(c,x,y,r,r);fs(c,hx('3FA9F5'),12)
    ell(c,x,y,r*.93,r*.93);fs(c,hx('B5673A'),0);ell(c,x,y,r*.86,r*.86);fs(c,hx('F0803C'),0);ell(c,x,y,r*.54,r*.54);fs(c,hx('FFB636'),0);ell(c,x,y,r*.24,r*.24);fs(c,hx('FFF3B0'),0)
    c.rectangle(x-r*.06,y-r,r*.12,2*r);c.set_source_rgb(*OUT);c.fill()
    if p is not None:ell(c,x,y+r*p,17,17);fs(c,hx('FF3B6B'),7,WH)
def tun(c,sc,wall,dark,rock,inner=hx('2A1B45'),x0=235,x1=845,glow=0):
    c.set_source_rgb(*inner);c.paint()
    for i in range(-1,9):                       # rings on the back wall of the tunnel
        y=i*260+(-sc*.7)%260;c.move_to(x0,y);c.curve_to(x0+140,y+60,x1-140,y+60,x1,y);c.set_line_width(20);c.set_source_rgba(*lerpc(inner,wall,.28),1);c.stroke()
    for sd in(-1,1):
        e=x0 if sd<0 else x1;o=-60 if sd<0 else W+60
        c.move_to(o,-60)
        ys=range(-60,2060,36)
        for y in ys:
            q=y+sc;c.line_to(e+13*sin(q/47)+8*sin(q/19+sd),y)
        c.line_to(o,2060);c.close_path();fs(c,wall,16)
    k0=math.floor(sc/150)
    for k in range(k0-1,k0+15):                  # stones fixed to the wall
        R=random.Random(k*7+3)
        for sd in(-1,1):
            x=R.uniform(20,x0-75) if sd<0 else R.uniform(x1+75,W-20);y=k*150-sc+R.uniform(0,90);a=R.uniform(20,46)
            ell(c,x,y,a,a*.72,R.uniform(-.5,.5));fs(c,rock if R.random()<.5 else dark,8)
    if glow:
        for sd,x in((1,x0),(-1,x1)):
            g=C.LinearGradient(x,0,x+sd*150,0);g.add_color_stop_rgba(0,1,.75,.25,glow);g.add_color_stop_rgba(1,1,.75,.25,0);c.set_source(g);c.rectangle(min(x,x+sd*150),0,150,H);c.fill()
def lerpc(a,b,x):return tuple(lerp(p,q,x) for p,q in zip(a,b))
def streaks(c,t,n=14,sp=3400,a=.6,seed=1,col=WH,x0=270,x1=810):
    R=random.Random(seed)
    for i in range(n):
        x=R.uniform(x0,x1);L=R.uniform(130,430);y=H+400-((R.uniform(0,2400)+t*sp*R.uniform(.8,1.2))%(H+900));rr(c,x,y,R.uniform(6,13),L,3);c.set_source_rgba(*col,a);c.fill()
BRN=(hx('A5673F'),hx('7E4A2D'),hx('C98A58'))
FLAP=lambda t,a=0:((-185,-120+26*sin(t*21+a)),(185,-120-26*sin(t*21+a)))
def fall0(c,tau):
    tun(c,tau*2300,*BRN);streaks(c,tau,14)
    guy(c,540+14*sin(tau*5),860+18*sin(tau*4),1.12,tau+9.2,lid=0,pr=13,mouth='o',tilt=pi+.35*sin(tau*2.4)+tau*.25,arms=FLAP(tau),blink=False)
def s0(c,t,g):
    fall0(c,t);globe(c,925,560,105,-.75+.08*t);badge(c,'NO, REALLY',t-.95,YE)
def hills(c,sky,sun,h1,h2,g):
    c.set_source_rgb(*sky);c.paint();ell(c,880,480,92,92);fs(c,sun,12)
    c.move_to(-50,1300);c.curve_to(150,820,420,840,620,1060);c.curve_to(760,860,980,860,1150,1100);c.line_to(1150,1940);c.line_to(-50,1940);c.close_path();fs(c,h1)
    floor(c,g,1130)
def hole(c,x,y,w,front=0):
    ell(c,x,y,w,w*.24);fs(c,hx('1D1230'),14,hx('6B4427'))
def tree(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);limb(c,[(0,0),(5,-90),(0,-170)],hx('8A5A3A'),34)
    for p in(1,0):
        for a,b,q in((-70,-220,75),(70,-220,75),(0,-290,85),(0,-200,70)):ell(c,a,b,q+10*p,q+10*p);c.set_source_rgb(*(OUT if p else hx('3E9B4F')));c.fill()
    for a,b in((-80,-240),(-20,-300),(50,-270),(85,-200),(0,-210),(-50,-180)):ell(c,a,b,17,17);fs(c,hx('FF9A2E'),6)
    c.restore()
def sign(c,x,y,l1,l2,r=-.04):
    c.save();c.translate(x,y);c.rotate(r);c.rectangle(-13,0,26,240);fs(c,hx('8A5A3A'),10);rr(c,-165,-110,330,180,18);fs(c,hx('F4D9A0'),12);txt(c,l1,0,-55,52,OUT);txt(c,l2,0,20,50,hx('C23B3B'));c.restore()
def s1(c,t,g):
    hills(c,hx('FFC46B'),hx('FFF0A8'),hx('D98A4E'),None,hx('E9B566'));tree(c,150,1210,1.15);sign(c,860,980,'MAGIC HOLE','no air inside')
    hole(c,520,1240,230)
    u=t-.95
    if u<0:
        x=lerp(230,520,ease(t/.8));y=1000-170*sin(pi*cl(t/.8))-60;guy(c,x,y,.85,t,lid=.2,mouth='smile',arms=((-190,-60),(190,-60)) if t<.8 else((-190,150),(190,150)),blink=False,look=(0,0) if t<.8 else(0,22))
    else:
        c.save();c.rectangle(-50,-50,1200,1290);ell(c,520,1240,223,50);c.set_fill_rule(C.FILL_RULE_WINDING);c.clip()
        guy(c,520,940+2600*max(0,u-.12)**2,.85,t,lid=0,pr=12,mouth='o',look=(0,-20) if u>.15 else(0,24),arms=((-150,-170),(150,-170)),blink=False);c.restore()
    badge(c,'SPAIN',t,WH,y=330)
def s2(c,t,g):
    sc=t*900;tun(c,sc,*BRN);streaks(c,t,8,2200,.45,3)
    # borehole beside the tunnel, ending in a drill bit
    end=1130-max(0,t-1.2)*330;end=max(end,560)
    c.rectangle(66,-50,92,end+50);fs(c,hx('241538'),12);c.rectangle(92,-50,40,end-20);fs(c,hx('B9C4D8'),9)
    c.save();c.translate(112,end-40);rr(c,-46,-50,92,60,12);fs(c,hx('8D9AB3'));c.move_to(-46,10);c.line_to(0,92);c.line_to(46,10);c.close_path();fs(c,hx('E7B53C'));c.restore()
    # surprised fossil on the other wall
    y=2150-t*760
    if -200<y<2100:
        c.save();c.translate(958,y);ell(c,0,0,76,68);fs(c,hx('FFF3DC'));rr(c,-40,38,80,54,16);fs(c,hx('FFF3DC'))
        for d in(-1,1):ell(c,d*30,-4,19,23);fs(c,OUT,0)
        for i in(-18,0,18):c.move_to(i,52);c.line_to(i,84);c.set_line_width(7);c.set_source_rgb(*OUT);c.stroke()
        c.rotate(.5*sin(t*11));limb(c,[(-70,-60),(-90,-110),(-62,-150)],hx('FFF3DC'),20);c.restore()
    guy(c,545,880+14*sin(t*5),.98,t,lid=.15,pr=17,mouth='o' if t<3 else 'flat',tilt=.16*sin(t*2.2),look=(-26,-4) if t<4.2 else(0,0),arms=FLAP(t),blink=t>4.2)
    if g<A(3)-.05:badge(c,'7.6 MILES DOWN',t-.1,WH)
    else:
        u=g-A(3)+.05;badge(c,'TRIP: 0.1% DONE',u,hx('FF8FA3'));k=pop(u,.15);c.save();c.translate(540,470);c.scale(max(k,.01),1);rr(c,-280,-34,560,68,30);fs(c,WH,12);rr(c,-270,-24,20,48,9);fs(c,hx('FF3B6B'),0);c.restore()
def sun(c,x,y,r,t):
    for i in range(12):
        q=i*pi/6+t*.8;c.move_to(x+r*1.5*cos(q),y+r*1.5*sin(q));c.line_to(x+r*1.1*cos(q+.2),y+r*1.1*sin(q+.2));c.line_to(x+r*1.1*cos(q-.2),y+r*1.1*sin(q-.2));c.close_path();fs(c,hx('FFB02E'),8)
    ell(c,x,y,r,r);fs(c,YE,12)
    for d in(-1,1):
        ell(c,x+d*r*.35,y-r*.1,r*.1,r*.14);fs(c,OUT,0);c.move_to(x+d*r*.6,y-r*.45);c.line_to(x+d*r*.18,y-r*.28);c.set_line_width(9);c.set_source_rgb(*OUT);c.stroke()
    c.move_to(x-r*.25,y+r*.42);c.curve_to(x-r*.1,y+r*.25,x+r*.1,y+r*.25,x+r*.25,y+r*.42);c.stroke()
def s3(c,t,g):
    m=g>A(5)-.05;tun(c,t*2300,hx('F2662B'),hx('C93A1E'),hx('FFC93C'),hx('8E1F2B'),glow=.75);streaks(c,t,12,3400,.55,5,hx('FFE9A8'))
    for i in range(14):
        q=(t*1.1+i*.31)%1;x=280+(i*197)%520;ell(c,x+20*sin(t*6+i),1750-1700*q,11*(1-q)+4,11*(1-q)+4);c.set_source_rgba(1,.85,.3,.9);c.fill()
    guy(c,540+(0 if m else 7*sin(t*50)),900,1.05,t,lid=.35 if m else 0,pr=20 if m else 12,mouth='smile' if m else 'wavy',sweat=0 if m else 2,arms=((-190,150),(190,150)) if m else FLAP(t),blink=m,tilt=.08*sin(t*3))
    if m:
        u=g-A(5)+.05;R=random.Random(4)
        for i in range(16):
            q=i*2*pi/16+u*.9;r=300+22*sin(u*6+i*2);z=(11+15*abs(sin(u*5+i)))*cl(u*5);x,y=540+r*cos(q),880+r*1.1*sin(q);c.move_to(x,y-z*1.6)
            for j in range(1,8):w=z*(1.6 if j%2==0 else .5);c.line_to(x+w*sin(j*pi/4),y-w*cos(j*pi/4))
            c.close_path();fs(c,hx('8FF0FF') if i%2 else WH,6)
        badge(c,'MAGIC PAJAMAS',u,hx('8FF0FF'))
    else:
        k=pop(t,.05);c.save();c.translate(540,400);c.scale(max(k,.01),max(k,.01));globe(c,-210,0,130);txt(c,'=',-10,0,170,WH,26);sun(c,205,0,105,t);c.restore()
def s4(c,t,g):
    tun(c,t*5200,hx('FFC23C'),hx('F08A24'),hx('FFF0A0'),hx('B23A1E'),glow=.9);streaks(c,t,30,6500,.85,7)
    v=min(1,ease((g-A(6))/2.1));j=6*v
    for i in(3,2,1):
        c.push_group();guy(c,540,930-i*95,1.0,t,lid=0,pr=11,mouth='o',arms=((-120,-230),(120,-230)),blink=False,legs=0);c.pop_group_to_source();c.paint_with_alpha(.13*(4-i)*v)
    guy(c,540+j*sin(t*61),930+j*sin(t*47),1.0,t,lid=0,pr=11,mouth='talk',arms=((-120,-230+10*sin(t*30)),(120,-230-10*sin(t*30))),blink=False,sq=-.10*v)
    txt(c,f'{int(17000*v):,}'+('+' if v>=.999 else ''),540,300,190,YE,34,sx=pop(t,.05));txt(c,'MPH',540,430,96,WH,26,sx=pop(t,.12))
def arrow(c,x,y,q,s,col):
    c.save();c.translate(x,y);c.rotate(q);c.scale(s,s);c.move_to(0,-95);c.line_to(62,-20);c.line_to(26,-20);c.line_to(26,70);c.line_to(-26,70);c.line_to(-26,-20);c.line_to(-62,-20);c.close_path();fs(c,col,12);c.restore()
def s5(c,t,g):
    c.set_source_rgb(*hx('1B1440'));c.paint();z=1+.03*sin(t*2)
    c.save();zoom(c,z,540,830)
    for r,col in((640,'3FA9F5'),(610,'B5673A'),(575,'F0803C'),(430,'FFB636'),(280,'FFE680')):ell(c,540,830,r,r);fs(c,hx(col),14 if r>600 else 0)
    ell(c,540,830,200,200);fs(c,hx('3A2560'),14);c.restore()
    up=g>A(8)-.05;u=g-A(8)+.05
    if up:
        for i in range(8):
            q=i*pi/4;k=pop(u,.05*i,.25);r=365+22*sin(u*7)
            if k>0:arrow(c,540+r*sin(q),830-r*cos(q),q,.95*k,WH)
            if k>0 and i%4==0:c.save();c.translate(540+490*sin(q)*.95,830-500*cos(q));txt(c,'UP',0,0,84,YE,24,sx=k);c.restore()
    else:
        for i in range(8):
            q=i*pi/4;r=380-30*((t*2)%1);arrow(c,540+r*sin(q),830-r*cos(q),q,.55,hx('FF6B4A'))
    guy(c,540+8*sin(t*2),830+8*sin(t*2.7),.52,t,lid=.2,mouth='smile' if up else 'flat',tilt=t*1.25-.4,arms=((-190,20+20*sin(t*3)),(190,20-20*sin(t*3))),look=(16*sin(t*4),0))
    if not up:badge(c,'GRAVITY: ZERO',t,WH)
def s6(c,t,g):
    v=lerp(1,.32,cl(t/2.6));k=cl(t/2.4)
    sc=-(2600*t-2600*.68*t*t/5.2);tun(c,sc,*(lerpc(a,b,k) for a,b in zip((hx('F2662B'),hx('C93A1E'),hx('FFC93C')),BRN)),lerpc(hx('8E1F2B'),hx('2A1B45'),k))
    c.save();c.translate(0,H);c.scale(1,-1);streaks(c,t*lerp(1,.8,k),int(14*v)+2,3000,.5,9);c.restore()
    sl=g>A(9)+1.35
    guy(c,540,900-10*sin(t*4),1.05,t,tilt=pi+.12*sin(t*3),lid=.35 if sl else .1,pr=18,mouth='flat' if sl else 'o',arms=((-190,-60+18*sin(t*9)),(190,-60-18*sin(t*9))))
    globe(c,925,560,105,lerp(.1,.85,cl(t/2.7)));badge(c,'FALLING UP',t,WH) if not sl else badge(c,'SLOWING DOWN',g-A(9)-1.35,hx('8FD3FF'))
def nz(c,t):
    c.set_source_rgb(*hx('8FDcFF'.upper()));c.paint()
    for x,h in((120,560),(430,430),(800,520),(1050,440)):
        c.move_to(x-330,1200);c.line_to(x,h+90);c.line_to(x+330,1200);c.close_path();fs(c,hx('7C93C4'));c.move_to(x-75,h+90+197);c.line_to(x,h+90);c.line_to(x+75,h+90+197);c.line_to(x+30,h+240);c.line_to(x,h+290);c.line_to(x-34,h+240);c.close_path();fs(c,WH,9)
    floor(c,hx('6CCB5F'),1080)
    for i in range(12):
        x=(i*211)%1080;y=1130+(i*97)%190
        for d in(-12,0,12):c.move_to(x,y);c.line_to(x+d,y-26);c.set_line_width(7);c.set_source_rgb(*hx('3F9A48'));c.stroke()
def tuft(c,x,y):
    for d in(-34,-17,0,17,34):c.move_to(x+d*.4,y);c.line_to(x+d,y-62);c.set_line_width(15);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(*hx('2F8A3C'));c.stroke()
def clipup(c,f):c.save();c.rectangle(-50,-400,1200,1640);ell(c,520,1240,223,50);c.clip();f();c.restore()
def s7(c,t,g):
    nz(c,t);sheep(c,170,1010,.95,t);hole(c,520,1240,230);t1=A(10)+2.25-B[7];u=t-t1        # t1: comes out as the voice says "New Zealand"
    pk=.75;y=1700-920*(1-(1-cl(u/pk))**2) if u<pk else 780+6*sin(t*5)
    q=g>A(11)+.75
    if u>0:clipup(c,lambda:guy(c,520,y,.92,t,tilt=pi+.05*sin(t*7),lid=0,pr=12 if q else 17,mouth='talk' if q else 'o',look=(0,0),blink=False,arms=((-200,-90+50*sin(t*23)),(200,-90-50*sin(t*23))) if q else((-190,40),(190,40))))
    tuft(c,850,1190)
    if u>0:
        for i in range(8):
            z=cl(u*1.6)
            if z<1:ell(c,520+(i-3.5)*95*z,1215-260*z*(1-z)*2-20*(i%3),24*(1-z)+4,24*(1-z)+4);fs(c,hx('8A5A3A'),6)
    badge(c,'38 MINUTES',t,YE) if g<A(10)+1.7 else badge(c,'NEW ZEALAND',g-A(10)-1.7,WH) if g<A(11) else badge(c,'SPEED: 0 MPH',g-A(11),hx('FF8FA3'))
def s8(c,t,g):
    if g>=A(13)-.06:
        fall0(c,g-T);globe(c,925,560,105,-.75+.08*(g-T));return
    nz(c,t);sheep(c,170,1010,.95,t);hole(c,520,1240,230);u=t-.12
    clipup(c,lambda:guy(c,520,780+2700*max(0,u)**2,.92,t,tilt=pi,lid=0,pr=11,mouth='o',blink=False,arms=((-190,-80),(200,-120))))
    tuft(c,850,1190)
    k=pop(g,A(12)+.45)
    if k>0:
        c.save();c.translate(400,770);c.scale(k,k);rr(c,-160,-85,320,150,40);fs(c,WH);c.move_to(-110,58);c.line_to(-140,125);c.line_to(-50,60);c.close_path();fs(c,WH,0);c.move_to(-110,65);c.line_to(-140,125);c.line_to(-50,65);c.set_line_width(11);c.set_source_rgb(*OUT);c.stroke();txt(c,'Baa-ye.',0,-10,82,OUT);c.restore()
    badge(c,'NOPE',t,hx('FF8FA3'))
S=[s0,s1,s2,s3,s4,s5,s6,s7,s8]
if __name__=='__main__':run(S,T,B,captions(LN,T,{'17,000':22,'38':10}))
