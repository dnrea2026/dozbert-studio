"""Cartoon kit for wordless 1920x1080 episodes: painted night world, real light and glow, and soft character rigs (skia)."""
import skia,math,random,os,sys,json,subprocess,numpy as np
from math import sin,cos,pi,exp,atan2,hypot
W,H,F=1920,1080,30
cl=lambda x,a=0.,b=1.:max(a,min(b,x));lerp=lambda a,b,x:a+(b-a)*x
sm=lambda x:(lambda y:y*y*(3-2*y))(cl(x));eo=lambda x:1-(1-cl(x))**3;ei=lambda x:cl(x)**3
def bk(x,k=1.7):x=cl(x);return 1+(k+1)*(x-1)**3+k*(x-1)**2
def mix(a,b,x):return tuple(lerp(p,q,x) for p,q in zip(a,b))
def kf(t,*K,e=sm):
    """Keyframes (time, value or tuple[, easing]); eases into each key."""
    if t<=K[0][0]:return K[0][1]
    for a,b in zip(K,K[1:]):
        if t<=b[0]:
            u=(b[2] if len(b)>2 else e)((t-a[0])/max(b[0]-a[0],1e-6));return mix(a[1],b[1],u) if isinstance(a[1],tuple) else lerp(a[1],b[1],u)
    return K[-1][1]
def rgb(h):return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
def I(h,a=1.):r,g,b=rgb(h) if isinstance(h,str) else h;return skia.ColorSetARGB(int(cl(a)*255),int(cl(r)*255),int(cl(g)*255),int(cl(b)*255))
def P(col,a=1.,w=0,blur=0,mode=None,sh=None):
    p=skia.Paint(AntiAlias=True,Color=I(col,a))
    if w:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    if mode:p.setBlendMode(mode)
    if sh:p.setShader(sh)
    return p
PLUS,MOD=skia.BlendMode.kPlus,skia.BlendMode.kModulate
def rad(x,y,r,cs,ps=None):return skia.GradientShader.MakeRadial((x,y),max(r,.1),[I(*k) if isinstance(k,tuple) and len(k)==2 else I(k) for k in cs],ps)
def lin(x0,y0,x1,y1,cs,ps=None):return skia.GradientShader.MakeLinear([(x0,y0),(x1,y1)],[I(*k) if isinstance(k,tuple) and len(k)==2 else I(k) for k in cs],ps)
def oval(x,y,a,b=None):b=a if b is None else b;return skia.Rect.MakeLTRB(x-a,y-b,x+a,y+b)
def path(*S):
    p=skia.Path()
    for s in S:
        n=len(s)
        if s=='z':p.close()
        elif s[0]=='m':p.moveTo(s[1],s[2])
        elif n==2:p.lineTo(*s)
        elif n==4:p.quadTo(*s)
        else:p.cubicTo(*s)
    return p
INK='1A1033'
def glow(c,x,y,r,col,a=1.):c.drawCircle(x,y,r,P(col,1,mode=PLUS,sh=rad(x,y,r,[(col,a),(col,a*.38),(col,a*.1),(col,0)],[0,.25,.55,1])))
def shape(c,p,col,w=9,ink=INK,sh=None):
    if w:c.drawPath(p,P(ink,1,w*2))
    c.drawPath(p,P(col,sh=sh))
def limb(c,x0,y0,x1,y1,bend=0,col='4B3B73',w=22,ink=INK):
    mx,my=(x0+x1)/2,(y0+y1)/2;dx,dy=x1-x0,y1-y0;L=hypot(dx,dy) or 1;p=path(('m',x0,y0),(mx-dy/L*bend,my+dx/L*bend,x1,y1))
    c.drawPath(p,P(ink,1,w+14));c.drawPath(p,P(col,1,w))
TF=None
def text(c,s,x,y,z,col='FFFFFF',a=1.,o=0,ink=INK,sx=1.,blur=0,mode=None):
    global TF
    TF=TF or skia.Typeface.MakeFromFile(os.path.expanduser('~/.fonts/Lilita.ttf'));f=skia.Font(TF,z);w=f.measureText(s);c.save();c.translate(x,y);c.scale(sx,sx)
    if o:c.drawString(s,-w/2,z*.35,f,P(ink,a,o))
    c.drawString(s,-w/2,z*.35,f,P(col,a,blur=blur,mode=mode));c.restore();return w
