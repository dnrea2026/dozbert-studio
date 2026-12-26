import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/v/tts/m.onnx','/home/claude/v/tts/v.bin')
L=[(0,"Earth just stopped spinning.",1.05,.12),(0,"For one second.",1.0,.3),
(1,"The problem is... you didn't.",1.05,.35),
(2,"At the equator, the ground is moving at 1670 kilometers an hour.",1.18,.15),(2,"And so are you.",1.05,.25),
(3,"So you fly east, faster than the speed of sound.",1.1,.35),
(4,"In London, you'd still be doing about a thousand.",1.12,.3),
(5,"The air keeps moving too.",1.1,.12),(5,"Picture a wind stronger than any hurricane.",1.12,.3),
(6,"And the oceans? They crash over the coasts.",1.1,.35),
(7,"The safest place? The North Pole.",1.05,.15),(7,"There, you barely move at all.",1.08,.4),
(8,"Then Earth starts spinning again.",1.08,.15),(8,"Everybody relaxes.",1.0,.3),(8,"And then...",.95,.15)]
SR=24000;t=.06;out=[np.zeros(int(.06*SR))];meta=[]
for s,x,sp,gap in L:
    a,sr=k.create(x,voice='am_michael',speed=sp,lang='en-us');assert sr==SR
    e=np.where(np.abs(a)>.012)[0];a=a[max(0,e[0]-400):e[-1]+1400]
    a=a/np.abs(a).max()*.85
    d=len(a)/SR;meta.append(dict(s=s,x=x,a=round(t,3),b=round(t+d,3)))
    out+=[a,np.zeros(int(gap*SR))];t+=d+int(gap*SR)/SR
v=np.concatenate(out);sf.write('voice.wav',v,SR);json.dump(dict(total=len(v)/SR,l=meta),open('meta.json','w'))
print(len(v)/SR);[print(m) for m in meta]
