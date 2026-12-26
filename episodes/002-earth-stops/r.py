import sys;sys.path.insert(0,'../../studio')
from dozbert import *
import random
T,LN,B=load();A=lambda i:LN[i]['a'];E_=lambda i:LN[i]['b']
R0=random.Random(8);BL=[]
for lo,la,n,s in((0,.35,7,.3),(.5,-.35,5,.24),(1.9,.45,9,.34),(2.6,-.05,4,.2),(3.4,-.5,4,.2),(4.5,.4,7,.3),(4.9,-.3,6,.24)):
    for i in range(n):BL.append((lo+R0.uniform(-.42,.42),la+R0.uniform(-.26,.26),s*R0.uniform(.55,1)))
def stars(c,t,col='151A3D'):
    c.set_source_rgb(*hx(col));c.paint();R=random.Random(4)
    for i in range(70):
        r=2+3*R.random();ell(c,R.uniform(0,W),R.uniform(0,H),r,r);c.set_source_rgba(1,1,.9,.35+.5*abs(sin(t*2+i)));c.fill()
def earth(c,x,y,r,rot):
    ell(c,x,y,r*1.07,r*1.07);c.set_source_rgba(.5,.8,1,.25);c.fill()
    c.save();ell(c,x,y,r,r);c.set_source_rgb(*hx('3FA9F5'));c.fill_preserve();c.clip()
    for lo,la,s in BL:
        q=lo+rot;z=cos(q)
        if z<=.02:continue
        ell(c,x+r*cos(la)*sin(q),y-r*sin(la),max(r*s*z,1),r*s*.8);c.set_source_rgb(*hx('6CCB5F'));c.fill()
    for i in range(5):
        q=i*1.3+rot*1.15;z=cos(q)
        if z>0:rr(c,x+r*.9*sin(q)-r*.2*z,y-r*.6+i*r*.3,r*.4*z+2,r*.07,min(r*.035,r*.2*z+1));c.set_source_rgba(1,1,1,.8);c.fill()
    ell(c,x-r*.12,y-r*.12,r*1.12,r*1.12);c.rectangle(x+2*r,y-2*r,-4*r,4*r);c.set_source_rgba(0,0,.2,.18);c.fill()
    c.restore();ell(c,x,y,r,r);c.set_source_rgb(*OUT);c.set_line_width(14);c.stroke()
def lines(c,t,n=22,y0=0,y1=1920,sp=3800,a=.7,seed=1,col=(1,1,1)):
    R=random.Random(seed)
    for i in range(n):
        y=R.uniform(y0,y1);L=R.uniform(120,420);x=W+400-((R.uniform(0,1600)+t*sp*R.uniform(.8,1.2))%(W+1000));rr(c,x,y,L,R.uniform(6,14),4);c.set_source_rgba(*col,a);c.fill()
def cloud(c,x,y,s):
    for p in(1,0):
        for dx,dy,q in((-80,10,48),(-20,-25,66),(55,-8,54),(105,16,36)):ell(c,x+dx*s,y+dy*s,(q+9*p)*s,(q+9*p)*s);c.set_source_rgb(*(OUT if p else(1,1,1)));c.fill()
def sofa(c,x,y,s,r):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);rr(c,-130,-90,260,120,30);fs(c,hx('E0557A'));rr(c,-150,-20,300,80,26);fs(c,hx('FF7F9F'));rr(c,-172,-50,50,115,20);fs(c,hx('E0557A'));rr(c,122,-50,50,115,20);fs(c,hx('E0557A'));c.restore()
def toaster(c,x,y,s,r):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);rr(c,-50,-105,40,70,12);fs(c,hx('E9B872'));rr(c,8,-105,40,70,12);fs(c,hx('E9B872'));rr(c,-80,-55,160,110,28);fs(c,hx('C9D3E6'));ell(c,50,8,12,12);fs(c,hx('FF5A5F'),7);c.restore()
def flyer(c,x,y,s,t,ang=1.25,**k):
    o=dict(lid=0,pr=13,mouth='talk',arms=((-150,-150+14*sin(t*22)),(150,-150-14*sin(t*22))),blink=False,look=(0,-8));o.update(k)
    guy(c,x+5*sin(t*47),y+7*sin(t*39),s,t,tilt=ang+.04*sin(t*18),**o)