# ---------- characters ----------
FACE,FACEL='5E4C8C','7E6BB0'
def eye(c,x,y,rx,ry,look,lid,pr,red=0,face=FACE,low=0,lidtilt=0):
    r=oval(x,y,rx,ry);c.drawOval(r,P(INK,1,13));c.save();q=skia.Path();q.addOval(r);c.clipPath(q,True)
    c.drawOval(r,P('FFFFFF',sh=rad(x-rx*.2,y-ry*.3,ry*1.5,['FFFFFF','FFFFFF','C9C6E8'],[0,.6,1])))
    if red:
        R=random.Random(int(x*7));c.drawOval(r,P('FF6A6A',.35*red))
        for i in range(9):
            a=i*pi*2/9+R.random()*.4;c.drawPath(path(('m',x+rx*cos(a),y+ry*sin(a)),(x+rx*.72*cos(a+.15),y+ry*.72*sin(a+.15)),(x+rx*.5*cos(a-.1),y+ry*.5*sin(a-.1))),P('D8262F',red,2.6))
    px,py=x+look[0],y+look[1];c.drawCircle(px,py,pr,P(INK));c.drawCircle(px-pr*.35,py-pr*.38,pr*.34,P('FFFFFF'));c.drawCircle(px+pr*.35,py+pr*.35,pr*.15,P('FFFFFF',.7))
    if lid>0:
        ly=y-ry-8+(2*ry+14)*lid;c.save();c.translate(x,ly);c.rotate(lidtilt);c.drawRect(skia.Rect.MakeLTRB(-rx-20,-ry*3,rx+20,0),P(face));c.drawLine(-rx-20,0,rx+20,0,P(INK,1,7));c.restore()
    if low>0:ly=y+ry+8-(2*ry+14)*low;c.drawRect(skia.Rect.MakeLTRB(x-rx-9,ly,x+rx+9,y+ry+20),P(face));c.drawLine(x-rx-9,ly,x+rx+9,ly,P(INK,1,6))
    c.restore()
def look_at(sx,sy,s,tx,ty,flip=1,m=17):
    """Per-eye pupil offsets toward a world point, so a near target makes the eyes cross."""
    o=[]
    for d in(-1,1):
        dx,dy=(tx-sx)*flip/s-d*36,(ty-sy)/s+44;L=hypot(dx,dy) or 1;k=min(m,L*.5);o.append((dx/L*k,dy/L*k*1.15))
    return o
def mouth(c,kind,t,y=22,face=FACE):
    if kind=='grin':
        p=path(('m',-50,y-6),(-24,y+9,24,y+9,50,y-6),(42,y+44,-42,y+44,-50,y-6),'z');c.drawPath(p,P(INK,1,12));c.drawPath(p,P('FFFFFF'));c.save();c.clipPath(p,True)
        for i in(-28,-10,10,28):c.drawLine(i,y-5,i*.9,y+40,P('B9B2D6',1,4))
        c.restore()
    elif kind=='grit':
        j=3*sin(t*70);p=path(('m',-46,y+2+j),(-20,y-8,20,y-8,46,y+2-j),(50,y+30,-50,y+30,-46,y+2+j),'z');c.drawPath(p,P(INK,1,12));c.drawPath(p,P('FFFFFF'));c.drawLine(-44,y+13,44,y+13,P('8E86B5',1,4))
        for i in(-24,-8,8,24):c.drawLine(i,y-5,i,y+28,P('8E86B5',1,4))
    elif kind in('o','yawn','ah'):
        a,b={'o':(13,15),'yawn':(30,36),'ah':(32,24)}[kind];b+=2*sin(t*16);c.drawOval(oval(0,y+12,a,b),P(INK,1,12));c.drawOval(oval(0,y+12,a,b),P('7A2140'))
        if kind!='o':c.save();q=skia.Path();q.addOval(oval(0,y+12,a,b));c.clipPath(q,True);c.drawOval(oval(0,y+12+b*.8,a*.8,b*.6),P('FF7F9F'));c.restore()
    else:
        K={'flat':[('m',-24,y+8),(24,y+8)],'smile':[('m',-30,y+2),(0,y+26,30,y+2)],'tiny':[('m',-14,y+7),(0,y+17,14,y+7)],'sad':[('m',-26,y+18),(0,y-4,26,y+18)],'smirk':[('m',-24,y+10),(6,y+16,30,y-4)]}
        if kind=='wavy':p=path(('m',-40,y+8),*[(-40+4*i,y+8+6*sin(i*.9+t*12)) for i in range(1,21)])
        else:p=path(*K[kind])
        c.drawPath(p,P(INK if face!=FACE else 'D9CCFF',1,9))
def wool(c,t,puff=1.,wet=0.,drag=(0,0),seed=0,rx=128,ry=92,n=13,shade=1):
    rx,ry=lerp(rx,72,wet)*puff,lerp(ry,86,wet)*puff;R=random.Random(seed);p=skia.Path();q=skia.Path();L=[]
    for i in range(n):
        a=i*2*pi/n;r=(lerp(50,20,wet)+R.uniform(-5,7))*(.55+.45*puff);w=2.6*sin(t*3+i*1.9);bx=-drag[0]*(.5+.5*cos(a-atan2(-drag[1],-drag[0]+1e-6))) if drag!=(0,0) else 0;by=-drag[1]*(.5+.5*cos(a-atan2(-drag[1],-drag[0]+1e-6))) if drag!=(0,0) else 0
        L.append((rx*cos(a)+bx+w*cos(a),ry*sin(a)+by+w*sin(a),r))
    p.addOval(oval(0,0,rx,ry));q.addOval(oval(0,0,rx+9,ry+9))
    for x,y,r in L:p.addCircle(x,y,r);q.addCircle(x,y,r+9)
    c.drawPath(q,P(INK));c.drawPath(p,P('E9E4FA'));c.save();c.clipPath(p,True)
    c.drawPaint(P('FFFFFF',sh=rad(rx*.35,-ry*.75,rx*2.1,['FFFFFF','F4F0FF','C5BCE8','9C90CC'],[0,.45,.8,1])))
    for x,y,r in L:
        if shade:c.drawArc(oval(x,y,r*.8,r*.8),20,130,False,P('A79BD6',.55,6))
    if wet:
        for i in range(9):x=-70+i*17;c.drawLine(x,-60,x+6*sin(i),70,P('9C90CC',.7*wet,5))
    c.restore()
