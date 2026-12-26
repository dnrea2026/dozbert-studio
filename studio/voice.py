"""Narration. In an episode folder: from voice import say; say([(scene, text, speed, pause_after), ...])
Writes voice.wav and meta.json. Scenes count from 0 without gaps; one scene can have several lines."""
import json,os,numpy as np,soundfile as sf
def say(L,voice='am_michael'):
    from kokoro_onnx import Kokoro
    d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'models')
    k=Kokoro(d+'/m.onnx',d+'/v.bin');SR=24000;t=.06;out=[np.zeros(int(.06*SR))];meta=[]
    for s,x,sp,gap in L:
        a,sr=k.create(x,voice=voice,speed=sp,lang='en-us');assert sr==SR
        e=np.where(np.abs(a)>.012)[0];a=a[max(0,e[0]-400):e[-1]+1400];a=a/np.abs(a).max()*.85
        n=len(a)/SR;meta.append(dict(s=s,x=x,a=round(t,3),b=round(t+n,3)));g=int(gap*SR);out+=[a,np.zeros(g)];t+=n+g/SR
    v=np.concatenate(out);sf.write('voice.wav',v,SR);json.dump(dict(total=len(v)/SR,l=meta),open('meta.json','w'))
    print('total %.1f s'%(len(v)/SR))
    for m in meta:print(m)
