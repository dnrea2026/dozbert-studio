"""Narration. In an episode folder: from voice import say; say([(scene, text, speed, pause_after), ...])
Writes voice.wav and meta.json. Scenes count from 0 without gaps; one scene can have several lines.
The Dozbert voice (chosen 26 Dec 2026) is a warm storyteller: half am_michael, half am_fenrir, with a light warmth filter.
Lines of one scene are spoken in one breath, because the model is weak on very short texts, then cut apart at the pauses."""
import json,os,subprocess,numpy as np,soundfile as sf
WARM='highpass=f=70,equalizer=f=180:t=q:w=1:g=2.5,equalizer=f=3200:t=q:w=1.2:g=2,equalizer=f=7500:t=q:w=2:g=-1.5,acompressor=threshold=0.12:ratio=2.5:attack=8:release=120:makeup=1.6'
SR=24000
def _trim(p):
    e=np.where(np.abs(p)>.012*max(np.abs(p).max(),.1)/.85)[0];return p[max(0,e[0]-400):e[-1]+1600].copy()
def _split(a,solo):
    """Cuts one take into lines. solo = length of each line spoken alone, which tells where each cut should be.
    Takes the longest quiet spot near there; returns None when a piece does not match its line."""
    if len(solo)==1:return [a]
    h=120;e=np.array([np.abs(a[i:i+h]).max() for i in range(0,len(a)-h,h)]);q=e<.05*e.max();S=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            if i>5 and j<len(q) and (j-i)*h/SR>=.05:S.append(((i+j)/2*h,(j-i)*h/SR))
            i=j
        else:i+=1
    w=np.array(solo,float);want=np.cumsum(w)[:-1]/w.sum()*len(a);cut=[];last=0
    for t in want:
        c=[x for x in S if x[0]>last+.2*SR and abs(x[0]-t)<.55*SR]
        if not c:return None
        b=min(c,key=lambda x:abs(x[0]-t)/SR-1.2*min(x[1],.4));cut.append(int(b[0]));last=b[0]
    P=np.split(a,cut);R=np.array([len(_trim(p)) for p in P])/w;return P if R.max()/R.min()<1.45 else None
def say(L,voice=(('am_michael',.5),('am_fenrir',.5)),slow=.97):
    from kokoro_onnx import Kokoro
    d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'models');k=Kokoro(d+'/full.onnx',d+'/v.bin')
    st=sum(k.get_voice_style(n)*w for n,w in voice);t=.06;out=[np.zeros(int(.06*SR))];meta=[]
    for s in sorted({l[0] for l in L}):
        G=[l for l in L if l[0]==s];mk=lambda x,sp:_trim(k.create(x,voice=st,speed=slow*sp,lang='en-us')[0])
        solo=[mk(g[1],g[2]) for g in G];P=solo
        if len(G)>1:
            P=_split(mk(' '.join(g[1] for g in G),float(np.mean([g[2] for g in G]))),[len(x) for x in solo])
            if P is None:P=solo;print('scene',s,'spoken line by line')
        top=max(np.abs(p).max() for p in P)
        for (_,x,_,gap),p in zip(G,P):
            p=_trim(p)/top*.85;r=min(240,len(p)//4);p[:r]*=np.linspace(0,1,r);p[-r:]*=np.linspace(1,0,r)
            n=len(p)/SR;meta.append(dict(s=s,x=x,a=round(t,3),b=round(t+n,3)));g=int(gap*SR);out+=[p,np.zeros(g)];t+=n+g/SR
    v=np.concatenate(out);sf.write('raw.wav',v,SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af',WARM,'-ar',str(SR),'voice.wav'],check=True);os.remove('raw.wav')
    w,_=sf.read('voice.wav');sf.write('voice.wav',w/np.abs(w).max()*.85,SR)
    json.dump(dict(total=len(v)/SR,l=meta),open('meta.json','w'))
    print('total %.1f s'%(len(v)/SR))
    for m in meta:print(m)