def sheep(c,x,y,s,t,look=((0,0),(0,0)),lid=0.,lids=None,low=0.,brow=0.,mouth_='grin',arms=((-120,70),(120,70)),bend=(26,-26),legs='stand',ph=0.,tilt=0.,sq=0.,puff=1.,wet=0.,drag=(0,0),pr=11,red=0.,flip=1,head=(0,0),ear=0.,er=(30,35),blink=True,hold=None,steam=0,armw=20,cheek=0,front=True):
    """The Sheep. Origin = middle of the body, feet about 178 below. arms are hoof positions in local space."""
    if isinstance(look[0],(int,float)):look=(look,look)
    c.save();c.translate(x,y);c.scale(s*flip*(1+sq),s*(1-sq));c.rotate(tilt*57.3)
    def foot(fx,fy,a=0):c.save();c.translate(fx,fy);c.rotate(a);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-20,-14,22,14),12,12),P(INK,1,12));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-20,-14,22,14),12,12),P('2F2450'));c.restore()
    if legs:
        for d in(-1,1):
            hx,hy=d*48,72
            if legs=='run':a=ph+(0 if d<0 else pi);fx,fy=d*20+82*cos(a),148+min(0,46*sin(a));b=-34;an=-28*sin(a)
            elif legs=='tip':a=ph+(0 if d<0 else pi);fx,fy=d*34+42*cos(a),160+min(0,52*sin(a));b=-22;an=14 if sin(a)<0 else 0
            elif legs=='air':fx,fy=d*62+8*sin(t*13+d),128+10*sin(t*15+d*2);b=d*20;an=d*18
            else:fx,fy=d*50,164;b=0;an=0
            limb(c,hx,hy,fx,fy,b,w=21);foot(fx,fy+6,an)
    if not front:arms_=0
    wool(c,t,puff,wet,drag)
    if hold:hold(c)
    c.save();c.translate(head[0],-18+head[1])
    for d in(-1,1):
        c.save();c.translate(d*80,-34);c.rotate(d*(18+ear+4*sin(t*2.2+d)));p=skia.Path();p.addOval(oval(d*26,0,34,17));c.drawPath(p,P(INK,1,15));c.drawPath(p,P(FACE));c.drawOval(oval(d*28,2,20,8),P('E58FB4'));c.restore()
    f=skia.Path();f.addOval(oval(0,0,84+6*cheek,94));c.drawPath(f,P(INK,1,17));c.drawPath(f,P(FACE,sh=rad(26,-46,150,[FACEL,FACE,'46376F'],[0,.55,1])))
    if red:c.drawPath(f,P('FF3B3B',.35*red if red<=1 else .35))
    L=lids or(lid,lid)
    if blink and lid<.5 and lids is None and (t*.9+.37)%2.7<.12:L=(1,1)
    for d,o,ld in zip((-1,1),look,L):eye(c,d*36,-26,*er,o,ld,pr,red,low=low)
    if brow is not None:
        for d in(-1,1):c.drawPath(path(('m',d*64,-76+brow*-16),(d*38,-86+4*brow,d*13,-74+brow*18)),P(INK,1,20)),c.drawPath(path(('m',d*64,-76+brow*-16),(d*38,-86+4*brow,d*13,-74+brow*18)),P('EDE8FF',1,10))
    c.save();c.translate(0,14);mouth(c,mouth_,t);c.restore()
    for a,b,r in((-32,-92,25),(30,-94,26),(0,-102,32)):c.drawCircle(a,b,(r+8)*(.6+.4*puff),P(INK))
    for a,b,r in((-32,-92,25),(30,-94,26),(0,-102,32)):c.drawCircle(a,b,r*(.6+.4*puff),P('F7F4FF',sh=rad(a+6,b-12,r*1.7,['FFFFFF','EDE8FC','B7ACDF'])))
    c.restore()
    for i in range(int(steam)):
        q=(t*1.5+i*.5)%1;d=-1 if i%2 else 1;c.drawCircle(d*(105+70*q),-60-50*q,10+26*q,P('FFFFFF',.7*(1-q)))
    if front and arms:
        for d,a,b in zip((-1,1),arms,bend):
            if a:limb(c,d*92,14,a[0],a[1],b,w=armw);c.drawCircle(a[0],a[1],20,P(INK));c.drawCircle(a[0],a[1],14,P('2F2450'))
    c.restore()