def s0(c,t,g):
    st=.42;stop=t>st;stars(c,t);rot=-14*(st-t) if not stop else .10*np.exp(-(t-st)*7)*sin((t-st)*40)
    j=22*np.exp(-(t-st)*6)*sin((t-st)*70) if stop else 0
    c.translate(j,0);earth(c,540,1010,400,rot)
    u=max(0,t-st)
    if not stop:guy(c,540,520,.55,t,blink=False,lid=.3,bag=.4,mouth='flat',arms=((-190,150),(190,150)))
    else:
        q=min(u,2.2);guy(c,540+60*ease(u/.25)+40*q,520-26*q,.55,t,lid=0,pr=12,mouth='o',tilt=.35*ease(u/.25)+.12*q,arms=((-200,-60),(200,-60)),blink=False)
    if stop:
        z=pop(t,st,.22);c.save();c.translate(540,1010);c.rotate(-.1);c.scale(z,z);rr(c,-270,-95,540,190,30);fs(c,hx('E63950'),16);txt(c,'STOPPED!',0,4,108,(1,1,1));c.restore()
    if g>A(1):badge(c,'FOR 1 SECOND',g-A(1),hx('FFE36E'),y=225)
def s1(c,t,g):
    u=t-.95
    rays(c,t,hx('FF9F43'),hx('FFB266'));
    if u>0:lines(c,t,16,300,1200)
    floor(c,hx('6CB85C'));
    for i in range(7):c.rectangle(i*180-20,1240,70,18);c.set_source_rgb(*hx('4F9A45'));c.fill()
    if u<=0:guy(c,480,1000,1.0,t,lid=.25,mouth='smile',arms=((-190,150),(190,150-70*abs(sin(t*6)))));badge(c,'EARTH: PARKED',t,hx('FFFFFF'))
    else:
        flyer(c,480+130*u+900*max(0,u-.55)**2*3,1000-190*ease(u/.4),1.0,t,ang=.5+.8*ease(u/.35));badge(c,'YOU: NOT PARKED',u,hx('FF5A5F'))
        for i in range(5):
            q=(u*2+i*.2)%1;ell(c,430-i*70-60*q,1230-40*q,46*(1-q)+8,34*(1-q)+6);c.set_source_rgba(1,1,1,.75*(1-q));c.fill()
def palm(c,x,y,s,b=0):
    c.save();c.translate(x,y);c.scale(s,s);limb(c,[(0,0),(20+b*.4,-190),(60+b,-360)],hx('B07A46'),36)
    for a in(-2.7,-2.1,-1.4,-.7,-.1,.4,2.9):
        dx,dy=190*cos(a),130*sin(a)
        c.move_to(60+b,-360);c.curve_to(60+b+dx*.5,-420+dy,60+b+dx,-400+dy*.6,60+b+dx*1.05,-300+dy*.4);c.curve_to(60+b+dx*.7,-350+dy*.5,60+b+dx*.3,-340,60+b,-360);c.close_path();fs(c,hx('3FAE5A'),10)
    c.restore()
