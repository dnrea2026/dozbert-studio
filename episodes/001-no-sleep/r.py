import cairocffi as C, json, math, sys, subprocess, os, random, numpy as np
from math import sin,cos,pi
W,H,F=1080,1920,30
M=json.load(open('meta.json'));T=M['total'];LN=M['l']
st={};
for l in LN: st.setdefault(l['s'],l['a'])
B=[0]+[st[i]-.12 for i in range(1,8)]+[T]
OUT=(.11,.08,.2);cl=lambda x,a=0,b=1:max(a,min(b,x))
def hx(h):return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
def ease(x):x=cl(x);return 1-(1-x)**3
def back(x):x=cl(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2
def pop(t,t0,d=.28):return back((t-t0)/d) if t>t0 else 0
def lerp(a,b,x):return a+(b-a)*x
def fs(c,col,w=11,sc=OUT):
    c.set_source_rgb(*col)
    if w: c.fill_preserve();c.set_source_rgb(*sc);c.set_line_width(w);c.stroke()
    else:c.fill()
def ell(c,x,y,a,b,r=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(a,b);c.new_sub_path();c.arc(0,0,1,0,2*pi);c.restore()
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path()
def tw(c,s,z):c.select_font_face('Lilita One');c.set_font_size(z);return c.text_extents(s)[4]
def txt(c,s,x,y,z,col=(1,1,1),o=0,sc=OUT,al=.5,a=1,rot=0,sx=1):
    if sx<=0:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(sx,sx);w=tw(c,s,z);c.move_to(-w*al,z*.35)
    c.text_path(s);c.set_line_join(C.LINE_JOIN_ROUND)
    if o:c.set_source_rgba(*sc,a);c.set_line_width(o);c.stroke_preserve()
    c.set_source_rgba(*col,a);c.fill();c.restore()
def limb(c,pts,col,w=30):
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    for ww,cc in((w+22,OUT),(w,col)):
        c.move_to(*pts[0]);c.curve_to(*pts[1],*pts[1],*pts[2]);c.set_line_width(ww);c.set_source_rgb(*cc);c.stroke()
def rays(c,t,a,b,cx=540,cy=900,n=14,sp=.12):
    c.set_source_rgb(*a);c.paint();c.set_source_rgb(*b)
    for i in range(n):
        q=i*2*pi/n+t*sp;c.move_to(cx,cy);c.line_to(cx+2200*cos(q),cy+2200*sin(q));c.line_to(cx+2200*cos(q+pi/n),cy+2200*sin(q+pi/n));c.close_path();c.fill()
def floor(c,col,y=1240):c.rectangle(-100,y,W+200,900);c.set_source_rgb(*col);c.fill()
SK=hx('FFF3DC')
def guy(c,x,y,s,t,skin=SK,lid=.3,red=0,bag=0,pr=22,look=(0,0),mouth='flat',tilt=0,sq=0,arms=((-190,150),(190,150)),legs=1,lo=None,blink=True,cap=1,sweat=0,brow=0):
    c.save();c.translate(x,y);c.rotate(tilt);c.scale(s*(1+sq),s*(1-sq))
    if legs:
        for d in(-1,1):limb(c,[(d*62,170),(d*64,215),(d*70,252)],skin,34);ell(c,d*84,262,42,20);fs(c,hx('7A5CFF'),10)
    for d,a in zip((-1,1),arms):
        if a:limb(c,[(d*140,70),(d*200,(70+a[1])/2+30),a],skin,30)
    c.move_to(-165,60);c.curve_to(-175,-240,175,-240,165,60);c.curve_to(175,230,-175,230,-165,60);c.close_path();fs(c,skin,13)
    if cap:
        sw=18*sin(t*2.2)
        c.move_to(-148,-95);c.curve_to(-120,-260,20,-300,120,-250);c.curve_to(210,-215,235,-130,225+sw,-70);c.curve_to(190,-120,170,-130,146,-95);c.curve_to(60,-140,-60,-140,-148,-95);c.close_path();fs(c,hx('5B8CFF'),12)
        c.set_line_width(20);c.set_source_rgb(*hx('FFD84D'))
        c.save();c.move_to(-90,-150);c.curve_to(-20,-190,60,-190,128,-150);c.stroke();c.move_to(-40,-212);c.curve_to(20,-238,80,-235,150,-195);c.stroke();c.restore()
        c.set_line_width(40);c.set_line_cap(C.LINE_CAP_ROUND)
        c.move_to(-142,-98);c.curve_to(-60,-138,60,-138,142,-98);c.set_line_width(56);c.set_source_rgb(*OUT);c.stroke_preserve();c.set_line_width(34);c.set_source_rgb(1,1,1);c.stroke()
        ell(c,226+sw,-52,30,30);fs(c,(1,1,1),11)
    if blink and (t*1.0)%2.3<.11:lid=1
    for d in(-1,1):
        ex,ey=d*68,-12
        if bag:
            ell(c,ex,ey+34,64,54);c.set_source_rgba(.45,.25,.6,.55*bag);c.fill();
            c.set_line_width(7);c.set_source_rgba(.3,.12,.42,.8*bag);c.arc(ex,ey+26,62,.25*pi,.75*pi);c.stroke()
        L=lid if lo is None or d<0 else lo
        c.save();ell(c,ex,ey,58,64);c.set_source_rgb(*[lerp(1,q,red*.45) for q in(1,.62,.6)]);c.fill_preserve();c.clip()
        if red:
            R=random.Random(5+d);c.set_source_rgba(.85,.1,.15,red);c.set_line_width(4)
            for i in range(9):
                q=i*2*pi/9+R.random()*.4;c.move_to(ex+60*cos(q),ey+66*sin(q))
                for r in(48,40,31):c.line_to(ex+r*cos(q+R.uniform(-.22,.22)),ey+r*1.08*sin(q+R.uniform(-.22,.22)))
                c.stroke()
        ell(c,ex+look[0],ey+look[1],pr,pr);c.set_source_rgb(*OUT);c.fill();ell(c,ex+look[0]-pr*.35,ey+look[1]-pr*.35,pr*.3,pr*.3);c.set_source_rgb(1,1,1);c.fill()
        ly=ey-66+132*L;c.rectangle(ex-70,ey-80,140,ly-ey+80);c.set_source_rgb(*[q*.88 for q in skin]);c.fill();c.move_to(ex-70,ly);c.line_to(ex+70,ly);c.set_line_width(10);c.set_source_rgb(*OUT);c.stroke()
        c.restore();ell(c,ex,ey,58,64);c.set_source_rgb(*OUT);c.set_line_width(11);c.stroke()
    c.set_line_width(12);c.set_source_rgb(*OUT);c.set_line_cap(C.LINE_CAP_ROUND)
    my=96
    if mouth=='flat':c.move_to(-34,my);c.line_to(34,my);c.stroke()
    if mouth=='sad':c.move_to(-40,my+14);c.curve_to(-20,my-14,20,my-14,40,my+14);c.stroke()
    if mouth=='smile':c.move_to(-34,my-4);c.curve_to(-16,my+16,16,my+16,34,my-4);c.stroke()
    if mouth=='wavy':
        c.move_to(-56,my)
        for i in range(1,29):c.line_to(-56+4*i,my+9*sin(i*.75+t*9))
        c.stroke()
    if mouth=='o':ell(c,0,my+8,20+3*sin(t*14),25);fs(c,hx('7A2140'),11)
    if mouth in('talk','tongue'):
        o=22+16*abs(sin(t*15)) if mouth=='talk' else 34
        ell(c,0,my+8,46,o);fs(c,hx('7A2140'),11)
    if mouth=='tongue':
        w=6*sin(t*8)
        P=[(0,my+18),(-6+w,my+75),(60,my+110),(48,my+60),(-45,my+66),(-30+w,my+125),(10+w,my+165)]
        for ww,cc in((44,OUT),(25,hx('FF7F9F'))):
            c.move_to(*P[0]);c.curve_to(-60,my+70,20,my+140,58,my+100);c.curve_to(90,my+55,-20,my+50,-50,my+92);c.curve_to(-60,my+130,0,my+130,20+w,my+178)
            c.set_line_width(ww);c.set_source_rgb(*cc);c.stroke()
    for i in range(sweat):
        q=(t*.8+i*.5)%1;c.save();c.translate(-125+i*250,-60+q*150);c.move_to(0,-20);c.curve_to(26,14,16,26,0,26);c.curve_to(-16,26,-26,14,0,-20);fs(c,hx('7FD4FF'),7);c.restore()
    c.restore()
def sheep(c,x,y,s,t,a=1,flip=1):
    c.push_group();c.translate(x,y);c.scale(s*flip,s)
    for lx in(-60,60):limb(c,[(lx,70),(lx,110),(lx,140)],hx('4A3F63'),20)
    n=11
    for p in(1,0):
        for i in range(n):
            q=i*2*pi/n;ell(c,115*cos(q),72*sin(q),52+11*p,50+11*p);c.set_source_rgb(*(OUT if p else(1,1,1)));c.fill()
    ell(c,0,0,118,80);c.set_source_rgb(1,1,1);c.fill()
    ell(c,0,-20,84,92);fs(c,hx('6B5C8C'),11)
    for d in(-1,1):
        ell(c,d*100,-50,34,17,d*.4);fs(c,hx('6B5C8C'),10)
        ell(c,d*34,-42,29,33);fs(c,(1,1,1),8);ell(c,d*34+3*sin(t*3),-42,8,8);c.set_source_rgb(*OUT);c.fill()
    ell(c,0,-100,48,28);c.set_source_rgb(1,1,1);c.fill()
    c.move_to(-50,8);c.curve_to(-24,20,24,20,50,8);c.curve_to(40,58,-40,58,-50,8);c.close_path();fs(c,(1,1,1),8)
    c.set_line_width(4)
    for i in(-26,-9,9,26):c.move_to(i,16);c.line_to(i*.92,42);c.stroke()
    c.pop_group_to_source();c.paint_with_alpha(a)
def badge(c,s,t,col,y=270):
    k=pop(t,.02,.3)
    if k<=0:return
    c.save();c.translate(540,y);c.rotate(-.05+.012*sin(t*3));c.scale(k,k);Z=120 if len(s)<10 else 106 if len(s)<15 else 92;w=tw(c,s,Z)+100
    rr(c,-w/2+10,-80+14,w,170,40);c.set_source_rgb(*OUT);c.fill();rr(c,-w/2,-80,w,166,40);fs(c,col,13);txt(c,s,0,8,Z,OUT);c.restore()
def zoom(c,z,cx=540,cy=900,dx=0,dy=0):c.translate(cx+dx,cy+dy);c.scale(z,z);c.translate(-cx,-cy)
def face0(c,t,z=1,**k):
    tq=int(t*15);R=random.Random(tq)
    guy(c,540+R.uniform(-3,3),930+R.uniform(-3,3),2.05*z,t+.6,lid=.13+.03*sin(t*5),lo=.13+(.3 if tq%9<2 else 0),red=1,bag=1,pr=13+2*sin(t*7),look=(R.uniform(-3,3),R.uniform(-3,3)),mouth='wavy',legs=0,arms=(None,None),blink=False,skin=hx('EFE6D8'),**k)
A=lambda i:LN[i]['a']
def s0(c,t,g):
    zoom(c,1.0+.05*t+.25*(1-ease(t/.22)));rays(c,t,hx('3B1F6B'),hx('4A2A85'),cy=930);face0(c,t)
    c.identity_matrix();badge(c,'11 DAYS AWAKE',t+.25,hx('FF5A5F'),y=300)
def s1(c,t,g):
    rays(c,t,hx('FFC93C'),hx('FFD460'));floor(c,hx('F09A2A'));u=g-A(2)
    ell(c,540,1262,230,30);c.set_source_rgba(0,0,0,.18);c.fill()
    guy(c,540,1000,1.0,t,lid=.4,bag=.3,red=.15,mouth='talk' if u<1.15 else 'tongue',look=(0,0) if u<1.15 else(0,14),tilt=.04*sin(t*6),sq=.02*sin(t*12),arms=((-215,20+20*sin(t*9)),(215,20-20*sin(t*9))) if u<1.15 else((-120,-10),(120,-10)),lo=.4 if u<1.15 else .1)
    k=pop(g,A(1)+.35)
    if k>0:
        c.save();c.translate(540,700);c.scale(k,k);c.translate(-540,-700);j=0 if u<1.15 else 7*sin(t*40)
        rr(c,130+j,420,820,230,60);c.move_to(500,640);c.line_to(600,640);c.line_to(545,715);c.set_fill_rule(C.FILL_RULE_WINDING);c.set_source_rgb(*OUT);c.set_line_width(24);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgb(1,1,1);c.fill()
        s1_='SHE SELLS SEASHELLS' if u<.5 else('SHE SHELLS SHEA-SELLS' if u<1.15 else 'SHLEE SHMELLS BLEH')
        z=74 if u<1.15 else 80;txt(c,s1_,540+j,535,z,OUT if u<.5 else hx('E63950'),rot=0 if u<1.15 else -.04);c.restore()
    badge(c,'DAY 2',t,hx('FFFFFF'))
def icon(c,k):
    if k==0: # key
        ell(c,-38,0,34,34);fs(c,hx('FFD84D'),11);ell(c,-38,0,12,12);fs(c,(1,1,1),8);c.rectangle(-6,-10,84,20);c.rectangle(48,8,14,24);fs(c,hx('FFD84D'),9)
    if k==1: rr(c,-36,-62,72,124,14);fs(c,hx('6C7BFF'),11);rr(c,-24,-44,48,80,4);fs(c,hx('CFE8FF'),0)
    if k==2: rr(c,-98,-52,196,104,18);fs(c,hx('FF6B6B'),11);rr(c,-84,-14,168,54,6);fs(c,(1,1,1),0);txt(c,'MY NAME',0,-32,30,(1,1,1));txt(c,'???',0,14,48,OUT)
def s2(c,t,g):
    rays(c,t,hx('7BCB5B'),hx('8BD96B'));floor(c,hx('4E9B45'));u=g-A(4)
    ell(c,540,1262,230,30);c.set_source_rgba(0,0,0,.18);c.fill();q=cl(t/1.2)
    skin=tuple(lerp(a,b,q) for a,b in zip(SK,hx('B9E08A')))
    guy(c,540+26*sin(t*2.4),1000,1.0,t,skin=skin,lid=.42,bag=.6,red=.35,mouth='sad' if u<.9 else 'o',look=(12*cos(t*3),12*sin(t*3)) if u<.9 else(0,-24),tilt=.09*sin(t*2.4),sq=.03*sin(t*5),arms=((-60,120),(60,120)) if u<.9 else((-150,-70),(150,-70)),sweat=2)
    for i in range(3):
        a=u-.75-i*.42
        if a<0:continue
        X=[300,780,540][i];p=ease(a/.8);x=lerp(540,X,p);y=lerp(760,[600,580,500][i],p)-20*a;al=1-cl((a-.75)/.45)
        c.push_group();c.translate(x,y);c.rotate(.25*sin(t*3+i));z=1.25*back(a/.3);c.scale(max(z,.01),max(z,.01));icon(c,i);c.pop_group_to_source();c.paint_with_alpha(al)
        if a>.75:txt(c,'?',x,y,190,(1,1,1),22,sx=pop(a,.75,.25),a=1-cl((a-1.7)/.3))
    badge(c,'DAY 3',t,hx('FFFFFF'))
def s3(c,t,g):
    u=g-A(6);gone=u>1.72
    if gone:c.set_source_rgb(*hx('27325C'));c.paint();floor(c,hx('1B2344'))
    else:
        zoom(c,1.03+.02*sin(t*2),dx=8*sin(t*3));rays(c,t,hx('8A2BE2'),hx('E0409A'),sp=.6,n=12);floor(c,hx('5A1A99'))
    P=[(210,900,.95,.0),(870,900,.95,.22),(330,610,.75,.5),(760,600,.75,.7),(150,1200,1.0,.9),(930,1200,1.0,1.05)]
    if not gone:
        for i,(x,y,s,d) in enumerate(P):
            k=pop(u,d,.3)
            if k>0:sheep(c,x+(8*sin(t*2+i)),y+16*sin(t*3+i),s*k,t,flip=1 if x<540 else -1)
    ell(c,540,1262,230,30);c.set_source_rgba(0,0,0,.25);c.fill()
    lx=0 if gone else 26*sin(u*7)
    guy(c,540,1000,.95 if not gone else 1.0,t,lid=.05 if not gone else .3,bag=.8,red=.6,pr=11 if not gone else 18,look=(lx,0),mouth='wavy' if not gone else 'flat',arms=((-120,-20),(120,-20)) if not gone else((-185,150),(185,150)),tilt=.02*sin(t*30) if not gone else 0,sq=.02*sin(t*20) if not gone else 0,blink=gone)
    c.identity_matrix();badge(c,'DAY 5',t,hx('FFFFFF'))
def s4(c,t,g):
    c.set_source_rgb(*hx('2C7A7B'));c.paint();c.set_source_rgb(*hx('2A7071'))
    for i in range(0,12,2):c.rectangle(i*90,0,90,1300);c.fill()
    floor(c,hx('1D4F57'));a=A(8);fz=A(9)+1.0
    rr(c,110,400,860,440,24);fs(c,hx('8A5A35'),13);rr(c,142,432,796,376,10);fs(c,hx('1F3B35'),8)
    ts=[a+.55,a+1.15,a+1.55,a+1.95,a+2.35,A(9)+.25]
    for i,n in enumerate((100,93,86,79,72,65)):
        x=265+(i%3)*275;y=530+(i//3)*170;k=pop(g,ts[i],.2);last=i==5
        txt(c,str(n),x,y,135,hx('FFE36E') if last else(1,1,1),sx=k*(1+.08*sin(t*12) if last and g>fz else k and 1))
    stuck=g>fz;R=random.Random(int(t*15))
    guy(c,540,1050,.9,t,skin=hx('EFE6D8'),lid=.2 if stuck else .35,lo=.55 if stuck else None,bag=1,red=1,pr=12,look=(0,4) if stuck else(16*sin(t*4),-26),mouth='o' if stuck else 'talk',arms=((-185,150),(185,150)) if stuck else((-190,140),(170,-110+10*sin(t*10))),tilt=.07 if stuck else 0,sq=0 if stuck else .015*sin(t*14))
    if stuck:
        for i in range(10):
            q=i*2*pi/10;f=((i-int(t*12))%10)/10;ell(c,880+58*cos(q),960+58*sin(q),13,13);c.set_source_rgba(1,1,1,.15+.85*f);c.fill()
        txt(c,'LOADING...',880,1072,42,(1,1,1),10)
    badge(c,'DAY 11',t,hx('FF5A5F'))
def s5(c,t,g):
    zoom(c,1+.012*t);rays(c,t,hx('F2DDB0'),hx('EBD19A'),cy=800,n=18);floor(c,hx('C79A5B'));a=A(11)
    k=pop(g,a-.1)
    c.save();c.translate(540,770);c.rotate(-.02);z=max(k,.001);c.scale(z,z)
    ell(c,0,0,300,300);fs(c,hx('B5533C'),14);ell(c,0,0,252,252);fs(c,hx('FFF9EA'),10)
    for i in range(12):
        c.save();c.rotate(i*pi/6);c.rectangle(-6,-236,12,32);c.set_source_rgb(*OUT);c.fill();c.restore()
    p=cl((g-a-1.2)/(LN[11]['b']-a-1.6));p=p*p*(3-2*p);hrs=264*p
    c.set_line_cap(C.LINE_CAP_ROUND)
    for q,L,w in((hrs/12*2*pi,120,20),(hrs*2*pi/3,195,12)):
        c.move_to(0,0);c.line_to(L*sin(q),-L*cos(q));c.set_line_width(w);c.set_source_rgb(*OUT);c.stroke()
    ell(c,0,0,20,20);fs(c,hx('B5533C'),8)
    rr(c,-215,60,430,130,26);fs(c,OUT,0);txt(c,f'{round(hrs):03d} HOURS',0,125,84,hx('FFE36E'));c.restore()
    if k<=0.01:txt(c,'TRUE STORY',540,760,170,hx('B5533C'),26,sc=(1,1,1),rot=-.05,sx=pop(t,.12))
    guy(c,540,1140,.62,t,lid=.1+.35*p,bag=p,red=p,mouth='smile' if p<.35 else('flat' if p<.75 else 'wavy'),look=(0,-22),arms=((-190,150-60*sin(t*3)),(190,150)),pr=22-8*p)
    if g>a+.1:badge(c,'SAN DIEGO, 1964',g-a-.1,hx('FFFFFF'))
def s6(c,t,g):
    c.set_source_rgb(*hx('1B2350'));c.paint();R=random.Random(3)
    for i in range(45):
        ell(c,R.uniform(0,W),R.uniform(0,900),3+3*R.random(),3+3*R.random());c.set_source_rgba(1,1,.85,.4+.5*abs(sin(t*2+i)));c.fill()
    ell(c,840,560,105,105);c.set_source_rgb(*hx('FFE9A8'));c.fill();ell(c,795,530,92,92);c.set_source_rgb(*hx('1B2350'));c.fill()
    floor(c,hx('10163A'))
    rr(c,110,900,60,370,20);fs(c,hx('A9683F'),12);rr(c,130,1100,830,120,30);fs(c,hx('A9683F'),12);rr(c,180,1030,760,110,40);fs(c,(1,1,1),12);ell(c,300,1000,130,58);fs(c,hx('DDE6FF'),11)
    br=.03*sin(t*3);guy(c,390,960,.62,t,lid=1,bag=.5,mouth='o',tilt=-1.25,legs=0,arms=(None,None),blink=False)
    c.move_to(430,1150);c.curve_to(420,900-300*br,560,860-600*br,720,890-500*br);c.curve_to(960,900,960,1000,950,1150);c.close_path();fs(c,hx('FF7F9F'),13)
    for i in range(3):
        q=(t*.55+i/3)%1;txt(c,'Z',470+190*q+20*sin(q*8),830-330*q,60+90*q,(1,1,1),14,a=1-q**3)
    badge(c,'14 HOURS',t-.75,hx('8FD3FF'))
def s7(c,t,g):
    e=T-g;R=.62
    if e<R:
        p=ease((R-e)/R);rays(c,-e,hx('3B1F6B'),hx('4A2A85'),cy=930)
        zz=lerp(.45,1.25,p);c.translate(540,930);c.scale(zz,zz);c.translate(-540,-930);face0(c,-e);return
    rays(c,t,hx('E63950'),hx('F04E63'));floor(c,hx('A81F38'));k=pop(t,.05)
    c.save();c.translate(540,730);c.rotate(-.04);c.scale(max(k,.01),max(k,.01))
    rr(c,-265,-265,560,560,26);fs(c,hx('F4EBD0'),13);rr(c,-290,-290,560,560,26);fs(c,hx('2F6BFF'),13);c.rectangle(-240,-284,16,548);fs(c,hx('1D47B8'),0)
    txt(c,'WORLD',10,-205,112,hx('FFE36E'));txt(c,'RECORDS',10,-95,112,hx('FFE36E'));txt(c,'LONGEST TIME AWAKE',10,-5,44,(1,1,1));c.restore()
    s=t-1.0
    if s>0:
        z=lerp(2.6,1,ease(s/.16));c.save();c.translate(545,860);c.rotate(-.1);c.scale(z,z);rr(c,-350,-85,700,170,20);c.set_source_rgba(1,1,1,.96);c.fill_preserve();c.set_source_rgb(*hx('D3122E'));c.set_line_width(16);c.stroke();txt(c,'NOT ACCEPTED',0,4,104,hx('D3122E'));c.restore()
    guy(c,540,1140,.62,t,lid=.3,bag=1,red=.8,mouth='sad',look=(0,-24),arms=((-190,150),(190,150)))
    badge(c,"DON'T TRY THIS",t-1.9,hx('FFE36E'))
S=[s0,s1,s2,s3,s4,s5,s6,s7]
WT={'1964,':20,'264':26,'11':6}
CH=[]
for l in LN:
    w=l['x'].split();ws=[WT.get(q,len(q)+1.5+(3 if q[-1] in ',' else 0)) for q in w];tot=sum(ws);t=l['a'];it=[]
    for q,z in zip(w,ws):d=(l['b']-l['a'])*z/tot;it.append((q.strip(',.').upper(),t,t+d,q[-1] in ',.'));t+=d
    cur=[]
    for q in it:
        if cur and(len(cur)>=4 or sum(len(r[0])+1 for r in cur)+len(q[0])>17):CH.append(cur);cur=[]
        cur.append(q)
        if q[3]:CH.append(cur);cur=[]
    if cur:CH.append(cur)
def caps(c,g):
    for i,h in enumerate(CH):
        e=CH[i+1][0][1] if i+1<len(CH) else T
        if h[0][1]<=g<min(e,h[-1][2]+.35):
            if h[0][0]=='DAY' and len(h)==2:return
            z=104;sp=36;tot=sum(tw(c,q[0],z) for q in h)+sp*(len(h)-1)
            if tot>900:z*=900/tot;sp*=900/tot;tot=900
            k=.8+.2*back((g-h[0][1])/.15);c.save();c.translate(540,1440);c.scale(k,k);x=-tot/2
            for q in h:
                w=tw(c,q[0],z);on=q[1]<=g<q[2];txt(c,q[0],x+w/2,0,z,hx('FFE036') if on else(1,1,1),30,sx=1.07 if on else 1);x+=w+sp
            c.restore();return
def frame(n):
    g=n/F;i=max(j for j in range(8) if g>=B[j]-1e-6);sf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(sf);t=g-B[i]
    c.save()
    if i and i<8 and t<.18:z=1+.12*(1-ease(t/.18));zoom(c,z)
    S[i](c,t,g);c.restore();c.identity_matrix();caps(c,g)
    if i and t<.09:c.set_source_rgba(1,1,1,.55*(1-t/.09));c.paint()
    return sf
if __name__=='__main__':
    import cv2
    def arr(sf):return cv2.cvtColor(np.frombuffer(sf.get_data(),np.uint8).reshape(H,W,4),cv2.COLOR_BGRA2RGB)
    if sys.argv[1]=='still':
        ims=[cv2.resize(arr(frame(int(float(x)*F))),(432,768),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]]
        n=5;ims+=[ims[0]*0]*(-len(ims)%n);g=np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]);cv2.imwrite(sys.argv[2],cv2.cvtColor(g,cv2.COLOR_RGB2BGR))
    else:
        N=round(T*F);cut=[math.ceil(b*F-1e-6) for b in B[:-1]]+[N]
        for i in map(int,sys.argv[2:]):
            o=f'sc{i}.mp4';p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 17 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -video_track_timescale 15360 tmp{i}.mp4'.split(),stdin=subprocess.PIPE)
            for n in range(cut[i],cut[i+1]):p.stdin.write(arr(frame(n)).tobytes())
            p.stdin.close();assert p.wait()==0;os.rename(f'tmp{i}.mp4',o)