SKIN='FFF0D2'
def doz(c,x,y,s,t,lid=1.,mouth_='o',tilt=0.,sq=0.,cap=1,print_=0,bubble=0.,arms=None,look=(0,0),stretch=0.):
    """Dozbert, waist up; origin = middle of the body."""
    c.save();c.translate(x,y);c.scale(s*(1+sq+stretch),s*(1-sq-.35*stretch));c.rotate(tilt*57.3)
    b=path(('m',-165,60),(-175,-240,175,-240,165,60),(175,230,-175,230,-165,60),'z');c.drawPath(b,P(INK,1,18));c.drawPath(b,P(SKIN,sh=rad(50,-90,330,['FFF9E8',SKIN,'E2BFA0'],[0,.55,1])))
    if cap:capp(c,t)
    else:
        for i in(-24,0,24):c.drawPath(path(('m',i*.6,-158),(i*1.2,-190,i*2,-200)),P(INK,1,9))
    for d in(-1,1):
        if lid>=.99:c.drawPath(path(('m',d*68-44,-8),(d*68,30,d*68+44,-8)),P(INK,1,11))
        else:eye(c,d*68,-10,52,58,look,lid,20,face=SKIN)
    c.drawOval(oval(-108,52,26,15),P('FF9C8E',.55));c.drawOval(oval(108,52,26,15),P('FF9C8E',.55))
    c.save();c.translate(0,54);mouth(c,mouth_,t*.3,face=SKIN);c.restore()
    if print_:
        c.save();c.rotate(-14);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-46,-104,46,110),44,44),P('F0605F',.55*print_,12))
        for i in range(5):c.drawLine(-34,-60+i*34,34,-60+i*34,P('F0605F',.5*print_,9))
        c.restore()
    if bubble>0:r=8+44*bubble;c.drawCircle(34+r*.8,84+r*.2,r,P('BFE9FF',.5));c.drawCircle(34+r*.8,84+r*.2,r,P('FFFFFF',1,5));c.drawArc(oval(34+r*.8,84+r*.2,r*.7,r*.7),200,60,False,P('FFFFFF',.9,5))
    if arms:
        for d,a in zip((-1,1),arms):limb(c,d*140,60,a[0],a[1],d*-20,SKIN,28);c.drawCircle(a[0],a[1],17,P(SKIN))
    c.restore()
def capp(c,t,sway=1):
    w=14*sin(t*1.6)*sway;p=path(('m',-150,-92),(-124,-262,20,-304,122,-252),(214,-214,240,-130,228+w,-66),(190,-120,170,-130,148,-92),(60,-138,-60,-138,-150,-92),'z')
    c.drawPath(p,P(INK,1,18));c.drawPath(p,P('5B8CFF',sh=lin(0,-290,0,-80,['86ADFF','4D79EE','3659C4'])));c.save();c.clipPath(p,True)
    for q in(path(('m',-120,-140),(-20,-196,60,-196,170,-140)),path(('m',-70,-212),(20,-248,90,-244,190,-190))):c.drawPath(q,P('FFD84D',1,21))
    c.restore();b=path(('m',-144,-96),(-60,-140,60,-140,144,-96));c.drawPath(b,P(INK,1,58));c.drawPath(b,P('F6F2FF',1,38));c.drawCircle(228+w,-48,36,P(INK));c.drawCircle(228+w,-48,27,P('FFFFFF',sh=rad(234+w,-58,44,['FFFFFF','CFC7EE'])))
def firefly(c,x,y,s,t,face=1,flip=1,lit=1.,mood='happy',tilt=0.):
    c.save();c.translate(x,y);c.scale(s*flip,s);c.rotate(tilt*57.3)
    for d in(-1,1):
        c.save();c.translate(-4,-12);c.rotate(d*28-20+34*sin(t*90+d));c.drawOval(oval(-4,-26,10,24),P('E6F6FF',.55));c.drawOval(oval(-4,-26,10,24),P('FFFFFF',.8,2));c.restore()
    g=mix(rgb('6B6A3A'),rgb('FFF36B'),lit);c.drawOval(oval(-15,7,17,14),P(INK,1,6));c.drawOval(oval(-15,7,17,14),P(g));c.drawOval(oval(-17,5,9,7),P('FFFFFF',.85*lit))
    c.drawCircle(8,-2,16,P(INK,1,6));c.drawCircle(8,-2,16,P('6A4A3A',sh=rad(12,-8,24,['A97A5B','6A4A3A'])))
    if face:
        for d in(0,12):
            if mood=='sleep':c.drawPath(path(('m',2+d,-4),(6+d,1,10+d,-4)),P(INK,1,2.5))
            else:c.drawOval(oval(5+d,-5,5.5,6.5),P('FFFFFF'));c.drawCircle(6.5+d,-4,2.8,P(INK))
        c.drawPath(path(('m',7,5),(11,10,16,5)),P(INK,1,2.5))
    for d in(0,8):c.drawPath(path(('m',8+d,-16),(10+d,-28,16+d*1.3,-30)),P(INK,1,3))
    c.restore()
# ---------- props ----------
def slipper(c,x,y,s,a):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(a);p=path(('m',-34,10),(-46,-70,-50,-150,0,-158),(50,-150,46,-70,34,10),(20,36,-20,36,-34,10),'z');shape(c,p,'E2557F',8,sh=lin(-40,0,40,0,['F47FA3','D94374']))
    p=path(('m',-44,-88),(-44,-160,44,-160,44,-88),(0,-66,-44,-88),'z');shape(c,p,'FF9DBB',6,sh=lin(0,-160,0,-80,['FFC4D6','F27CA0']));c.drawCircle(0,-122,15,P('FFFFFF'));c.restore()