def s2(c,t,g):
    rays(c,t,hx('FFD35C'),hx('FFDD7C'),cy=760);floor(c,hx('F2B56B'));palm(c,130,1260,1.0,18*sin(t*3));palm(c,900,1260,.8,14*sin(t*3+1))
    p=ease((g-A(3)-.2)/(E_(3)-A(3)-.4));v=1037*p
    c.save();c.translate(540,650);k=.88*pop(t,.12);c.scale(max(k,.01),max(k,.01));ell(c,0,0,262,262);fs(c,hx('2B2350'),14)
    for i in range(11):
        q=pi*.8+i*pi*1.4/10;c.move_to(225*cos(q),225*sin(q));c.line_to(192*cos(q),192*sin(q));c.set_line_width(12);c.set_source_rgb(*(hx('FF5A5F') if i>7 else(1,1,1)));c.stroke()
    q=pi*.8+pi*1.4*p+.015*sin(t*50)*p;c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(0,0);c.line_to(180*cos(q),180*sin(q));c.set_line_width(16);c.set_source_rgb(*hx('FFE036'));c.stroke();ell(c,0,0,22,22);fs(c,hx('FFE036'),8)
    txt(c,f'{round(v):,}',0,120,92,(1,1,1));txt(c,'MPH',0,192,46,hx('FFE036'));c.restore()
    y=g>A(4);guy(c,540,1085,.66,t,lid=0 if y else .3,pr=12 if y else 20,mouth='o' if y else 'flat',look=(0,0) if y else(0,-24),arms=((-150,-70),(150,-70)) if y else((-190,150),(190,150)),sweat=2 if y else 0,blink=not y)
    badge(c,'THE EQUATOR',t,hx('FFFFFF'))
def s3(c,t,g):
    c.set_source_rgb(*hx('4FB4F0'));c.paint()
    for i in range(5):cloud(c,W+300-((i*330+t*1500*(1+.2*(i%2)))%1700),[380,1240,560,1130,1560][i],1.1+.3*(i%3))
    lines(c,t,30,200,1700,5200,.75);sofa(c,250+20*sin(t*3),620+26*sin(t*4),.8,-.3+.15*sin(t*3));toaster(c,830+24*sin(t*4),1210+22*sin(t*5),.95,.4+.3*sin(t*4))
    for i in range(3):
        c.save();c.translate(800+i*14,900);c.set_line_cap(C.LINE_CAP_ROUND);w=(.8+.25*i)*(1+.06*sin(t*30+i));c.move_to(-260*w,-300*w);c.curve_to(60,-150*w,60,150*w,-260*w,300*w);c.set_line_width(16-3*i);c.set_source_rgba(1,1,1,.9-.25*i);c.stroke();c.restore()
    flyer(c,500,900,1.12,t);badge(c,'EAST, VERY FAST',t,hx('FFE36E'))
def s4(c,t,g):
    c.set_source_rgb(*hx('8FA3B8'));c.paint();x0=-t*260
    for i in range(9):
        h=[300,420,260,360,480,300,400,280,440][i];x=x0+i*230;c.rectangle(x,1240-h,205,h);fs(c,hx('6F8299'),0)
        for a in range(3):
            for b in range(int(h/90)):c.rectangle(x+28+a*56,1275-h+b*82,30,42);c.set_source_rgb(*hx('FFE9A8' if (a+b+i)%3 else '5A6C82'));c.fill()
    c.save();c.translate(770+x0*.8,1240);c.scale(.76,.76)
    for w,h0,h1,col in((230,0,330,'C9B08A'),(170,330,590,'D6BE98'),(110,590,770,'E3CDA8'),(60,770,850,'D6BE98')):
        c.rectangle(-w/2,-h1,w,h1-h0);fs(c,hx(col))
        for i in range(int(w/40)):
            for q in range(int((h1-h0-30)/50)):c.rectangle(-w/2+14+i*(w-28)/max(1,int(w/40)),-h1+22+q*50,16,28);c.set_source_rgb(*hx('7A6A58' if (i+q)%3 else 'FFE9A8'));c.fill()
    c.move_to(-14,-850);c.line_to(0,-1010);c.line_to(14,-850);c.close_path();fs(c,hx('AEB9CC'));c.restore()
    floor(c,hx('56657A'));R=random.Random(2)
    for i in range(60):
        x=R.uniform(-200,W);y=(R.uniform(0,1900)+t*1900)%1900;c.move_to(x,y);c.line_to(x-14,y+46);c.set_line_width(5);c.set_source_rgba(.85,.93,1,.5);c.stroke()
    lines(c,t,12,500,1200,3600,.6,3);flyer(c,470,1010,.92,t,mouth='flat',lid=.3,ang=1.2,look=(0,-14))
    c.save();c.translate(800+12*sin(t*9),1150+20*sin(t*5));c.rotate(-.28+.12*sin(t*6));c.scale(1.15,1.15)
    c.move_to(-75,-30);c.line_to(-48,-86);c.line_to(48,-86);c.line_to(80,-30);c.close_path();fs(c,hx('CFE8FF'));rr(c,-150,-36,300,78,26);fs(c,hx('FFC21F'));rr(c,-34,-116,68,32,8);fs(c,(1,1,1),8);txt(c,'TAXI',0,-100,26,OUT)
    for i in range(12):c.rectangle(-132+i*22,2 if i%2 else 13,22,11);c.set_source_rgb(*OUT);c.fill()
    for d in(-88,88):ell(c,d,42,32,32);fs(c,hx('3A3550'),10);ell(c,d,42,11,11);fs(c,(1,1,1),0)
    c.restore()
    badge(c,'NEW YORK',t,hx('FFFFFF'))
    k=pop(g,A(6)+1.3)
    txt(c,'~790 MPH',540,450,110,hx('FFE036'),26,sx=k)
