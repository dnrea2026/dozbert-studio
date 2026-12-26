import cairocffi as C,random
from r import *
def face(c,x,y,s):
    guy(c,x,y,s,.6,lid=.13,lo=.45,red=1,bag=1,pr=14,look=(0,0),mouth='wavy',legs=0,arms=(None,None),blink=False,skin=hx('FFF3DC'))
def save(w,h,f,fn):
    s=C.ImageSurface(C.FORMAT_RGB24,w,h);c=C.Context(s);fn(c);s.write_to_png(f)
def av(c):
    rays(c,0,hx('3B1F6B'),hx('4A2A85'),400,430,n=12);face(c,385,455,1.42)
def bn(c):
    rays(c,0,hx('3B1F6B'),hx('4A2A85'),1280,720,n=20)
    # safe area is the central 1546x423: x 507-2053, y 509-931
    face(c,668,748,.84)
    txt(c,'DOZBERT',1470,668,220,hx('FFE036'),30);txt(c,'WEIRD QUESTIONS. REAL ANSWERS.',1470,825,62,(1,1,1),18)
    sheep(c,2290,740,1.0,.5,flip=-1);sheep(c,270,740,1.0,.5)
save(800,800,'Channel_Logo.png',av);save(2560,1440,'Channel_Banner.png',bn)