def jar(c,x,y,s,a=0,lid=1,lit=0.):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(a);r=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-52,-66,52,66),24,24);c.drawRRect(r,P('BFE4FF',.22));
    if lit:c.drawRRect(r,P('FFE98A',.30*lit))
    c.drawRRect(r,P(INK,1,9));c.drawRRect(r,P('DFF3FF',.8,3));c.drawLine(-34,-36,-34,30,P('FFFFFF',.8,8))
    if lid:c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-46,-90,46,-62),8,8),P(INK,1,10));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-46,-90,46,-62),8,8),P('D9A441',sh=lin(-46,0,46,0,['F6CF76','B87F27'])))
    c.restore()
def feather(c,x,y,s,a,al=1.):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);p=path(('m',0,-30),(18,-14,16,16,0,30),(-16,16,-18,-14,0,-30),'z');c.drawPath(p,P('FFFFFF',al));c.drawLine(0,-26,0,36,P('B9AEE0',al,3));c.restore()
def star5(c,x,y,r,a,col='FFE45C',al=1.):
    p=path(('m',x+r*cos(a),y+r*sin(a)),*[(x+(r if i%2==0 else r*.45)*cos(a+i*pi/5),y+(r if i%2==0 else r*.45)*sin(a+i*pi/5)) for i in range(1,10)],'z');c.drawPath(p,P(INK,al,7));c.drawPath(p,P(col,al))
def ting(c,x,y,u,s=1.):
    if 0<u<.5:
        k=sin(pi*u/.5)*s
        for a,l in((0,120),(pi/2,120),(pi/4,54),(-pi/4,54)):c.drawPath(path(('m',x+l*k*cos(a),y+l*k*sin(a)),(x+7*k*cos(a+pi/2),y+7*k*sin(a+pi/2)),(x-l*k*cos(a),y-l*k*sin(a)),(x-7*k*cos(a+pi/2),y-7*k*sin(a+pi/2)),'z'),P('FFFFFF',1,mode=PLUS))
        glow(c,x,y,90*k+1,'FFFFFF',.7)
# ---------- bed ----------
def bed_back(c,x,y,s=1.,pil=(1,1),pq=(0,0),night=1):
    c.save();c.translate(x,y);c.scale(s,s);c.drawOval(oval(0,4,620,34),P('07041A',.55,blur=16))
    p=path(('m',-520,0),(-520,-330),(-520,-440,-380,-430,-300,-462),(-120,-540,120,-540,300,-462),(380,-430,520,-440,520,-330),(520,0),'z');shape(c,p,'9A5B3C',10,sh=lin(0,-520,0,0,['C98558','9A5B3C','6B3A28']))
    c.save();c.clipPath(p,True)
    for i in range(-4,5):c.drawLine(i*112,-560,i*112,0,P('6B3A28',.5,6))
    c.restore();c.drawPath(path(('m',-430,-330),(-300,-392,300,-392,430,-330)),P('E3A877',.5,8))
    for d in(-1,1):c.drawCircle(d*520,-352,36,P(INK));c.drawCircle(d*520,-352,27,P('F0C27B',sh=rad(d*520+8,-364,44,['FFE3A8','C98A45'])))
    for d,k,q in zip((-1,1),pil,pq):
        if k:c.save();c.translate(d*222,-262);c.scale(1+q,1-q);p=path(('m',-190,-60),(-120,-100,120,-100,190,-60),(214,0,206,56,180,72),(80,96,-80,96,-180,72),(-206,56,-214,0,-190,-60),'z');shape(c,p,'F6F3FF',9,sh=lin(0,-90,0,90,['FFFFFF','E6DFF8','B9ADE0']));c.restore()
    c.restore()
def bed_front(c,x,y,s=1.,t=0.,bump=(),top=-178,lit=None,inner=None):
    """bump: (x, height, width) lumps under the blanket."""
    c.save();c.translate(x,y);c.scale(s,s);N=60;Y=[]
    for i in range(N+1):
        u=-535+1070*i/N;h=top+7*sin(u/90+.8)+3*sin(t*1.4+u/140)
        for bx,bh,bw in bump:h-=bh*exp(-((u-bx)/bw)**2)
        Y.append((u,h))
    p=path(('m',-548,-40),*Y,(548,-40),(552,-8,520,-8),(-520,-8),(-552,-8,-548,-40),'z')
    c.drawPath(p,P(INK,1,20));c.drawPath(p,P('3E8E9E',sh=lin(0,top-60,0,0,['5FC0C4','3E8E9E','28607C'])));c.save();c.clipPath(p,True)
    for r in range(5):
        for i in range(12):
            if (i+r)%2==0:
                u=-540+i*98;k=max(0,min(N,int((u+584)/1070*N)));yy=Y[k][1]+34+r*52;c.save();c.translate(u+44,yy+20);c.rotate(45);c.drawRect(skia.Rect.MakeLTRB(-15,-15,15,15),P('FFD98A' if r%2 else 'F28A9B',.85));c.restore()
    if inner:inner(c)
    c.restore();q=path(('m',*Y[0]),*Y[1:]);c.drawPath(q,P(INK,1,46));c.drawPath(q,P('F3EEFF',1,30));c.restore()
    for d in(-1,1):
        c.save();c.translate(x+d*500*s,y);c.scale(s,s);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-20,-30,20,18),10,10),P(INK,1,12));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-20,-30,20,18),10,10),P('8A5136'));c.restore()