def s5(c,t,g):
    c.set_source_rgb(*hx('5B6B8C'));c.paint();lines(c,t,34,150,1240,4600,.55,5);floor(c,hx('46603F'));u=g-A(8)
    c.rectangle(250,760,26,500);fs(c,hx('AEB9CC'));flyer(c,520,840,.8,t,ang=1.45,arms=((-200,60),(-90,190)),mouth='wavy')
    if u<0:
        q=t*1.1;c.save();c.translate(760+300*q,1120-260*q);c.rotate(q*2);c.move_to(-150,40);c.line_to(0,-80);c.line_to(150,40);c.close_path();fs(c,hx('C4513F'));c.restore();badge(c,'AIR: STILL GOING',t,hx('FFFFFF'))
    else:
        for i,(n,v,col,d) in enumerate((('STRONGEST GUST EVER',253,'8FD3FF',.1),('THIS',1037,'FF5A5F',.6))):
            y=300+i*170;w=860*v/1037*ease((u-d)/.5)
            if u>d:
                rr(c,110,y,max(w,40),86,22);fs(c,hx(col));txt(c,f'{n}',126,y-34,46,(1,1,1),14,al=0)
                txt(c,f'{v:,} MPH',126+max(w,40) if i==0 else 150,y+42,58,(1,1,1) if i==0 else OUT,14 if i==0 else 0,al=0)
