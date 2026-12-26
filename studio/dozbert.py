"""Shared drawing kit for Dozbert episodes."""
import cairocffi as C, json, math, sys, subprocess, os, random, numpy as np
from math import sin,cos,pi
W,H,F=1080,1920,30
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
    c.save();c.translate(540,y);c.rotate(-.05+.012*sin(t*3));c.scale(k,k);Z=120 if len(s)<10 else 106 if len(s)<15 else 84;w=tw(c,s,Z)+100
    rr(c,-w/2+10,-80+14,w,170,40);c.set_source_rgb(*OUT);c.fill();rr(c,-w/2,-80,w,166,40);fs(c,col,13);txt(c,s,0,8,Z,OUT);c.restore()
def zoom(c,z,cx=540,cy=900,dx=0,dy=0):c.translate(cx+dx,cy+dy);c.scale(z,z);c.translate(-cx,-cy)

def load(meta='meta.json'):
    m=json.load(open(meta));T=m['total'];LN=m['l'];st={}
    for l in LN: st.setdefault(l['s'],l['a'])
    n=max(st)+1
    return T,LN,[0]+[st[i]-.12 for i in range(1,n)]+[T]
def captions(LN,T,WT,hide=()):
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
                if ' '.join(q[0] for q in h) in hide:return
                z=104;sp=36;tot=sum(tw(c,q[0],z) for q in h)+sp*(len(h)-1)
                if tot>900:z*=900/tot;sp*=900/tot;tot=900
                k=.8+.2*back((g-h[0][1])/.15);c.save();c.translate(540,1440);c.scale(k,k);x=-tot/2
                for q in h:
                    w=tw(c,q[0],z);on=q[1]<=g<q[2];txt(c,q[0],x+w/2,0,z,hx('FFE036') if on else(1,1,1),30,sx=1.07 if on else 1);x+=w+sp
                c.restore();return
    return caps
def run(S,T,B,caps):
    import cv2
    def frame(n):
        g=n/F;i=max(j for j in range(len(S)) if g>=B[j]-1e-6);sf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(sf);t=g-B[i]
        c.save()
        if i and t<.18:zoom(c,1+.12*(1-ease(t/.18)))
        S[i](c,t,g);c.restore();c.identity_matrix();caps(c,g)
        if i and t<.09:c.set_source_rgba(1,1,1,.55*(1-t/.09));c.paint()
        return sf
    def arr(sf):return cv2.cvtColor(np.frombuffer(sf.get_data(),np.uint8).reshape(H,W,4),cv2.COLOR_BGRA2RGB)
    if sys.argv[1]=='still':
        ims=[cv2.resize(arr(frame(int(float(x)*F))),(432,768),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]]
        n=5;ims+=[ims[0]*0]*(-len(ims)%n);cv2.imwrite(sys.argv[2],cv2.cvtColor(np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]),cv2.COLOR_RGB2BGR));return
    N=round(T*F);cut=[math.ceil(b*F-1e-6) for b in B[:-1]]+[N]
    for i in map(int,sys.argv[2:]):
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 17 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -video_track_timescale 15360 tmp{i}.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(cut[i],cut[i+1]):p.stdin.write(arr(frame(n)).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename(f'tmp{i}.mp4',f'sc{i}.mp4')