# ---------- world ----------
_C={}
def cached(k,w,h,fn):
    if k not in _C:s=skia.Surface(w,h);fn(s.getCanvas());_C[k]=s.makeImageSnapshot()
    return _C[k]
R_=random.Random(12);STARS=[(R_.uniform(-500,2420),R_.uniform(-560,640),R_.uniform(1.2,3.6),R_.uniform(0,7)) for _ in range(330)]
MOON=(1500,215,118)
def noise(c,w,h,a,f=.012,mode=skia.BlendMode.kSoftLight):
    c.drawRect(skia.Rect.MakeWH(w,h),skia.Paint(Shader=skia.PerlinNoiseShader.MakeFractalNoise(f,f*1.6,4,3),Alphaf=a,BlendMode=mode))
def sky(c,x,y,z,kind='night',dawn=0.):
    def n(k):k.drawPaint(P('FFFFFF',sh=lin(0,0,0,1080,['0B0A2C','1A1A55','2C3A86','4A6BB0','7FA0CC'],[0,.35,.62,.84,1])));noise(k,W,H,.35,.003)
    def d(k):k.drawPaint(P('FFFFFF',sh=lin(0,0,0,1080,['3C5FB8','7E8FDC','F6A9B8','FFCF87','FFF0B8'],[0,.3,.58,.78,1])));noise(k,W,H,.3,.003)
    c.save();r=CUR.rot if CUR else 0;c.translate(W/2,H/2);c.rotate(r);c.scale(1.35,1.35);c.translate(-W/2,-H/2);c.drawImage(cached('sky',W,H,n),0,0)
    if dawn>0:c.drawImage(cached('dawn',W,H,d),0,0,skia.SamplingOptions(),skia.Paint(Alphaf=cl(dawn)))
    c.restore()
def moon(c,x,y,r,t=0,a=1.,sx=1.,sy=1.,rot=0,face=0):
    glow(c,x,y,r*4.2,'8FB4FF',.42*a);glow(c,x,y,r*1.9,'FFF3D0',.35*a);c.save();c.translate(x,y);c.rotate(rot);c.scale(sx,sy)
    c.drawCircle(0,0,r,P('FFF6DC',a,sh=rad(r*.3,-r*.35,r*1.7,['FFFDF2','FFF0C4','E3CB9A'])))
    for u,v,q in((-.35,-.3,.2),(.3,.1,.26),(-.15,.45,.16),(.45,-.45,.12),(-.6,.2,.1)):c.drawCircle(u*r,v*r,q*r,P('D9BE8C',.45*a));c.drawCircle(u*r+q*r*.12,v*r+q*r*.14,q*r*.8,P('EBD5A6',.5*a))
    c.restore()
def hills(c,dx,dy,t,dawn=0.,run=None):
    w1,w2=2*pi*2/3240,2*pi*5/3240
    def mk(seed,base,amp,cols,trees):
        def f(k):
            R=random.Random(seed);pts=[(x,base+amp*sin(x*w1+seed)+amp*.5*sin(x*w2+seed*2)) for x in range(-20,3261,20)];p=path(('m',-20,900),*pts,(3260,900),'z')
            if trees:
                for x,y in pts:
                    if R.random()<trees and 90<x<3150:
                        h=R.uniform(40,120)
                        for j in range(4):w=h*(.12+.13*j);yy=y-h+j*h*.24;k.drawPath(path(('m',x-w,yy+h*.34),(x,yy),(x+w,yy+h*.34),'z'),P(cols[0]))
            k.drawPath(p,P(cols[0],sh=lin(0,base-amp,0,base+320,cols)))
        return f
    for i,(seed,base,amp,cols,tr,par,y) in enumerate(((3,250,60,['3B4F96','5673B4'],0,.12,430),(5,250,52,['28366F','3F589A'],.10,.25,500),(9,250,44,['1A2350','2C3D78'],.2,.45,590))):
        im=cached(('h',i),3240,900,mk(seed,base,amp,cols,tr));p=skia.Paint()
        if dawn:p.setColorFilter(skia.ColorFilters.Matrix([1+.9*dawn,0,0,0,.18*dawn, 0,1+.55*dawn,0,0,.10*dawn, 0,0,1+.05*dawn,0,.02*dawn, 0,0,0,1,0]))
        if run is None:c.drawImage(im,-660-dx*par,y-dy*par,skia.SamplingOptions(),p)
        else:
            for k in(0,1):c.drawImage(im,round(-((run*par)%3240))+k*3240,y-dy*par,skia.SamplingOptions(),p)
        g=skia.GradientShader.MakeLinear([(0,y+190-dy*par),(0,y+420-dy*par)],[I('8FB0E8',0),I('8FB0E8' if not dawn else 'FFD9B0',.26)]);c.drawRect(skia.Rect.MakeLTRB(-900,y+150-dy*par,W+900,H+500),P('FFFFFF',sh=g))