def wave(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(-900,1500);c.line_to(-900,-260);c.curve_to(-600,-620,-120,-700,170,-430);c.curve_to(330,-270,290,-90,150,-60);c.curve_to(200,-190,90,-290,-30,-240);c.curve_to(-190,-160,-60,250,260,420);c.line_to(300,900);c.line_to(300,1500);c.close_path();fs(c,hx('2F86D6'),15)
    for i in range(9):
        q=-2.2+i*.33;ell(c,30+235*cos(q),-330+235*sin(q)*.8,48+7*sin(t*8+i),44);fs(c,(1,1,1),0)
    for i in range(3):c.move_to(-760+i*150,560);c.curve_to(-700+i*150,100,-520+i*150,-250,-220+i*110,-400);c.set_line_width(18);c.set_source_rgba(1,1,1,.35);c.stroke()
    c.restore()
def s6(c,t,g):
    rays(c,t,hx('FFB37A'),hx('FFC08F'),cy=700);floor(c,hx('F6DFA4'));p=t/2.6
    c.save();c.translate(860,1250);limb(c,[(0,0),(-10,-150),(-20,-300)],(1,1,1),16);c.move_to(-190,-280);c.curve_to(-150,-450,110,-450,150,-280);c.close_path();fs(c,hx('FF5A5F'));c.move_to(-70,-280);c.curve_to(-60,-400,20,-400,34,-280);c.close_path();fs(c,(1,1,1),8);c.restore()
    guy(c,680,1080,.68,t,lid=0 if t>.75 else .45,pr=11 if t>.75 else 20,mouth='talk' if t>.75 else 'smile',look=(-20,-16) if t>.75 else(8,0),arms=((-170,-90),(170,-90)) if t>.75 else((-190,150),(190,150)),blink=False)
    ell(c,680,1190,140,42);c.set_line_width(56);c.set_source_rgb(*OUT);c.stroke();ell(c,680,1190,140,42);c.set_line_width(36);c.set_source_rgb(*hx('FFD84D'));c.stroke()
    wave(c,-60+620*p**1.6,1010,1.0+.32*p,t);badge(c,'OCEANS: ALSO GOING',t,hx('8FD3FF'))
def s7(c,t,g):
    c.set_source_rgb(*hx('1D3B6F'));c.paint()
    for i,col in enumerate(('5CF2B0','7AD8FF','B78CFF')):
        c.move_to(-50,520+i*90)
        for x in range(-50,1150,40):c.line_to(x,520+i*90+60*sin(x/170+t*1.2+i))
        c.set_line_width(64);c.set_source_rgba(*hx(col),.35);c.stroke()
    R=random.Random(5)
    floor(c,hx('EAF6FF'));ell(c,540,1262,620,60);c.set_source_rgb(*hx('EAF6FF'));c.fill()
    c.save();c.rectangle(800,760,44,500);c.set_source_rgb(1,1,1);c.fill_preserve();c.clip()
    for i in range(9):c.move_to(790,800+i*70);c.line_to(860,760+i*70);c.set_line_width(26);c.set_source_rgb(*hx('E63950'));c.stroke()
    c.restore();c.rectangle(800,760,44,500);c.set_source_rgb(*OUT);c.set_line_width(11);c.stroke();ell(c,822,735,42,42);fs(c,hx('FFD84D'))
    sheep(c,215,1120,.8,t);rr(c,130,1118,170,38,18);fs(c,hx('E63950'),8)
    guy(c,540,1035,.86,t,lid=.55,mouth='smile',arms=((-190,150),(165,40)));
    c.save();c.translate(690,1055);rr(c,-34,-36,68,72,14);fs(c,hx('FF7F9F'));c.restore()
    for i in range(3):
        q=(t*.6+i/3)%1;ell(c,690+12*sin(q*7+i),1005-90*q,10+10*q,10+10*q);c.set_source_rgba(1,1,1,.5*(1-q));c.fill()
    for i in range(50):
        x=(R.uniform(0,W)+30*sin(t+i))%W;y=(R.uniform(0,1900)+t*130)%1900;ell(c,x,y,6,6);c.set_source_rgba(1,1,1,.8);c.fill()
    badge(c,'NORTH POLE',t,hx('FFFFFF'));txt(c,'SPEED: ~0 MPH',540,450,96,hx('FFE036'),24,sx=pop(g,A(11)+.4))
def s8(c,t,g):
    stars(c,t);e=T-g;n=g>A(14)-.05
    rot=-14*(e+.42);ac=ease(t/.8);earth(c,540,1010,400,rot*1 if ac>.99 else rot)
    rl=g>A(13)
    guy(c,540,520,.55,t if not n else .3,blink=not n,lid=.3 if n else(.6 if rl else .15),bag=.4,mouth='flat' if n else('smile' if rl else 'o'),look=(0,0),arms=((-190,150),(190,150)))
    if not n:badge(c,'SPINNING AGAIN',t,hx('9BE88B'),y=225)
S=[s0,s1,s2,s3,s4,s5,s6,s7,s8]
if __name__=='__main__':run(S,T,B,captions(LN,T,{'is...':6,"didn't.":9,'then...':8}))
