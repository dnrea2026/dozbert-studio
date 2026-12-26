import sys;sys.path.insert(0,'../../studio')
from sound import *
from r import T,B,LN
A=lambda i:LN[i]['a']
X=Mix(T)
# Spanish-style falling bass line (Am G F E), 126 bpm, with synthesised castanets and strums
X.music([(45,[69,72,76,81]),(43,[67,71,74,79]),(41,[65,69,72,77]),(40,[64,68,71,76])],bpm=126,skip=(1,4,6),off=False)
nb=max(16,round(T*126/60/16)*16);be=T/nb
def tick(t,g):X._add(X.m,t,(sw(2300,1500,.035,9)+.5*ns(.035,1800,6000))*np.exp(-tt(.035)*90),g)
for b in range(nb):
    for h,g in((0,.2),(.5,.12),(.75,.12)) if b%4!=3 else ((0,.2),(.25,.12),(.5,.16),(.75,.16)):tick((b+h)*be,g)
    if b%4==0:
        r=(57,55,53,52)[(b//4)%4]
        for i,n in enumerate((0,4 if r in(55,53,52) else 3,7,12)):X._add(X.m,b*be+i*.018,pl(hz(r+n),.7),.13)
X.cuts(B)
X.wind(0,B[1],.3,300,3000);X.fx(0,sw(1500,420,1.9,1),.10);X.pop(.97)
X.pop(B[1]+.05);X.fx(B[1],sw(300,700,.35,2),.3);X.fx(B[1]+1.05,sw(1500,200,.8,1.5),.28)
X.wind(B[2],B[3]-B[2],.16);X.pop(B[2]+.1,400)
for i in range(6):X.fx(B[2]+1.6+i*.13,sw(900+120*(i%2),700,.05),.16)      # waving bones
X.pop(A(3),700);X.fx(A(3)+.2,pl(330,.5),.2);X.fx(A(3)+.4,pl(262,.8),.2)
X.wind(B[3],A(5)-B[3],.3,90,900);X.pop(B[3]+.08,350)
for i,f in enumerate((1047,1319,1568,2093,2637)):X.fx(A(5)+i*.07,pl(f,1.),.15)
x=tt(B[5]-B[4]);X.fx(B[4],ns(B[5]-B[4],400,6000)[:len(x)]*(x/x[-1])**1.3*np.minimum(1,(x[-1]-x)*15),.42);X.fx(B[4],np.sin(2*np.pi*(90*x+45*x*x))*np.minimum(1,x)*np.minimum(1,(x[-1]-x)*10),.13)
X.fx(B[5],sw(420,60,.9,2),.5)
for i in range(4):X.fx(B[5]+.3+i*.45,pl((784,988,880,1175)[i],1.2),.12)
for i in range(8):X.pop(A(8)-.05+i*.05,400+70*i,.2)
X.wind(B[6],B[7]-B[6],.2,300,2500);X.fx(B[6],sw(300,900,2.2,1),.09)
p=A(10)+2.25;X.pop(B[7]+.05);X.fx(p-.45,sw(250,1300,.6,1.5),.3);X.hit(p,.6);X.pop(A(11),600)
for i in range(4):X.fx(A(11)+.8+i*.16,sw(700,1000,.1),.2)
X.fx(B[8]+.1,sw(1300,180,.8,1.5),.32)
t=tt(.55);X.fx(A(12)+.45,np.sign(np.sin(2*np.pi*(210*t+3*np.sin(2*np.pi*9*t))))*np.sin(np.pi*t/.55)**.7,.09)  # baa
X.whoosh(A(13)-.2);X.wind(A(13)-.06,T-A(13)+.06,.28,300,3000)
X.finish()