def ground(c,t,wind=0.,flat=0):
    def f(k):
        p=path(('m',0,190),(700,60,1200,20,1800,22),(2400,24,3000,70,3600,200),(3600,1300),(0,1300),'z');k.drawPath(p,P('3F7F5A',sh=lin(0,20,0,700,['86C77A','4F9A62','2C6350','1B4040'])));k.save();k.clipPath(p,True)
        R=random.Random(4)
        for i in range(2600):
            x=R.uniform(0,3600);y=R.uniform(30,900);h=R.uniform(8,20)*(1+y/500);k.drawPath(path(('m',x,y),(x+R.uniform(-6,6),y-h*.6,x+R.uniform(-10,10),y-h)),P(R.choice(['A6DE8C','6DB46C','37785A']),.45,3))
        for i in range(90):
            x=R.uniform(0,3600);y=R.uniform(90,700)
            for j in range(5):a=j*2*pi/5;k.drawCircle(x+6*cos(a),y+6*sin(a),5,P(R.choice(['FFFFFF','FFD3E4','FFF0A8']),.85))
            k.drawCircle(x,y,3.5,P('FFC53B'))
        k.restore()
    c.drawImage(cached('ground',3600,1300,f),-840,850)
def tree(c,x,y,s,t,bendx=0.):
    c.save();c.translate(x,y);c.scale(s,s);b=bendx+5*sin(t*.9)
    p=path(('m',-62,10),(-30,-160,-42,-300,-30+b*.4,-430),(34+b*.4,-430),(40,-300,44,-160,78,10),'z');shape(c,p,'7A4B38',9,sh=lin(-50,0,60,0,['5B3429','8C5842','B98060']))
    limb(c,0,-300,-130+b*.6,-450,14,'7A4B38',26);limb(c,10,-330,130+b*.6,-470,-14,'8C5842',26)
    B=[(-190,-520,110),(-90,-610,130),(60,-640,140),(200,-540,118),(120,-480,110),(-60,-480,120),(10,-560,140),(260,-450,76),(-262,-440,72)]
    for X,Y,r in B:c.drawCircle(X+b*(1+(-Y-430)/200),Y+3*sin(t+X),r+9,P(INK))
    for i,(X,Y,r) in enumerate(B):
        X+=b*(1+(-Y-430)/200);Y+=3*sin(t+B[i][0]);c.drawCircle(X,Y,r,P('3F8F62',sh=rad(X+r*.35,Y-r*.5,r*1.7,['8CD387','4BA06A','25604F'])))
        for j in range(5):a=j*1.3+i;c.drawArc(oval(X+r*.5*cos(a),Y+r*.5*sin(a),18,14),200,140,False,P('A9E39B',.35,5))
    c.restore()
def grassfg(c,t,dx=0.,wind=0.,y=1090,h=150,n=70,a=1.,col='0E1433'):
    R=random.Random(8)
    if CUR:
        y=max(1070,(1080-CUR.y)*CUR.z*1.12+545)
        if y-h*1.3>1240:return
    c.save();CUR and CUR.roll(c,1.12)
    for i in range(n):
        x=(R.uniform(-200,W+200)-dx)%(W+400)-200;hh=h*R.uniform(.5,1.2);b=wind*hh*.6+R.uniform(-26,26)+9*sin(t*1.5+x/160);w=R.uniform(7,13);c.drawPath(path(('m',x-w,y),(x-w*.4+b*.3,y-hh*.6,x+b,y-hh),(x+w*.7+b*.3,y-hh*.55,x+w,y),'z'),P(col,a))
    c.restore()
CUR=None
class Cam:
    """x,y = world point in the middle; z zoom; rot roll in degrees; pitch > 0 looks up from below, < 0 looks down; yaw turns sideways."""
    def __init__(s,x=960,y=540,z=1.,rot=0.,shake=0.,t=0.,pitch=0.,yaw=0.):
        global CUR
        s.x=x+shake*sin(t*61)/max(z,1)**.5;s.y=y+shake*cos(t*53)/max(z,1)**.5;s.z=z;s.rot=rot;s.pitch=pitch;s.yaw=yaw;CUR=s
    def mat(s,f=1.):
        z=1+(s.z-1)*f if s.z>=1 or f>=1 else 1+(s.z-1)*f;m=skia.Matrix();m.setTranslate(-(960+(s.x-960)*f),-(540+(s.y-540)*f));m.postScale(z,z);m.postRotate(s.rot);k=skia.Matrix();k.setAll(1,0,0,0,1,0,s.yaw*.00026,-s.pitch*.00030,1);m.postConcat(k);m.postTranslate(W/2,H/2);return m
    def on(s,c,f=1.):c.concat(s.mat(f))
    def far(s,c):
        z=1+(s.z-1)*.4;m=skia.Matrix();m.setTranslate(-W/2,-H/2);m.postScale(z,z);m.postRotate(s.rot);k=skia.Matrix();k.setAll(1,0,0,0,1,0,s.yaw*.00026,-s.pitch*.00030,1);m.postConcat(k);m.postTranslate(W/2,H/2);c.concat(m)
    def roll(s,c,k=1.):c.translate(W/2,H/2);c.rotate(s.rot);c.scale(k,k);c.translate(-W/2,-H/2)
    def pt(s,x,y):q=s.mat().mapXY(x,y);return(q.x(),q.y())
    def sky_pt(s,x,y,f=.35):
        q=s.mat().mapXY(x,y);i=skia.Matrix();s.mat(f).invert(i);r=i.mapXY(q.x(),q.y());return(r.x(),r.y())
AMB=(.50,.55,.92)
def stage(c,cam,t,world,lights=(),after=None,amb=AMB,stars=1.,moon_=MOON,dawn=0.,wind=0.,tree_=(330,900,1.02),fg=1,gnd=True,bend=0.,sky_=True,hill=True,vig=.5,extra_sky=None):
    """Sky, hills, then the lit world, then glow, grass in front and a vignette. lights: (x,y,radius,colour,strength)."""
    if sky_:
        dof=max(0,(cam.z-1.7)*4.5);dof=min(dof,9)
        if dof>.5:c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(dof,dof,skia.TileMode.kClamp)))
        sky(c,0,0,1,dawn=dawn);c.save();cam.on(c,.35)
        if stars>0 and dawn<1:
            for x,y,r,p in STARS:
                a=stars*(1-dawn)*(.55+.45*sin(t*1.6+p));c.drawCircle(x,y,r,P('FFFFFF',a))
                if r>3.1:glow(c,x,y,r*6,'BFD4FF',.5*a)
        if extra_sky:extra_sky(c)
        if moon_ and dawn<1:moon(c,*moon_,t,1-dawn)
        c.restore()
    else:c.drawColor(I('000000'))
    if hill:c.save();cam.far(c);hills(c,cam.x-960,cam.y-540,t,dawn);c.restore()
    if sky_ and dof>.5:c.restore()
    c.saveLayer();c.save();cam.on(c)
    if tree_:tree(c,*tree_,t,bend)
    if gnd:ground(c,t)
    world(c);c.restore()
    c.saveLayer(None,skia.Paint(BlendMode=MOD));a=mix(amb,(1,.97,.93),dawn);c.drawColor(I(a));c.save();cam.on(c)
    for x,y,r,col,k in lights:c.drawCircle(x,y,r,P(col,1,mode=PLUS,sh=rad(x,y,r,[(col,cl(k)),(col,cl(k)*.55),(col,cl(k)*.18),(col,0)],[0,.3,.65,1])))
    c.restore();c.restore();c.restore()
    if after:c.save();cam.on(c);after(c);c.restore()
    if fg:grassfg(c,t,(cam.x-960)*cam.z*1.3,wind,y=1100+(540-cam.y)*.4*0,h=130*cam.z**.5,col='0E1433' if dawn<.5 else '2B4A45')
    if vig:c.drawPaint(P('000000',sh=rad(W/2,H/2,1250,[('05031A',0),('05031A',0),('05031A',vig)],[0,.55,1])))
def ff(c,p,t,s=1.,lit=1.,face=1,flip=1,trail=None,mood='happy',tilt=0.,halo=1.):
    """Firefly with glow; trail = position function of time."""
    if trail:
        L=[trail(t-k*.018) for k in range(26)]
        for k in range(25,0,-1):q=1-k/26;c.drawLine(*L[k],*L[k-1],P('FFE45C',.5*q*lit,2+9*q*s,mode=PLUS))
    glow(c,*p,250*s*halo,'FFC83B',.42*lit);firefly(c,*p,s,t,face,flip,lit,mood,tilt);glow(c,p[0]-12*s*flip,p[1]+6*s,70*s,'FFF6A0',.9*lit)
def render(S,out='sc',post=None):
    """S: list of (seconds, function(canvas,t)). still name.png t... | render i j ..."""
    B=[0]
    for d,_ in S:B.append(B[-1]+d)
    sf=skia.Surface(W,H)
    def frame(i,t):c=sf.getCanvas();c.resetMatrix();c.clear(I('000000'));c.save();S[i][1](c,t);c.restore();post and post(sf,c,i,t);return sf.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)
    if sys.argv[1]=='still':
        import cv2;ims=[]
        for x in sys.argv[3:]:
            i,t=x.split(':');ims.append(cv2.resize(frame(int(i),float(t))[:,:,:3],(960,540),interpolation=cv2.INTER_AREA))
        ims+=[ims[0]*0]*(-len(ims)%2);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[k:k+2]) for k in range(0,len(ims),2)]));return
    for i in map(int,sys.argv[2:]):
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s {W}x{H} -r {F} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 17 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -video_track_timescale 15360 tmp_{out}{i}.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(round(S[i][0]*F)):p.stdin.write(frame(i,n/F).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename(f'tmp_{out}{i}.mp4',f'{out}{i}.mp4');print('done',i,flush=True)
